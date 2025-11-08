from django.shortcuts import render
from task.decorators import user_is_authenticated
from task.models import Task
from setup import settings

@user_is_authenticated
def index(request):
    task = Task.objects.all().filter(user=request.user) or None,
    if isinstance(task, tuple):
        task = task[0]

    params = {
        'version':settings.VERSION,
        'tasks':task,
    }

    return render(request, 'index.html', params)

