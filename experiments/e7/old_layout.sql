-- Cấu trúc CSDL CŨ của Academic (trước khi tách họ/tên và tách bảng contacts).
-- Giữ lại để làm E7a: so XML 2.0 xuất từ CSDL cũ và CSDL mới.
CREATE TABLE students (
    student_id TEXT PRIMARY KEY,
    full_name  TEXT NOT NULL,
    email      TEXT NOT NULL
);
CREATE TABLE courses (
    code    TEXT PRIMARY KEY,
    name    TEXT NOT NULL,
    kind    TEXT NOT NULL CHECK (kind IN ('THEORY', 'LAB')),
    credits INTEGER NOT NULL,
    coreq   TEXT REFERENCES courses(code)
);
CREATE TABLE registrations (
    registration_id TEXT PRIMARY KEY,
    student_id      TEXT NOT NULL REFERENCES students(student_id),
    semester        TEXT NOT NULL,
    submitted_at    TEXT NOT NULL
);
CREATE TABLE registration_courses (
    registration_id TEXT NOT NULL REFERENCES registrations(registration_id),
    position        INTEGER NOT NULL,
    course_code     TEXT NOT NULL REFERENCES courses(code),
    PRIMARY KEY (registration_id, position)
);
