#!/usr/bin/env python3
"""
CKA 1000 Questions Parser and SQLite Database Initializer.
Extracts all 1,000 questions from the 5 Obsidian markdown files.
"""

import os
import re
import glob
import sqlite3
import json

BANK_DIR = "/home/Aishwar/Documents/obsiden/Aishwar/CKA_1000_Question_Bank"
DB_PATH = os.path.join(BANK_DIR, "killer-cka", "cka_questions.db")

MODULE_MAP = {
    "01_Workloads_and_Scheduling_250Q.md": ("M1", "Workloads & Scheduling"),
    "02_Services_and_Networking_200Q.md": ("M2", "Services & Networking"),
    "03_Storage_and_SecurityContext_150Q.md": ("M3", "Storage & SecurityContext"),
    "04_Cluster_Architecture_and_RBAC_200Q.md": ("M4", "Cluster Architecture & RBAC"),
    "05_Troubleshooting_and_Exam_Simulations_200Q.md": ("M5", "Troubleshooting & Exam Simulations"),
}

def init_db(conn):
    cursor = conn.cursor()
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS questions (
        id TEXT PRIMARY KEY,
        num INTEGER,
        module_id TEXT,
        module_name TEXT,
        title TEXT,
        domain TEXT,
        topic TEXT,
        difficulty TEXT,
        target_time TEXT,
        scenario TEXT,
        solution TEXT,
        verification TEXT,
        explanation TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS user_progress (
        question_id TEXT PRIMARY KEY,
        status TEXT DEFAULT 'unattempted', -- unattempted, solving, solved, failed
        flagged INTEGER DEFAULT 0,
        attempts INTEGER DEFAULT 0,
        last_attempt TEXT,
        solved_at TEXT,
        user_notes TEXT,
        FOREIGN KEY(question_id) REFERENCES questions(id)
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS practice_sessions (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        session_type TEXT, -- daily, exam, topic
        started_at TEXT,
        completed_at TEXT,
        total_questions INTEGER,
        solved_questions INTEGER,
        details_json TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS daily_streaks (
        date TEXT PRIMARY KEY,
        count INTEGER DEFAULT 0
    )
    """)

    conn.commit()

def parse_and_populate():
    conn = sqlite3.connect(DB_PATH)
    init_db(conn)
    cursor = conn.cursor()

    total_inserted = 0

    for filename, (mod_id, mod_name) in MODULE_MAP.items():
        filepath = os.path.join(BANK_DIR, filename)
        if not os.path.exists(filepath):
            print(f"Warning: {filepath} not found")
            continue

        with open(filepath, "r", encoding="utf-8") as f:
            content = f.read()

        blocks = re.split(r'\n(?=### Q\d{4}:)', content)

        for b in blocks:
            if not b.strip().startswith("### Q"):
                continue

            header_match = re.search(r'### (Q(\d{4})):\s*(.*?)\n', b)
            if not header_match:
                continue

            qid = header_match.group(1)
            qnum = int(header_match.group(2))
            title = header_match.group(3).strip()

            meta_match = re.search(
                r'\*\*Domain:\*\*\s*(.*?)\s*\|\s*\*\*Topic:\*\*\s*(.*?)\s*\|\s*\*\*Difficulty:\*\*\s*(.*?)\s*\|\s*\*\*Target Time:\*\*\s*(.*?)\n',
                b
            )

            domain = meta_match.group(1).strip() if meta_match else mod_name
            topic = meta_match.group(2).strip() if meta_match else ""
            difficulty = meta_match.group(3).strip() if meta_match else "Medium"
            target_time = meta_match.group(4).strip() if meta_match else "3 mins"

            scenario_match = re.search(r'#### 📝 Scenario & Task\n(.*?)(?=#### 💡 Solution|\Z)', b, re.DOTALL)
            solution_match = re.search(r'#### 💡 Solution.*?\n(.*?)(?=#### 🔍 Verification|\Z)', b, re.DOTALL)
            verification_match = re.search(r'#### 🔍 Verification.*?\n(.*?)(?=#### 🧠 Key Explanation|\Z)', b, re.DOTALL)
            explanation_match = re.search(r'#### 🧠 Key Explanation.*?\n(.*?)(?=---|\Z)', b, re.DOTALL)

            scenario = scenario_match.group(1).strip() if scenario_match else ""
            solution = solution_match.group(1).strip() if solution_match else ""
            verification = verification_match.group(1).strip() if verification_match else ""
            explanation = explanation_match.group(1).strip() if explanation_match else ""

            cursor.execute("""
            INSERT OR REPLACE INTO questions (
                id, num, module_id, module_name, title, domain, topic, difficulty, target_time, scenario, solution, verification, explanation
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (qid, qnum, mod_id, mod_name, title, domain, topic, difficulty, target_time, scenario, solution, verification, explanation))

            cursor.execute("""
            INSERT OR IGNORE INTO user_progress (question_id, status, flagged, attempts, user_notes)
            VALUES (?, 'unattempted', 0, 0, '')
            """, (qid,))

            total_inserted += 1

    conn.commit()
    conn.close()
    print(f"Successfully populated database at {DB_PATH} with {total_inserted} questions!")

if __name__ == "__main__":
    parse_and_populate()
