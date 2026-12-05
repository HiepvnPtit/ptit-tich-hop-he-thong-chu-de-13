"""SQL -> dữ liệu trung gian. Đây là nơi duy nhất biết cấu trúc bảng.

Đổi cấu trúc CSDL (E7a) chỉ phải sửa tệp này: render.py, XSD, XSLT và Finance không đổi.
"""
import sqlite3
from contextlib import contextmanager
from dataclasses import dataclass
from pathlib import Path
from typing import Optional


@dataclass(frozen=True)
class Student:
    student_id: str
    family_name: Optional[str]
    given_name: Optional[str]
    full_name: str
    email: str
    phone: Optional[str]


@dataclass(frozen=True)
class Course:
    code: str
    name: str
    kind: str
    credits: int
    coreq: Optional[str]


@dataclass(frozen=True)
class Registration:
    registration_id: str
    semester: str
    submitted_at: str
    student: Student
    courses: tuple


@contextmanager
def connect(path):
    """Mở CSDL chỉ đọc và luôn đóng kết nối khi xong."""
    conn = sqlite3.connect(f"file:{Path(path).as_posix()}?mode=ro", uri=True)
    conn.row_factory = sqlite3.Row
    try:
        yield conn
    finally:
        conn.close()


def get_registration(conn, registration_id):
    """Trả Registration, hoặc None nếu không có phiếu."""
    head = conn.execute(
        """SELECT r.registration_id, r.semester, r.submitted_at, s.student_id,
                  s.family_name, s.given_name, c.email, c.phone
           FROM registrations r
           JOIN students s ON s.student_id = r.student_id
           JOIN contacts c ON c.student_id = s.student_id
           WHERE r.registration_id = ?""", (registration_id,)).fetchone()
    if head is None:
        return None
    rows = conn.execute(
        """SELECT co.code, co.name, co.kind, co.credits, co.coreq
           FROM registration_courses rc JOIN courses co ON co.code = rc.course_code
           WHERE rc.registration_id = ? ORDER BY rc.position""", (registration_id,)).fetchall()
    student = Student(head["student_id"], head["family_name"], head["given_name"],
                      f"{head['family_name']} {head['given_name']}", head["email"], head["phone"])
    courses = tuple(Course(r["code"], r["name"], r["kind"], r["credits"], r["coreq"]) for r in rows)
    return Registration(head["registration_id"], head["semester"], head["submitted_at"],
                        student, courses)


def list_registration_ids(conn):
    return [row[0] for row in conn.execute(
        "SELECT registration_id FROM registrations ORDER BY registration_id")]
