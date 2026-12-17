from django.urls import path
from . import views
from rest_framework.routers import SimpleRouter
from .views import TaskViewSet

router = SimpleRouter()
router.register('tasks', TaskViewSet, basename='task')

urlpatterns = [
    # List all tasks and create a new task
    path("tasks/", views.task_list_create, name="task_list_create"),

    # Retrieve, update, and delete a specific task
    path("tasks/<int:pk>/", views.task_detail, name="task_detail"),
]
