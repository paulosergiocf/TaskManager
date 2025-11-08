from django import forms
from task.models import SubTask

class SubTaskForm(forms.ModelForm):
    class Meta:
        model = SubTask
        fields = ['description', 'registrarion_date', 'due_date',  'group_task']

    def clean_description(self):
        description = f"{self.cleaned_data['description']}"
        description = description.title()
        
        return description
    
