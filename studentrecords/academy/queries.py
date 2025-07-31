
from .models import Student, Course, Enrollment

def get_courses_for_student(student_id):
    return Course.objects.filter(enrollment__student__student_id=student_id)

def get_students_in_course(course_code):
    return Student.objects.filter(enrollment__course__code=course_code)
