import pytest
from django.utils import timezone
from task.models import SubTask, Task  

@pytest.mark.django_db
class TestSubTaskModel:

    @pytest.fixture
    def task(self):
        return Task.objects.create(
            name="Test Task",
            start_date=timezone.now(),
            end_date=timezone.now().date() + timezone.timedelta(days=7)
        )

    @pytest.fixture
    def subtask(self, task):
        return SubTask.objects.create(
            description="Test SubTask",
            registration_date=timezone.now(),
            due_date=timezone.now().date() + timezone.timedelta(days=3),
            status=False,
            group_task=task
        )

    def test_update_subtask(self, subtask):
        # Update fields of the subtask
        subtask.description = "Updated SubTask"
        subtask.status = True
        subtask.save()

        # Reload the object from the database
        updated_subtask = SubTask.objects.get(id=subtask.id)
        
        # Assertions to check if the update was successful
        assert updated_subtask.description == "Updated SubTask"
        assert updated_subtask.status is True

