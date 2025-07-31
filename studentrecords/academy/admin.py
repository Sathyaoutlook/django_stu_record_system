
from django.contrib import admin
from .models import Student, Course, Enrollment

class EnrollmentInline(admin.TabularInline):
    model = Enrollment
    extra = 1

class StudentAdmin(admin.ModelAdmin):
    list_display = ('name', 'student_id', 'email')
    search_fields = ('name', 'student_id')
    inlines = [EnrollmentInline]

class CourseAdmin(admin.ModelAdmin):
    list_display = ('code', 'title', 'credits')
    search_fields = ('code', 'title')

class EnrollmentAdmin(admin.ModelAdmin):
    list_display = ('student', 'course', 'grade', 'semester')
    list_filter = ('semester', 'grade')
    search_fields = ('student__name', 'course__title')

admin.site.register(Student, StudentAdmin)
admin.site.register(Course, CourseAdmin)
admin.site.register(Enrollment, EnrollmentAdmin)
