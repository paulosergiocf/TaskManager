# forms.py
from django import forms
from task.models import SystemUser

class SystemUserForm(forms.ModelForm):
    class Meta:
        model = SystemUser
        fields = ['username', 'email', 'password']
        

    def clean_nome(self):
        """
        Formata nome recebido para salvar como a primeira letra maiuscula no banco de dados.
        """
        username = f"{self.cleaned_data['username']}"
        username = username.lower()
        
        return username
    

