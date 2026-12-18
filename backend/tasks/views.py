from rest_framework import permissions, viewsets
from .models import Task
from .serializers import TaskSerializer

class TaskViewSet(viewsets.ModelViewSet):
    """
    GET    /api/tasks/        list my tasks
    POST   /api/tasks/        create a task
    GET    /api/tasks/<id>/   one task
    PATCH  /api/tasks/<id>/   change some fields
    PUT    /api/tasks/<id>/   replace the task
    DELETE /api/tasks/<id>/   delete the task
    """
    serializer_class = TaskSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
         # Only the logged-in user's tasks. Another user's task id returns 404.
        return Task.objects.filter(user=self.request.user)
    def perform_create(self, serializer):
        serializer.save(user=self.request.user)