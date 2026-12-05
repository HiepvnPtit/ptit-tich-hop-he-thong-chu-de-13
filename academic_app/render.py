"""Dữ liệu trung gian -> XML Academic theo phiên bản 2.0 / 2.1 / 3.0.

Không biết gì về CSDL: chỉ nhận Registration từ repository.py.
"""
from lxml import etree

AC_NS = "http://university.example/academic"
AC3_NS = "http://university.example/academic/v3"
VERSIONS = ("2.0", "2.1", "3.0")


def _student_fields(student, version):
    fields = [("studentId", student.student_id)]
    if version == "3.0":
        if not (student.family_name and student.given_name):
            raise ValueError(f"{student.student_id}: thiếu họ/tên tách riêng, không xuất được bản 3.0")
        fields += [("familyName", student.family_name), ("givenName", student.given_name)]
    else:
        fields.append(("fullName", student.full_name))
    fields.append(("email", student.email))
    if version != "2.0" and student.phone:
        fields.append(("phone", student.phone))
    return fields


def render(registration, version="2.1"):
    """Trả bytes UTF-8 có khai báo XML."""
    if version not in VERSIONS:
        raise ValueError(f"phiên bản không hỗ trợ: {version}")
    ns = AC3_NS if version == "3.0" else AC_NS
    q = f"{{{ns}}}"
    root = etree.Element(q + "registration", nsmap={None: ns})
    root.set("schemaVersion", version)
    root.set("registrationId", registration.registration_id)
    root.set("semester", registration.semester)
    root.set("submittedAt", registration.submitted_at)

    student = etree.SubElement(root, q + "student")
    for name, value in _student_fields(registration.student, version):
        etree.SubElement(student, q + name).text = value

    courses = etree.SubElement(root, q + "courses")
    for item in registration.courses:
        course = etree.SubElement(courses, q + "course", kind=item.kind)
        if item.coreq:
            course.set("coreq", item.coreq)
        etree.SubElement(course, q + "courseCode").text = item.code
        etree.SubElement(course, q + "courseName").text = item.name
        etree.SubElement(course, q + "credits").text = str(item.credits)
    return etree.tostring(root, encoding="UTF-8", xml_declaration=True, pretty_print=True)
