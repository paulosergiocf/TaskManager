from django.shortcuts import render
from task.models import Task, SubTask
from setup import settings

def index(request):
    task = Task.objects.all().filter(user=request.user) or None,
    # handle accidental trailing comma (task may be a 1-tuple)
    if isinstance(task, tuple):
        task = task[0]

    subtasks = SubTask.objects.filter(group_task__in=task) if task else None
    
    params = {
        'version':settings.VERSION,
        'tasks':task,
        'subtasks':subtasks}
        
    

    return render(request, 'index.html', params)

