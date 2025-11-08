from django.db import models
from django.contrib.auth.hashers import make_password
from django.contrib.auth.models import AbstractUser

class SystemUser(AbstractUser):
    username = models.CharField(max_length=50, unique=True)
    email = models.EmailField(blank=False, max_length=320, unique=True)
    validate_email = models.BooleanField(default=False)
    
    def __str__(self):
        return self.username
    
    def save(self, *args, **kwargs):
        self.password = make_password(self.password)
        super().save(*args, **kwargs)

class Task(models.Model):
    name = models.CharField(max_length=250)
    description = models.TextField(max_length=1000)
    start_date = models.DateField()
    end_date = models.DateField(null=True, blank=True)
    user = models.ForeignKey(SystemUser, on_delete=models.CASCADE)
    status = models.BooleanField(default=True)

    def __str__(self):
        return self.name
    
    def completed_subtasks_percentage(self):
        """ Returns the percentage of completed subtasks for this task """
        total = self.subtask_set.count()
        if total == 0:
            return 0
        completed = self.subtask_set.filter(status=True).count()
        return int((completed / total) * 100)
    
    def completed_subtasks_for_week_percentage(self, week_start, week_end):
        subtasks = SubTask.objects.filter(group_task=self, due_date__gte=week_start, due_date__lte=week_end)
        total = subtasks.count()
        if len(subtasks) == 0:
            return 0
        completed = subtasks.filter(status=True).count()
        return int((completed / total) * 100)
    
    def list_weeks(self):
        from task.util.date_util import DateUtil
        weeks =  DateUtil.week_list(self.start_date, self.end_date)
        weeks_percentage = []
        for week in weeks:
            percentage = self.completed_subtasks_for_week_percentage(week[0], week[1])
            weeks_percentage.append((week, percentage))
        return weeks_percentage

class SubTask(models.Model):
    description = models.CharField(max_length=250)
    registration_date = models.DateTimeField()
    due_date = models.DateField()
    status = models.BooleanField(default=False)
    group_task = models.ForeignKey(Task, on_delete=models.CASCADE)

    def list_weeks(self):
        from task.util.date_util import DateUtil
        weeks =  DateUtil.week_list(self.group_task.start_date, self.group_task.end_date).orderby("due_date")
        weeks_and_subtasks = []
        for week in weeks:
            subtasks_on_week = SubTask.objects.filter(group_task=self, due_date__gte=week[0], due_date__lte=week[1])
            weeks_and_subtasks.append((week, subtasks_on_week))
        return weeks_and_subtasks
    