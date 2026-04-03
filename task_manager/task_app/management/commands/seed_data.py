"""
Management command to populate the database with sample data.
Run with: python manage.py seed_data
"""
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from task_app.models import Organization, Project, TaskStatus, Task


class Command(BaseCommand):
    help = 'Seeds the database with sample organizations, projects, statuses, and tasks'

    def handle(self, *args, **options):
        self.stdout.write('Seeding database...')

        # Create superuser if none exists
        if not User.objects.filter(username='admin').exists():
            User.objects.create_superuser('admin', 'admin@example.com', 'admin123')
            self.stdout.write(self.style.SUCCESS('Created superuser: admin / admin123'))

        # Create Task Statuses
        statuses_data = [
            ('To Do', 0, False),
            ('In Progress', 1, False),
            ('In Review', 2, False),
            ('Done', 3, True),
            ('Blocked', 4, False),
            ('Cancelled', 5, True),
        ]
        statuses = {}
        for name, order, is_closed in statuses_data:
            status, _ = TaskStatus.objects.get_or_create(
                name=name,
                defaults={'order': order, 'is_closed_state': is_closed}
            )
            statuses[name] = status

        # Create Organizations
        org1, _ = Organization.objects.get_or_create(
            name='Acme Corp',
            defaults={'description': 'A large multinational company'}
        )
        org2, _ = Organization.objects.get_or_create(
            name='Startup Inc',
            defaults={'description': 'A fast-moving tech startup'}
        )

        # Create Projects
        proj1, _ = Project.objects.get_or_create(
            organization=org1,
            name='Website Redesign',
            defaults={'description': 'Redesign the company website', 'deadline': '2026-06-01'}
        )
        proj2, _ = Project.objects.get_or_create(
            organization=org1,
            name='Mobile App',
            defaults={'description': 'Build the iOS and Android app', 'deadline': '2026-09-01'}
        )
        proj3, _ = Project.objects.get_or_create(
            organization=org2,
            name='MVP Launch',
            defaults={'description': 'Ship the first product version', 'deadline': '2026-04-15'}
        )

        # Create Tasks
        admin_user = User.objects.get(username='admin')
        tasks_data = [
            ('Design new homepage mockups', proj1, statuses['In Progress'], 'high', admin_user),
            ('Write copy for About page', proj1, statuses['To Do'], 'medium', None),
            ('Set up CI/CD pipeline', proj1, statuses['Done'], 'high', admin_user),
            ('Implement login screen', proj2, statuses['In Progress'], 'critical', admin_user),
            ('Push notification integration', proj2, statuses['To Do'], 'medium', None),
            ('App store screenshots', proj2, statuses['To Do'], 'low', None),
            ('Define MVP feature set', proj3, statuses['Done'], 'critical', admin_user),
            ('Build user onboarding flow', proj3, statuses['In Review'], 'high', admin_user),
            ('Set up Stripe payments', proj3, statuses['In Progress'], 'critical', admin_user),
            ('Write API documentation', proj3, statuses['To Do'], 'medium', None),
        ]

        for title, project, status, priority, user in tasks_data:
            Task.objects.get_or_create(
                title=title,
                project=project,
                defaults={'status': status, 'priority': priority, 'assigned_to': user}
            )

        self.stdout.write(self.style.SUCCESS('Database seeded successfully!'))
        self.stdout.write('Login at http://127.0.0.1:8000/admin/ with admin / admin123')
