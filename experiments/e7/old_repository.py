"""Repository cho cấu trúc CSDL cũ (old_layout.sql) – chỉ dùng trong E7a.

Trả cùng kiểu Registration như academic_app/repository.py, nên render.py dùng lại nguyên vẹn.
"""
import sqlite3
from contextlib import closing
from pathlib import Path

from academic_app.create_db import COURSES, REGISTRATIONS, STUDENTS
from academic_app.repository import Course, Registration, Student

LAYOUT = Path(__file__).resolve().parent / "old_layout.sql"


def create_old_db(path):
    """Cùng dữ liệu với create_db.py nhưng theo cấu trúc cũ: full_name gộp, không có phone."""
    path = Path(path)
    path.unlink(missing_ok=True)
    with closing(sqlite3.connect(path)) as conn, conn:
        conn.executescript(LAYOUT.read_text(encoding="utf-8"))
        conn.executemany("INSERT INTO students VALUES (?, ?, ?)",
                         [(s[0], f"{s[1]} {s[2]}", s[3]) for s in STUDENTS])
        conn.executemany("INSERT INTO courses VALUES (?, ?, ?, ?, ?)", COURSES)
        for reg_id, student_id, semester, submitted_at, codes in REGISTRATIONS:
            conn.execute("INSERT INTO registrations VALUES (?, ?, ?, ?)",
                         (reg_id, student_id, semester, submitted_at))
            conn.executemany("INSERT INTO registration_courses VALUES (?, ?, ?)",
                             [(reg_id, i, code) for i, code in enumerate(codes, start=1)])
    return path


def get_registration(conn, registration_id):
    conn.row_factory = sqlite3.Row
    head = conn.execute(
        """SELECT r.registration_id, r.semester, r.submitted_at, s.student_id, s.full_name, s.email
           FROM registrations r JOIN students s ON s.student_id = r.student_id
           WHERE r.registration_id = ?""", (registration_id,)).fetchone()
    if head is None:
        return None
    rows = conn.execute(
        """SELECT co.code, co.name, co.kind, co.credits, co.coreq
           FROM registration_courses rc JOIN courses co ON co.code = rc.course_code
           WHERE rc.registration_id = ? ORDER BY rc.position""", (registration_id,)).fetchall()
    # Cấu trúc cũ không tách họ/tên và không có điện thoại.
    student = Student(head["student_id"], None, None, head["full_name"], head["email"], None)
    courses = tuple(Course(r["code"], r["name"], r["kind"], r["credits"], r["coreq"]) for r in rows)
    return Registration(head["registration_id"], head["semester"], head["submitted_at"],
                        student, courses)
