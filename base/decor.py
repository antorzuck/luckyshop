from django.shortcuts import redirect
from functools import wraps
from base.models import Profile


def agent_required(view_func):
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):

        if not request.user.is_authenticated:
            return redirect('/')

        profile = Profile.objects.filter(user=request.user).first()

        if not profile or not profile.is_agent:
            return redirect('/')

        return view_func(request, *args, **kwargs)

    return wrapper
