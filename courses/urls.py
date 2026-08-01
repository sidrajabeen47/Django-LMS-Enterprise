from django.urls import path
from .views import (
    CourseListView, CourseDetailView, CourseCreateView, 
    EnrollView, ClassroomView, CompleteLessonView, TakeQuizView,SubmitAssignmentView, CertificateView
)

urlpatterns = [
    path('', CourseListView.as_view(), name='course_list'),
    path('create/', CourseCreateView.as_view(), name='course_create'),
    path('<slug:slug>/', CourseDetailView.as_view(), name='course_detail'),
    path('<slug:slug>/enroll/', EnrollView.as_view(), name='enroll'),
    path('<slug:slug>/classroom/', ClassroomView.as_view(), name='course_classroom'),
    path('lesson/<int:lesson_id>/complete/', CompleteLessonView.as_view(), name='complete_lesson'),
    path('quiz/<int:quiz_id>/', TakeQuizView.as_view(), name='take_quiz'),
    path('assignment/<int:assignment_id>/submit/', SubmitAssignmentView.as_view(), name='submit_assignment'),
    path('courses/<slug:slug>/certificate/', CertificateView.as_view(), name='course_certificate'),
]


