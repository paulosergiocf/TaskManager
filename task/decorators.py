from django.shortcuts import redirect
from django.contrib import messages


def user_is_authenticated(auth_status):
    def _validate_auth(request, *args, **kwargs):
        if not request.user.is_authenticated:
            messages.error(request, "Autentique para acessar a página.")
            return redirect('login')
        return auth_status(request, *args, **kwargs)
    return _validate_auth



