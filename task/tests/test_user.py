import pytest
from django.contrib.auth.hashers import check_password
# from task.models import SystemUser

class Teste():
    def teste(self):
        assert True

import pytest
from django.conf import settings
from django.test.utils import setup_test_environment

@pytest.fixture(autouse=True)
def setup_django():
    if not settings.configured:
        setup_test_environment()
        settings.configure()


# @pytest.mark.django_db
# class TestSystemUser:

#     def test_user_str(self):
#         usuario = SystemUser(username="user_test", email="user@test.com")
#         assert str(usuario) == "user_test"

#     def test_user_save_method(self):
#         usuario = SystemUser(username="user_test", email="user@test.com", password="password123")
#         usuario.save()
#         # Verifica se a senha foi criptografada
#         assert check_password("password123", usuario.password) is True

    