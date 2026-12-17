
from rest_framework import viewsets, permissions

from .models import Task
from .serializers import TaskSerializer


class TaskViewSet(viewsets.ModelViewSet):
    """
    GET /api/tasks/          - List my tasks
    POST /api/tasks/         - Create a task
    GET /api/tasks/<id>/     - Retrieve one task
    PATCH /api/tasks/<id>/   - Update some fields
    PUT /api/tasks/<id>/     - Replace the task
    DELETE /api/tasks/<id>/  - Delete a task
    """

    serializer_class = TaskSerializer
    permission_classes = [permissions.IsAuthenticated]

    # Only show the logged-in user's tasks.
    # Another user's task ID returns 404.
    def get_queryset(self):
        return Task.objects.filter(user=self.request.user)

    # Automatically assign the logged-in user as task owner.
    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
