from django.http import JsonResponse
from django.shortcuts import render, redirect
from task.decorators import user_is_authenticated
from task.models import Task, SubTask
from setup import settings
from datetime import datetime, timedelta
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from task.util.date_util import DateUtil
from django.views.decorators.csrf import csrf_protect
from django.contrib import messages


@user_is_authenticated
def subtasks(request):
    task = Task.objects.all().filter(user=request.user) or None,

    if isinstance(task, tuple):
        task = task[0]


    today = datetime.today().date() - timedelta(days=0)
    subtasks = SubTask.objects.filter(group_task__in=task, due_date=today) if task else None

    week_start, week_end=DateUtil.get_week_range(today)

    subtask_for_week = SubTask.objects.filter(group_task__in=task, due_date__gte=week_start, due_date__lte=week_end) if task else None
    subtask_for_week = subtask_for_week.order_by('due_date') if subtask_for_week else None

    total = subtask_for_week.count() if subtask_for_week else 0
    complete = subtask_for_week.filter(status=True).count() if subtask_for_week else 0
    porcentage = int((complete / total) * 100) if total > 0 else 0

    list_group_by_date = {}
    if subtask_for_week:
        for subtask in subtask_for_week:
            due_date_str = subtask.due_date.strftime('%A | %Y-%m-%d')
            if due_date_str not in list_group_by_date:
                list_group_by_date[due_date_str] = []
            list_group_by_date[due_date_str].append(subtask)
        subtask_for_week = list_group_by_date

    params = {
        'version':settings.VERSION,
        'tasks':task,
        'subtasks':subtask_for_week,
        'today': today,
        'complete': porcentage,
        'list_group_by_date': list_group_by_date,
        }
        
    
    return render(request, 'content/subtask/subtasks.html', params)


@user_is_authenticated
def delete_subtasks(request, subtask_id):
    subtask = SubTask.objects.get(id=subtask_id)
    due_date = subtask.due_date

    while True:    
        if DateUtil.is_date_greater(date=due_date, end_date=subtask.group_task.end_date):
            break
        
        subtask_to_delete = SubTask.objects.filter(group_task=subtask.group_task, due_date=due_date, description=subtask.description) or None
        if subtask_to_delete:
            subtask_to_delete.delete()

        due_date = DateUtil.get_next_week_date(due_date)
    messages.success(request, "Subtask deletada com sucesso!")

    return redirect('subtasks')
    
        
@user_is_authenticated
def update_subtasks(request, subtask_id):
    subtask = SubTask.objects.get(id=subtask_id)
    params = {
        'version':settings.VERSION,
        'subtask':subtask,
        }
    
    if not subtask or request.user.id != subtask.group_task.user.id:
        messages.error(request, "Subtask inválida")
        return redirect('subtasks')
    
    params["today_date"] = datetime.today().date()

    if request.method == 'POST':
        
        if request.POST.get('typeButton') == 'updateSubtasktype':
            description = request.POST.get('description')
            subtasks = []
            date = subtask.due_date

            while True:
                subtask_filter = None
                if DateUtil.is_date_greater(date=date, end_date=subtask.group_task.end_date):
                    break

                subtask_filter = SubTask.objects.get(description=subtask.description, due_date=date) or None
                
                subtasks.append(subtask_filter)
                date = DateUtil.get_next_week_date(date)

          
            for subtask_item in subtasks:
                if description  and not subtask_item.status:
                    subtask_item.description=description
                    subtask_item.save()
                
            messages.success(request, "Subtask atualizada com sucesso!")
            return redirect('index')
            
    return render(request, 'content/subtask/subtasks_update.html', params)


@csrf_protect
@user_is_authenticated
def create_subtasks(request, subtask_id):
    task = Task.objects.get(user=request.user, id=subtask_id) or None

    if not task or request.user.id != task.user.id:
        messages.error(request, "Task inválida")
        return redirect('subtasks')
    
    today_date = datetime.today().date()
    
    params = {
        'version':settings.VERSION,
        'task':task,
        'today_date':today_date
        }

    if request.method == 'POST':
        try:
            if request.POST.get('typeButton') == 'createSubtasktype':
                description = request.POST.get('description')
                due_date = request.POST.get('due_date')
                if description and due_date:
                    date = datetime.strptime(due_date, '%Y-%m-%d').date()
                    while True:
                        print(date)
                        new_subtask = SubTask(
                            description=description,
                            registration_date=datetime.now(),
                            due_date=date,
                            status=False,
                            group_task = task
                        )                        
                        if DateUtil.is_date_greater(date=date, end_date=task.end_date):
                            break
                        new_subtask.save()
                        date = DateUtil.get_next_week_date(date)

                messages.success(request, "Subtask criada com sucesso!")
                return redirect('subtasks')

        except Exception as error:
                messages.error(request, error)
   
        
    return render(request, 'content/subtask/subtasks_create.html', params)


@user_is_authenticated
@require_POST
def toggle_subtask(request, subtask_id):
    subtask = SubTask.objects.get(id=subtask_id)
    new_status = False if subtask.status else True
    subtask.status = new_status
    subtask.save()
    
    return JsonResponse({'status': new_status, 'task_id': subtask.id})


