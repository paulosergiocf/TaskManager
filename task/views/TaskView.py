from datetime import datetime
from django.utils import timezone
from django.conf import settings
from django.shortcuts import redirect, render
from task.decorators import user_is_authenticated
from task.models import Task
from django.contrib import messages
from django.views.decorators.csrf import csrf_protect

from task.util.date_util import DateUtil


@user_is_authenticated
def task(request, task_id):
    task = Task.objects.get(id=task_id) or None
    params = {
        'version':settings.VERSION,
        'task':task,
    }
    return render(request, 'content/task/task.html', params)


@csrf_protect
@user_is_authenticated
def create_task(request):

    today_date = timezone.now().date()
    
    params = {
        'version':settings.VERSION,
        'today_date':today_date
        }

    if request.method == 'POST':
        try:
            if request.POST.get('typeButton') == 'createTaskType':

                start_date = request.POST.get('start_date')
                date = datetime.strptime(start_date, '%Y-%m-%d').date()
                end_date = DateUtil.get_final_date(date)
    
                new_task = Task.objects.create(
                    name=request.POST.get('name'),
                    description=request.POST.get('description'),
                    start_date=start_date,
                    end_date=end_date.strftime('%Y-%m-%d'),
                    user=request.user
                )
                new_task.save()
                messages.success(request, "Task criada com sucesso!")
                return redirect('index')

        except Exception as error:
                messages.error(request, error)
   
        
    return render(request, 'content/task/task_create.html', params)

@user_is_authenticated
def delete_task(request, task_id):

    try:
        task = Task.objects.get(id=task_id) or None
        if task:
            task.delete()
            messages.success(request, "Task apagada com sucesso!")
            return redirect('index')

        messages.warning(request, "Nehuma task encontrada para deleção")
    except Exception as e:
        messages.error(request, "Erro ao deletar tarefa: {}".format(e))
   
    return redirect('index')
    
@csrf_protect
@user_is_authenticated
def update_task(request, task_id):
    task = Task.objects.get(id=task_id) or None
    today_date = timezone.now().date()
    
    params = {
        'version':settings.VERSION,
        'today_date':today_date,
        'task':task
        }

    if request.method == 'POST':
        try:
            if request.POST.get('typeButton') == 'createTaskType':
                if not task or request.user.id != task.user.id:
                    messages.error(request, "Alteração inválida")
                    return redirect('index')

                task.name = request.POST.get('name')
                task.description=request.POST.get('description')
                task.save()

                messages.success(request, "Task atualizada com sucesso!")
                return redirect('index')

        except Exception as error:
                messages.error(request, error)
   
        
    return render(request, 'content/task/task_update.html', params)
        