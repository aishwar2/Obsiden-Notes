#!/usr/bin/env python3
"""
Killer-CKA Simulator Server:
Lightweight zero-dependency Python HTTP server providing REST API and Interactive Web UI.
"""

import http.server
import socketserver
import json
import os
import sys
import sqlite3
import subprocess
import datetime
import pty
import select
import termios
import struct
import fcntl
import threading
import urllib.parse
from verifier import verify_question, check_cluster_connectivity

PORT = 8080
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_DIR, "cka_questions.db")
STATIC_DIR = os.path.join(BASE_DIR, "static")

# Global PTY terminal session manager
class PTYSession:
    def __init__(self):
        self.master_fd = None
        self.slave_fd = None
        self.pid = None
        self.output_buffer = bytearray()
        self.lock = threading.Lock()
        self.start()

    def start(self):
        with self.lock:
            if self.master_fd is not None:
                return
            master, slave = pty.openpty()
            env = os.environ.copy()
            env["TERM"] = "xterm-256color"
            env["HOME"] = os.path.expanduser("~")
            env["PATH"] = f"/home/Aishwar/.local/bin:{env.get('PATH', '')}"
            env["PROMPT_COMMAND"] = ""
            
            # Pre-configure CKA aliases in bash
            bashrc_snippet = (
                "alias k=kubectl; "
                "export do='--dry-run=client -o yaml'; "
                "export now='--force --grace-period=0'; "
                "source <(kubectl completion bash 2>/dev/null) 2>/dev/null; "
                "complete -o default -F __start_kubectl k 2>/dev/null; "
                "cd /home/Aishwar/Documents/obsiden/Aishwar/CKA_1000_Question_Bank/killer-cka/practice_workspace; "
                "clear; "
                "echo -e '\\033[1;36m=== Killer.sh CKA Terminal Session Ready ===\\033[0m'; "
                "echo -e '\\033[0;32mAliases configured: k=kubectl, do=\"--dry-run=client -o yaml\", now=\"--force --grace-period=0\"\\033[0m'; "
                "echo ''"
            )

            pid = subprocess.Popen(
                ["/bin/bash", "--rcfile", "<(echo \"" + bashrc_snippet + "\")", "-i"],
                stdin=slave,
                stdout=slave,
                stderr=slave,
                preexec_fn=os.setsid,
                env=env,
                close_fds=True
            ).pid

            self.master_fd = master
            self.slave_fd = slave
            self.pid = pid

            # Reader thread
            t = threading.Thread(target=self._read_loop, daemon=True)
            t.start()

    def _read_loop(self):
        while self.master_fd is not None:
            try:
                r, _, _ = select.select([self.master_fd], [], [], 0.1)
                if r:
                    data = os.read(self.master_fd, 4096)
                    if not data:
                        break
                    with self.lock:
                        self.output_buffer.extend(data)
                        if len(self.output_buffer) > 100000:
                            self.output_buffer = self.output_buffer[-50000:]
            except Exception:
                break

    def write(self, data):
        with self.lock:
            if self.master_fd is not None:
                try:
                    os.write(self.master_fd, data)
                except Exception:
                    pass

    def read_buffer(self):
        with self.lock:
            data = bytes(self.output_buffer)
            self.output_buffer.clear()
            return data

    def resize(self, rows, cols):
        with self.lock:
            if self.master_fd is not None:
                try:
                    winsize = struct.pack("HHHH", rows, cols, 0, 0)
                    fcntl.ioctl(self.master_fd, termios.TIOCSWINSZ, winsize)
                except Exception:
                    pass

terminal_session = PTYSession()

class CKAHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=STATIC_DIR, **kwargs)

    def do_GET(self):
        parsed = urllib.parse.urlparse(self.path)
        path = parsed.path
        query = urllib.parse.parse_qs(parsed.query)

        if path.startswith("/api/"):
            self.handle_api_get(path, query)
        else:
            if path == "/" or not os.path.exists(os.path.join(STATIC_DIR, path.lstrip("/"))):
                self.path = "/index.html"
            super().do_GET()

    def do_POST(self):
        parsed = urllib.parse.urlparse(self.path)
        path = parsed.path
        length = int(self.headers.get("Content-Length", 0))
        body = self.rfile.read(length).decode("utf-8") if length > 0 else ""
        data = json.loads(body) if body else {}

        if path.startswith("/api/"):
            self.handle_api_post(path, data)
        else:
            self.send_error(404, "Not Found")

    def send_json(self, data, status=200):
        body = json.dumps(data).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Access-Control-Allow-Origin", "*")
        self.end_headers()
        self.wfile.write(body)

    def get_db(self):
        conn = sqlite3.connect(DB_PATH)
        conn.row_factory = sqlite3.Row
        return conn

    def handle_api_get(self, path, query):
        if path == "/api/stats":
            conn = self.get_db()
            c = conn.cursor()
            total = c.execute("SELECT COUNT(*) FROM questions").fetchone()[0]
            solved = c.execute("SELECT COUNT(*) FROM user_progress WHERE status = 'solved'").fetchone()[0]
            flagged = c.execute("SELECT COUNT(*) FROM user_progress WHERE flagged = 1").fetchone()[0]
            
            # Module breakdown
            modules = c.execute("""
                SELECT q.module_id, q.module_name, 
                       COUNT(q.id) as total, 
                       SUM(CASE WHEN p.status = 'solved' THEN 1 ELSE 0 END) as solved
                FROM questions q
                LEFT JOIN user_progress p ON q.id = p.question_id
                GROUP BY q.module_id, q.module_name
                ORDER BY q.module_id
            """).fetchall()
            
            # Daily streak
            today = datetime.date.today().isoformat()
            today_streak = c.execute("SELECT count FROM daily_streaks WHERE date = ?", (today,)).fetchone()
            today_count = today_streak[0] if today_streak else 0

            conn.close()
            self.send_json({
                "total": total,
                "solved": solved,
                "flagged": flagged,
                "today_solved": today_count,
                "modules": [dict(m) for m in modules]
            })

        elif path == "/api/questions":
            module = query.get("module", [None])[0]
            status = query.get("status", [None])[0]
            search = query.get("search", [None])[0]
            difficulty = query.get("difficulty", [None])[0]

            conn = self.get_db()
            c = conn.cursor()
            sql = """
                SELECT q.id, q.num, q.module_id, q.module_name, q.title, q.domain, q.topic, q.difficulty, q.target_time,
                       COALESCE(p.status, 'unattempted') as status,
                       COALESCE(p.flagged, 0) as flagged,
                       COALESCE(p.attempts, 0) as attempts
                FROM questions q
                LEFT JOIN user_progress p ON q.id = p.question_id
                WHERE 1=1
            """
            params = []
            if module and module != "all":
                sql += " AND q.module_id = ?"
                params.append(module)
            if status and status != "all":
                if status == "flagged":
                    sql += " AND p.flagged = 1"
                else:
                    sql += " AND COALESCE(p.status, 'unattempted') = ?"
                    params.append(status)
            if difficulty and difficulty != "all":
                sql += " AND q.difficulty = ?"
                params.append(difficulty)
            if search:
                sql += " AND (q.title LIKE ? OR q.scenario LIKE ? OR q.id LIKE ?)"
                kw = f"%{search}%"
                params.extend([kw, kw, kw])

            sql += " ORDER BY q.num ASC"
            rows = c.execute(sql, params).fetchall()
            conn.close()
            self.send_json([dict(r) for r in rows])

        elif path.startswith("/api/question/"):
            qid = path.split("/")[-1].upper()
            conn = self.get_db()
            c = conn.cursor()
            q = c.execute("""
                SELECT q.*, 
                       COALESCE(p.status, 'unattempted') as user_status,
                       COALESCE(p.flagged, 0) as flagged,
                       COALESCE(p.attempts, 0) as attempts,
                       COALESCE(p.user_notes, '') as user_notes,
                       p.last_attempt, p.solved_at
                FROM questions q
                LEFT JOIN user_progress p ON q.id = p.question_id
                WHERE q.id = ?
            """, (qid,)).fetchone()
            conn.close()
            if q:
                self.send_json(dict(q))
            else:
                self.send_json({"error": "Question not found"}, 404)

        elif path == "/api/daily":
            # Returns 10 balanced questions for daily drill (2 from each module)
            conn = self.get_db()
            c = conn.cursor()
            daily_qs = []
            for mod in ["M1", "M2", "M3", "M4", "M5"]:
                rows = c.execute("""
                    SELECT q.id, q.title, q.module_id, q.domain, q.topic, q.difficulty, q.target_time,
                           COALESCE(p.status, 'unattempted') as status,
                           COALESCE(p.flagged, 0) as flagged
                    FROM questions q
                    LEFT JOIN user_progress p ON q.id = p.question_id
                    WHERE q.module_id = ? AND COALESCE(p.status, 'unattempted') != 'solved'
                    ORDER BY RANDOM() LIMIT 2
                """, (mod,)).fetchall()
                if not rows:
                    rows = c.execute("""
                        SELECT q.id, q.title, q.module_id, q.domain, q.topic, q.difficulty, q.target_time,
                               COALESCE(p.status, 'unattempted') as status,
                               COALESCE(p.flagged, 0) as flagged
                        FROM questions q
                        LEFT JOIN user_progress p ON q.id = p.question_id
                        WHERE q.module_id = ?
                        ORDER BY RANDOM() LIMIT 2
                    """, (mod,)).fetchall()
                daily_qs.extend([dict(r) for r in rows])
            conn.close()
            self.send_json(daily_qs)

        elif path == "/api/cluster":
            connected, msg = check_cluster_connectivity()
            nodes = []
            context = "N/A"
            if connected:
                try:
                    res = subprocess.run(["kubectl", "config", "current-context"], capture_output=True, text=True, timeout=2)
                    context = res.stdout.strip()
                    nodes_res = subprocess.run(["kubectl", "get", "nodes", "-o", "custom-columns=NAME:.metadata.name,STATUS:.status.conditions[-1].type"], capture_output=True, text=True, timeout=3)
                    nodes = nodes_res.stdout.strip().splitlines()
                except Exception:
                    pass
            self.send_json({
                "connected": connected,
                "message": msg,
                "context": context,
                "nodes": nodes
            })

        elif path == "/api/terminal/poll":
            data = terminal_session.read_buffer()
            self.send_json({"output": data.decode("utf-8", errors="replace")})

        else:
            self.send_error(404, "API endpoint not found")

    def handle_api_post(self, path, data):
        if path.startswith("/api/verify/"):
            qid = path.split("/")[-1].upper()
            result = verify_question(qid)
            self.send_json(result)

        elif path.startswith("/api/progress/"):
            qid = path.split("/")[-1].upper()
            conn = self.get_db()
            c = conn.cursor()
            
            if "flagged" in data:
                c.execute("UPDATE user_progress SET flagged = ? WHERE question_id = ?", (1 if data["flagged"] else 0, qid))
            if "status" in data:
                c.execute("UPDATE user_progress SET status = ? WHERE question_id = ?", (data["status"], qid))
            if "user_notes" in data:
                c.execute("UPDATE user_progress SET user_notes = ? WHERE question_id = ?", (data["user_notes"], qid))

            conn.commit()
            conn.close()
            self.send_json({"success": True})

        elif path == "/api/terminal/input":
            raw_input = data.get("input", "")
            terminal_session.write(raw_input.encode("utf-8"))
            self.send_json({"success": True})

        elif path == "/api/terminal/resize":
            rows = data.get("rows", 24)
            cols = data.get("cols", 80)
            terminal_session.resize(rows, cols)
            self.send_json({"success": True})

        else:
            self.send_error(404, "API endpoint not found")

class ThreadedHTTPServer(socketserver.ThreadingMixIn, http.server.HTTPServer):
    daemon_threads = True

def run_server(port=PORT):
    server = ThreadedHTTPServer(("0.0.0.0", port), CKAHandler)
    print(f"🚀 Killer-CKA Web Portal running at http://localhost:{port}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nShutting down server...")
        server.server_close()

if __name__ == "__main__":
    p = int(sys.argv[1]) if len(sys.argv) > 1 else PORT
    run_server(p)
