from django.shortcuts import render, redirect
from django.views.generic import CreateView, TemplateView
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin
from .forms import CustomUserCreationForm
from courses.models import Course, Enrollment

class RegisterView(CreateView):
    form_class = CustomUserCreationForm
    template_name = 'registration/register.html'
    success_url = reverse_lazy('login')

class DashboardView(LoginRequiredMixin, TemplateView):
    template_name = 'dashboard.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        user = self.request.user
        
        if user.is_instructor:
            context['created_courses'] = Course.objects.filter(instructor=user)
            context['total_students'] = Enrollment.objects.filter(course__instructor=user).count()
        else:
            context['enrollments'] = Enrollment.objects.filter(student=user).select_related('course')
            
        return context