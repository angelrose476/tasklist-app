
from datetime import timedelta

from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand
from django.utils import timezone

from tasks.models import Task


User = get_user_model()

# Development-only password. Never use a fixed password on a real server.
DEMO_PASSWORD = 'Demo12345!'

# (title, description, completed?, due date = today + N days)
JORDAN_TASKS = [
    (
        'Review Q3 product roadmap',
        'Check the milestones and note any risks.',
        False,
        0,
    ),
    (
        'Send project update to the team',
        "Share this week's progress and blockers.",
        True,
        -2,
    ),
    (
        'Prepare launch checklist',
        'List every step needed before launch day.',
        False,
        3,
    ),
    (
        'Schedule design review',
        'Book a time with the design team.',
        True,
        -1,
    ),
    (
        'Write release notes',
        'Summarize what changed in this version.',
        False,
        5,
    ),
    (
        'Update the project README',
        'Add setup and run instructions.',
        True,
        -4,
    ),
    (
        'Fix login page spacing',
        'Align the form fields with the design.',
        True,
        -5,
    ),
    (
        'Back up the database',
        'Run the backup and test a restore.',
        False,
        7,
    ),
    (
        'Test the registration form',
        'Try empty fields and weak passwords.',
        True,
        -6,
    ),
    (
        'Plan sprint retrospective',
        'Prepare the agenda and send the invite.',
        False,
        10,
    ),
    (
        'Clean up old branches',
        'Delete merged branches on GitHub.',
        True,
        -7,
    ),
    (
        'Review pull requests',
        'Check the open requests from the team.',
        True,
        -1,
    ),
]

TAYLOR_TASKS = [
    (
        'Draft the weekly report',
        'Collect numbers from each office.',
        False,
        1,
    ),
    (
        'Order new keyboards',
        'Ask for three quotations.',
        True,
        -3,
    ),
    (
        'Update the user manual',
        'Add screenshots of the new pages.',
        False,
        6,
    ),
]


class Command(BaseCommand):
    help = 'Create demo users and tasks. Safe to run more than once.'

    def handle(self, *args, **options):
        today = timezone.localdate()

        self.seed_user(
            'jordan',
            'Jordan',
            'Lee',
            JORDAN_TASKS,
            today,
        )

        self.seed_user(
            'taylor',
            'Taylor',
            'Reyes',
            TAYLOR_TASKS,
            today,
        )

        self.stdout.write(
            self.style.SUCCESS('Demo data is ready.')
        )

        self.stdout.write(
            f'Log in as jordan or taylor with the password: {DEMO_PASSWORD}'
        )

    def seed_user(self, username, first_name, last_name, task_rows, today):
        user, created = User.objects.get_or_create(
            username=username,
            defaults={
                'email': f'{username}@example.com',
                'first_name': first_name,
                'last_name': last_name,
            },
        )

        if created:
            user.set_password(DEMO_PASSWORD)
            user.save()

        for title, description, completed, offset in task_rows:
            # get_or_create makes the command safe to run twice (no duplicates).
            Task.objects.get_or_create(
                user=user,
                title=title,
                defaults={
                    'description': description,
                    'is_completed': completed,
                    'due_date': today + timedelta(days=offset),
                },
            )
