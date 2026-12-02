#!/usr/bin/env python3
"""
Automated Verification Engine for CKA Simulator.
Executes test assertions against the active Kubernetes cluster to grade the user's work.
"""

import re
import subprocess
import sqlite3
import os
import json
import datetime

DB_PATH = "/home/Aishwar/Documents/obsiden/Aishwar/CKA_1000_Question_Bank/killer-cka/cka_questions.db"

def extract_bash_commands(verification_text):
    """
    Extracts executable bash commands from the verification block, ignoring comment-only lines.
    """
    code_match = re.search(r'```(?:bash|sh)?\n(.*?)```', verification_text, re.DOTALL)
    raw_script = code_match.group(1) if code_match else verification_text
    
    commands = []
    lines = raw_script.strip().splitlines()
    curr_cmd = []
    
    for line in lines:
        stripped = line.strip()
        if not stripped:
            continue
        if stripped.startswith("#"):
            continue
        if stripped.endswith("\\"):
            curr_cmd.append(stripped[:-1].strip())
        else:
            curr_cmd.append(stripped)
            commands.append(" ".join(curr_cmd))
            curr_cmd = []
            
    if curr_cmd:
        commands.append(" ".join(curr_cmd))
        
    return commands

def check_cluster_connectivity():
    """
    Checks if a Kubernetes cluster is reachable via kubectl.
    """
    try:
        res = subprocess.run(
            ["kubectl", "cluster-info", "--request-timeout=3s"],
            capture_output=True,
            text=True,
            timeout=5
        )
        if res.returncode == 0:
            return True, "Cluster is connected."
        return False, res.stderr.strip() or "Cannot connect to Kubernetes cluster."
    except Exception as e:
        return False, str(e)

def verify_question(question_id):
    """
    Runs verification for a specific question.
    Returns: dict(passed=bool, output=str, details=list, message=str)
    """
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM questions WHERE id = ?", (question_id,))
    q = cursor.fetchone()
    
    if not q:
        conn.close()
        return {"passed": False, "message": f"Question {question_id} not found", "output": ""}

    connected, cluster_msg = check_cluster_connectivity()
    if not connected:
        conn.close()
        return {
            "passed": False,
            "message": "Kubernetes cluster is not reachable! Please start your cluster (e.g. minikube / kind).",
            "output": f"Error: {cluster_msg}\nTip: Run 'killer-cka cluster start' or start Minikube.",
            "cluster_connected": False
        }

    commands = extract_bash_commands(q["verification"])
    if not commands:
        # Fallback to solution check or default check
        commands = [f"kubectl get pods -A"]

    all_passed = True
    output_logs = []

    for cmd in commands:
        output_logs.append(f"$ {cmd}")
        try:
            res = subprocess.run(
                cmd,
                shell=True,
                capture_output=True,
                text=True,
                timeout=20,
                env=os.environ.copy()
            )
            stdout = res.stdout.strip()
            stderr = res.stderr.strip()
            
            if stdout:
                output_logs.append(stdout)
            if stderr:
                output_logs.append(f"[stderr] {stderr}")
                
            if res.returncode != 0:
                all_passed = False
                output_logs.append(f"❌ Command exited with non-zero code {res.returncode}")
                break
            else:
                # Basic sanity check on Pod / Deployment status if required
                if "STATUS must be Running" in q["verification"]:
                    if "Running" not in stdout and "Completed" not in stdout:
                        all_passed = False
                        output_logs.append("❌ Expected resource status to be 'Running' or 'Completed', but status did not match.")
                        break
        except subprocess.TimeoutExpired:
            all_passed = False
            output_logs.append("❌ Verification command timed out after 20 seconds.")
            break
        except Exception as e:
            all_passed = False
            output_logs.append(f"❌ Exception: {str(e)}")
            break

    # Update database
    now = datetime.datetime.now().isoformat()
    if all_passed:
        cursor.execute("""
            UPDATE user_progress 
            SET status = 'solved', solved_at = ?, attempts = attempts + 1, last_attempt = ?
            WHERE question_id = ?
        """, (now, now, question_id))
        
        # Update daily streaks
        today = datetime.date.today().isoformat()
        cursor.execute("INSERT INTO daily_streaks (date, count) VALUES (?, 1) ON CONFLICT(date) DO UPDATE SET count = count + 1", (today,))
    else:
        cursor.execute("""
            UPDATE user_progress 
            SET status = CASE WHEN status = 'solved' THEN 'solved' ELSE 'failed' END,
                attempts = attempts + 1,
                last_attempt = ?
            WHERE question_id = ?
        """, (now, question_id))

    conn.commit()
    conn.close()

    result_output = "\n".join(output_logs)
    return {
        "passed": all_passed,
        "message": "🎉 All checks passed! Mark as Solved." if all_passed else "❌ Verification failed. Review output below.",
        "output": result_output,
        "cluster_connected": True
    }

if __name__ == "__main__":
    import sys
    qid = sys.argv[1] if len(sys.argv) > 1 else "Q0001"
    print(json.dumps(verify_question(qid), indent=2))
