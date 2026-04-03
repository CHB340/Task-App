from django.contrib import admin
from .models import Organization, Project, TaskStatus, Task


@admin.register(Organization)
class OrganizationAdmin(admin.ModelAdmin):
    list_display = ('name', 'project_count', 'created_at')
    search_fields = ('name', 'description')
    readonly_fields = ('created_at', 'updated_at')

    def project_count(self, obj):
        return obj.projects.count()
    project_count.short_description = 'Projects'


class TaskInline(admin.TabularInline):
    """Show tasks inline inside the Project detail view."""
    model = Task
    extra = 1
    fields = ('title', 'status', 'priority', 'assigned_to', 'due_date')
    show_change_link = True


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('name', 'organization', 'task_count', 'deadline', 'is_active', 'created_at')
    list_filter = ('is_active', 'organization')
    search_fields = ('name', 'description', 'organization__name')
    readonly_fields = ('created_at', 'updated_at')
    inlines = [TaskInline]

    def task_count(self, obj):
        return obj.tasks.count()
    task_count.short_description = 'Tasks'


@admin.register(TaskStatus)
class TaskStatusAdmin(admin.ModelAdmin):
    list_display = ('name', 'order', 'is_closed_state', 'task_count')
    list_editable = ('order', 'is_closed_state')
    search_fields = ('name',)

    def task_count(self, obj):
        return obj.tasks.count()
    task_count.short_description = 'Tasks Using This Status'


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = (
        'title', 'project', 'status', 'priority',
        'assigned_to', 'due_date', 'created_at'
    )
    list_filter = ('status', 'priority', 'project__organization', 'project')
    search_fields = ('title', 'description', 'project__name', 'assigned_to__username')
    readonly_fields = ('created_at', 'updated_at')
    autocomplete_fields = ['project', 'status']

    fieldsets = (
        ('Task Info', {
            'fields': ('title', 'description', 'project')
        }),
        ('Status & Priority', {
            'fields': ('status', 'priority', 'assigned_to', 'due_date')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
