import task
from task.views import index, makeLogin, makeLogout, Profile, signUp
from task.views import task, create_task, delete_task, update_task
from django.urls import path

from task.views import create_subtasks, toggle_subtask, subtasks,delete_subtasks, update_subtasks

urlpatterns = [
    path('', index, name='index'),
    # ---------------- Accounts ----------------#
    path('signUp/', signUp, name='signUp'),
    path('login/', makeLogin, name='login'),
    path('logout/', makeLogout, name='logout'),
    path('user/Profile/', Profile, name='Profile'),
    path('tasks/<int:task_id>/', task, name='task'),
    path('tasks/createTask', create_task, name='createTask'),
    path('tasks/<int:task_id>/delete', delete_task, name='deleteTask'),
    path('tasks/<int:task_id>/update', update_task, name='updateTask'),
    path('subtasks', subtasks, name='subtasks'),
    path('subtask/<int:subtask_id>/toggle/', toggle_subtask, name='toggle_subtask'),
    path('subtasks/<int:subtask_id>/delete/', delete_subtasks, name='deleteSubtask'),
    path('subtasks/<int:subtask_id>/update/', update_subtasks, name='updateSubtask'),
    path('subtasks/<int:subtask_id>/create/', create_subtasks, name='createSubtask'),
]