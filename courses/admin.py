from django.contrib import admin
from .models import Course, Lesson, Assignment, AssignmentSubmission, Quiz, Question, Option, Enrollment, Certificate

class OptionInline(admin.TabularInline):
    model = Option
    extra = 4

class QuestionAdmin(admin.ModelAdmin):
    inlines = [OptionInline]

class LessonInline(admin.StackedInline):
    model = Lesson
    extra = 1

class CourseAdmin(admin.ModelAdmin):
    list_display = ('title', 'instructor', 'created_at')
    prepopulated_fields = {'slug': ('title',)}
    inlines = [LessonInline]

admin.site.register(Course, CourseAdmin)
admin.site.register(Question, QuestionAdmin)
admin.site.register(Quiz)
admin.site.register(Enrollment)
admin.site.register(Certificate)
admin.site.register(AssignmentSubmission)
admin.site.register(Assignment)