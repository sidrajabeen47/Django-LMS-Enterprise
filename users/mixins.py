from django.contrib.auth.mixins import AccessMixin
from django.shortcuts import redirect
from django.contrib import messages

class InstructorRequiredMixin(AccessMixin):
    """Verify that the current user is authenticated and is an instructor."""
    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return self.handle_no_permission()
        if not request.user.is_instructor:
            messages.error(request, "Access denied. Instructor privileges required.")
            return redirect('course_list')
        return super().dispatch(request, *args, **kwargs)

class StudentRequiredMixin(AccessMixin):
    """Verify that the current user is authenticated and is a student."""
    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return self.handle_no_permission()
        if not request.user.is_student:
            messages.error(request, "Access denied. Student privileges required.")
            return redirect('dashboard')
        return super().dispatch(request, *args, **kwargs)