from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import ListView, DetailView, CreateView, View
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.db.models import Q
from django.http import Http404
from users.mixins import InstructorRequiredMixin, StudentRequiredMixin
from .models import Course, Lesson, Enrollment, Quiz, Question, Option, Certificate, Assignment, AssignmentSubmission
from .forms import CourseForm, LessonForm, AssignmentSubmissionForm


class CourseListView(ListView):
    model = Course
    template_name = 'courses/course_list.html'
    context_object_name = 'courses'
    paginate_by = 6

    def get_queryset(self):
        query = self.request.GET.get('q')
        if query:
            return Course.objects.filter(
                Q(title__icontains=query) | Q(description__icontains=query)
            )
        return Course.objects.all().order_by('-created_at')


class CourseDetailView(DetailView):
    model = Course
    template_name = 'courses/course_detail.html'
    slug_field = 'slug'
    context_object_name = 'course'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        if self.request.user.is_authenticated and hasattr(self.request.user, 'is_student') and self.request.user.is_student:
            context['is_enrolled'] = Enrollment.objects.filter(
                student=self.request.user, 
                course=self.object
            ).exists()
        return context


class CourseCreateView(InstructorRequiredMixin, CreateView):
    model = Course
    form_class = CourseForm
    template_name = 'courses/course_form.html'
    success_url = reverse_lazy('dashboard')

    def form_valid(self, form):
        form.instance.instructor = self.request.user
        return super().form_valid(form)


class EnrollView(StudentRequiredMixin, View):
    def post(self, request, slug):
        course = get_object_or_404(Course, slug=slug)
        Enrollment.objects.get_or_create(student=request.user, course=course)
        return redirect('course_classroom', slug=course.slug)


class ClassroomView(LoginRequiredMixin, DetailView):
    model = Course
    template_name = 'courses/classroom.html'
    slug_field = 'slug'
    context_object_name = 'course'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        enrollment = get_object_or_404(Enrollment, student=self.request.user, course=self.object)
        
        active_lesson_id = self.request.GET.get('lesson')
        if active_lesson_id:
            active_lesson = get_object_or_404(Lesson, id=active_lesson_id, course=self.object)
        else:
            active_lesson = self.object.lessons.first()

        # Check for Assignment and User Submission
        user_submission = None
        if active_lesson and hasattr(active_lesson, 'assignment'):
            user_submission = AssignmentSubmission.objects.filter(
                assignment=active_lesson.assignment,
                student=self.request.user
            ).first()

        context['active_lesson'] = active_lesson
        context['enrollment'] = enrollment
        context['progress'] = enrollment.progress_percentage()
        context['completed_lessons'] = enrollment.completed_lessons.all()
        context['user_submission'] = user_submission
        return context


class CompleteLessonView(LoginRequiredMixin, View):
    def post(self, request, lesson_id):
        lesson = get_object_or_404(Lesson, id=lesson_id)
        enrollment = get_object_or_404(Enrollment, student=request.user, course=lesson.course)
        
        enrollment.completed_lessons.add(lesson)
        
        # Automatic certificate generation when 100% complete
        if enrollment.progress_percentage() == 100:
            Certificate.objects.get_or_create(student=request.user, course=lesson.course)

        return redirect(f"/courses/{lesson.course.slug}/classroom/?lesson={lesson.id}")


class SubmitAssignmentView(LoginRequiredMixin, View):
    def post(self, request, assignment_id):
        assignment = get_object_or_404(Assignment, id=assignment_id)
        file = request.FILES.get('file')

        if file:
            AssignmentSubmission.objects.update_or_create(
                assignment=assignment,
                student=request.user,
                defaults={'file': file}
            )

        return redirect(f"/courses/{assignment.lesson.course.slug}/classroom/?lesson={assignment.lesson.id}")


class CertificateView(LoginRequiredMixin, DetailView):
    model = Certificate
    template_name = 'courses/certificate.html'
    context_object_name = 'certificate'

    def get_object(self):
        course = get_object_or_404(Course, slug=self.kwargs['slug'])
        enrollment = get_object_or_404(Enrollment, student=self.request.user, course=course)

        # Generate or fetch the certificate dynamically if user reached 100% completion
        if enrollment.progress_percentage() == 100:
            certificate, _ = Certificate.objects.get_or_create(
                student=self.request.user,
                course=course
            )
            return certificate

        # Raise 404 error if user tries to access certificate before 100% completion
        raise Http404("You have not completed this course yet.")


class TakeQuizView(LoginRequiredMixin, View):
    def get(self, request, quiz_id):
        quiz = get_object_or_404(Quiz, id=quiz_id)
        return render(request, 'courses/quiz.html', {'quiz': quiz})

    def post(self, request, quiz_id):
        quiz = get_object_or_404(Quiz, id=quiz_id)
        questions = quiz.questions.all()
        correct_count = 0

        for question in questions:
            selected_option_id = request.POST.get(f"question_{question.id}")
            if selected_option_id:
                try:
                    option = Option.objects.get(id=selected_option_id)
                    if option.is_correct:
                        correct_count += 1
                except Option.DoesNotExist:
                    pass

        score = int((correct_count / questions.count()) * 100) if questions.count() > 0 else 0
        passed = score >= quiz.pass_mark

        if passed:
            enrollment = Enrollment.objects.get(student=request.user, course=quiz.lesson.course)
            enrollment.completed_lessons.add(quiz.lesson)
            
            # Check for certificate creation if quiz completed the last remaining lesson
            if enrollment.progress_percentage() == 100:
                Certificate.objects.get_or_create(student=request.user, course=quiz.lesson.course)

        return render(request, 'courses/quiz_result.html', {
            'quiz': quiz,
            'score': score,
            'passed': passed
        })