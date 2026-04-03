from django.db import models


class Organization(models.Model):
    """
    Represents a company or group that owns projects and tasks.
    Top-level entity in the hierarchy: Organization > Project > Task.
    """
    name = models.CharField(max_length=200, unique=True)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

    class Meta:
        ordering = ['name']


class Project(models.Model):
    """
    A collection of related tasks belonging to an Organization.
    Each project has a name, optional description, deadline, and active status.
    """
    organization = models.ForeignKey(
        Organization,
        on_delete=models.CASCADE,
        related_name='projects'
    )
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    deadline = models.DateField(null=True, blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.organization.name} — {self.name}"

    class Meta:
        ordering = ['organization', 'name']
        unique_together = ('organization', 'name')


class TaskStatus(models.Model):
    """
    Defines the possible statuses a Task can be in.
    Examples: To Do, In Progress, In Review, Done, Blocked.
    Kept as a model (not just choices) so statuses can be added/modified
    without code changes.
    """
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)
    order = models.PositiveIntegerField(
        default=0,
        help_text="Controls display order in the admin (0 = first)"
    )
    is_closed_state = models.BooleanField(
        default=False,
        help_text="Mark True for terminal states like 'Done' or 'Cancelled'"
    )

    def __str__(self):
        return self.name

    class Meta:
        ordering = ['order', 'name']
        verbose_name = 'Task Status'
        verbose_name_plural = 'Task Statuses'


class Task(models.Model):
    """
    The core unit of work. A Task belongs to a Project and has a Status.
    Tasks can optionally be assigned to a User and have a due date.
    """
    PRIORITY_LOW = 'low'
    PRIORITY_MEDIUM = 'medium'
    PRIORITY_HIGH = 'high'
    PRIORITY_CRITICAL = 'critical'

    PRIORITY_CHOICES = [
        (PRIORITY_LOW, 'Low'),
        (PRIORITY_MEDIUM, 'Medium'),
        (PRIORITY_HIGH, 'High'),
        (PRIORITY_CRITICAL, 'Critical'),
    ]

    project = models.ForeignKey(
        Project,
        on_delete=models.CASCADE,
        related_name='tasks'
    )
    status = models.ForeignKey(
        TaskStatus,
        on_delete=models.PROTECT,
        related_name='tasks'
    )
    title = models.CharField(max_length=300)
    description = models.TextField(blank=True)
    priority = models.CharField(
        max_length=20,
        choices=PRIORITY_CHOICES,
        default=PRIORITY_MEDIUM
    )
    assigned_to = models.ForeignKey(
        'auth.User',
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name='assigned_tasks'
    )
    due_date = models.DateField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"[{self.project.name}] {self.title}"

    class Meta:
        ordering = ['-created_at']
