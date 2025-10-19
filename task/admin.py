from django.contrib import admin

from task.models import SystemUser, Task, SubTask

@admin.register(SystemUser)
class SystemUserAdmin(admin.ModelAdmin):
    list_display = ('username', 'email', 'validate_email')
    search_fields = ('username', 'email')
    
@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ('name', 'start_date', 'user', 'status')  
    search_fields = ('name', 'description') 
    list_filter = ('status', 'user')  
    ordering = ('start_date',) 

@admin.register(SubTask)
class SubTaskAdmin(admin.ModelAdmin):
    list_display = ('description', 'registrarion_date', 'due_date', 'status', 'task_name')
    search_fields = ('description',)
    list_filter = ('status', 'group_task')
    ordering = ('registrarion_date',)

    def task_name(self, obj):
        if not obj.group_task:
            return '-'
        return obj.group_task.name
    task_name.admin_order_field = 'group_task__name'
    task_name.short_description = 'Task'


