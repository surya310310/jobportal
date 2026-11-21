from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from functools import wraps


def recruiter_required(view_func):
    @wraps(view_func)
    @login_required
    def wrapper(request, *args, **kwargs):
        if request.user.role != 'recruiter':
            raise PermissionDenied
        return view_func(request, *args, **kwargs)
    return wrapper

def seeker_required(view_func):
    @wraps(view_func)
    @login_required
    def wrapper(request, *args, **kwargs):
        if request.user.role != 'job_seeker':
            raise PermissionDenied
        return view_func(request, *args, **kwargs)
    return wrapper