from rest_framework import serializers

from .models import Task


class TaskSerializer(serializers.ModelSerializer):

    class Meta:
        model = Task

        fields = [
            'id',
            'title',
            'description',
            'is_completed',
            'due_date',
            'created_at',
            'updated_at',
        ]

        read_only_fields = [
            'id',
            'created_at',
            'updated_at',
        ]

        # The user field is intentionally excluded.
        # The view assigns the task owner using the logged-in user.
        extra_kwargs = {
            'title': {
                'error_messages': {
                    'blank': 'Please enter a task title.',
                    'required': 'Please enter a task title.',
                }
            }
        }
