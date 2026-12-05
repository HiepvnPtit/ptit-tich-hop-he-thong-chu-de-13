"""Tạo CSDL SQLite giả lập cho Academic (cấu trúc mới: tách họ/tên, thêm bảng contacts).

Chạy: python -m academic_app.create_db [--path academic_app/academic.db]
Cấu trúc cũ (một bảng students có full_name, email) giữ ở experiments/e7/old_layout.sql cho E7a.
"""
import argparse
import sqlite3
from contextlib import closing
from pathlib import Path

DEFAULT_DB = Path(__file__).resolve().parent / "academic.db"

SCHEMA = """
CREATE TABLE students (
    student_id  TEXT PRIMARY KEY,
    family_name TEXT NOT NULL,          -- họ và tên đệm
    given_name  TEXT NOT NULL           -- tên
);
CREATE TABLE contacts (
    student_id TEXT PRIMARY KEY REFERENCES students(student_id),
    email      TEXT NOT NULL,
    phone      TEXT                     -- không bắt buộc, xuất từ hợp đồng 2.1
);
CREATE TABLE courses (
    code    TEXT PRIMARY KEY,
    name    TEXT NOT NULL,
    kind    TEXT NOT NULL CHECK (kind IN ('THEORY', 'LAB')),
    credits INTEGER NOT NULL,
    coreq   TEXT REFERENCES courses(code)   -- môn lý thuyết đi kèm môn thực hành
);
CREATE TABLE registrations (
    registration_id TEXT PRIMARY KEY,
    student_id      TEXT NOT NULL REFERENCES students(student_id),
    semester        TEXT NOT NULL,
    submitted_at    TEXT NOT NULL
);
CREATE TABLE registration_courses (
    registration_id TEXT NOT NULL REFERENCES registrations(registration_id),
    position        INTEGER NOT NULL,       -- thứ tự môn trong phiếu
    course_code     TEXT NOT NULL REFERENCES courses(code),
    PRIMARY KEY (registration_id, position)
);
"""

# (mã SV, họ và tên đệm, tên, email, điện thoại)
STUDENTS = [
    ("SV20260001", "Nguyễn Minh", "An", "an.nguyen@example.org", "0912345678"),
    ("SV20260002", "Trần Thị", "Bình", "binh.tran@example.org", "0987654321"),
    ("SV20260003", "Lê Văn", "Cường", "cuong.le@example.org", None),
    ("SV20260004", "Phạm Thu", "Dung", "dung.pham@example.org", "0901234567"),
]
COURSES = [
    ("IS301", "Tích hợp hệ thống", "THEORY", 3, None),
    ("IS302", "Thực hành tích hợp hệ thống", "LAB", 1, "IS301"),
    ("IS303", "Cơ sở dữ liệu phân tán", "THEORY", 3, None),
    ("IS304", "Kiến trúc hướng dịch vụ", "THEORY", 3, None),
    ("IS305", "Thực hành cơ sở dữ liệu phân tán", "LAB", 1, "IS303"),
]
# Tổng tiền mong đợi (biểu phí ở docs/huong-dan/03): 0001 = 2.550.000, 0002 = 3.600.000,
# 0003 = 1.800.000, 0004 (2026-2) = 2.640.000.
REGISTRATIONS = [
    ("REG-2026-0001", "SV20260001", "2026-1", "2026-08-15T09:30:00", ["IS301", "IS302"]),
    ("REG-2026-0002", "SV20260002", "2026-1", "2026-08-16T14:00:00", ["IS303", "IS304"]),
    ("REG-2026-0003", "SV20260003", "2026-1", "2026-08-17T08:15:00", ["IS301"]),
    ("REG-2026-0004", "SV20260004", "2026-2", "2026-12-20T10:00:00", ["IS303", "IS305"]),
]


def create_db(path=DEFAULT_DB):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.unlink(missing_ok=True)
    with closing(sqlite3.connect(path)) as conn, conn:
        conn.executescript(SCHEMA)
        conn.executemany("INSERT INTO students VALUES (?, ?, ?)", [s[:3] for s in STUDENTS])
        conn.executemany("INSERT INTO contacts VALUES (?, ?, ?)",
                         [(s[0], s[3], s[4]) for s in STUDENTS])
        conn.executemany("INSERT INTO courses VALUES (?, ?, ?, ?, ?)", COURSES)
        for reg_id, student_id, semester, submitted_at, codes in REGISTRATIONS:
            conn.execute("INSERT INTO registrations VALUES (?, ?, ?, ?)",
                         (reg_id, student_id, semester, submitted_at))
            conn.executemany("INSERT INTO registration_courses VALUES (?, ?, ?)",
                             [(reg_id, i, code) for i, code in enumerate(codes, start=1)])
    return path


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--path", default=DEFAULT_DB, help="tệp SQLite sẽ tạo (ghi đè)")
    print(f"Đã tạo {create_db(parser.parse_args().path)}")
