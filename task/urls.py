from task.views import index, makeLogin, makeLogout, Profile, signUp
from django.urls import path

urlpatterns = [
    path('', index, name='index'),
    # ---------------- Accounts ----------------#
    path('signUp/', signUp, name='signUp'),
    path('login/', makeLogin, name='login'),
    path('logout/', makeLogout, name='logout'),
    path('user/Profile/', Profile, name='Profile'),
]