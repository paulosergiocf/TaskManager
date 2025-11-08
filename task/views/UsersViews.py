from django.shortcuts import redirect, render
from django.views.decorators.csrf import csrf_protect
from django.contrib.auth import logout, authenticate, login
from django.db.models import Q
from django.contrib import messages
from setup import settings

from task.decorators import user_is_authenticated
from task.forms.SystemUserForm import SystemUserForm
from task.models import SystemUser




@user_is_authenticated
def Profile(request):

    params = {
        'version': settings.VERSION,
    }
    return render(request, 'content/users/user.html', params)


@csrf_protect
def signUp(request):
    
    params = {'version': settings.VERSION}
    if request.method == 'POST':
        try:
            usuario = SystemUserForm(request.POST)
            if usuario.is_valid():
                usuario.save()
                messages.success(
                    request, 'Usuário criado com sucesso, faça login para continuar')
                SystemUser.objects.get(username=request.POST.get('username'))
                return redirect('login')

            else:
                messages.warning(
                    request, 'Digite e confira dos dados com atenção')
        except Exception as erro:
                messages.warning(request, erro)
    else:
        form = SystemUserForm()
    return render(request, 'content/users/signup.html', params)


@csrf_protect
def makeLogin(request):
    params = {'version': settings.VERSION}
    if request.method == 'POST':
        try:
            usuario = authenticate(
                request, username=request.POST.get('username', None).lower(), password=request.POST.get('password'))

            if usuario is not None:
                login(request, usuario)
                return redirect('index')
            else:
                messages.warning(request, "Credenciais inválidas.")

        except SystemUser.DoesNotExist:
            messages.warning(request, "Usuário não cadastrado no sistema.")

        except Exception as erro:
            messages.error(request, str(erro))

    return render(request, 'content/users/login.html', params)


def makeLogout(request):
    """
    Descrição
        Desloga usuario do sistema.
    """
    logout(request)
    return redirect('login')
