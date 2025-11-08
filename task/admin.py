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
    list_display = ('description', 'due_date', 'status', 'group_task', 'registration_date')
    search_fields = ('description', 'due_date')
    list_filter = ('due_date','status', 'group_task')
    ordering = ('registration_date',)


