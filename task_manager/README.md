# Task Manager — Django Project

A simple task management web app built with Django, featuring full CRUD
through the Django Admin interface.

## Models

### Organization
Top-level entity. Represents a company or team that owns projects.
- `name` (unique)
- `description`
- Timestamps

### Project
Belongs to an Organization. Groups related tasks together.
- `organization` (FK → Organization)
- `name`, `description`
- `deadline` (optional date)
- `is_active` (boolean)

### TaskStatus
Defines the workflow states a task can be in (e.g. To Do, In Progress, Done).
Stored as a model so statuses can be managed without code changes.
- `name` (unique)
- `order` (controls display ordering)
- `is_closed_state` (marks terminal states like Done/Cancelled)

### Task
Core unit of work. Belongs to a Project and has a Status.
- `project` (FK → Project)
- `status` (FK → TaskStatus)
- `title`, `description`
- `priority` (Low / Medium / High / Critical)
- `assigned_to` (FK → User, optional)
- `due_date` (optional)

## Relationships

```
Organization (1) ──< Project (1) ──< Task >── TaskStatus
                                    Task >── User (assigned_to)
```

## Setup & Run

```bash
# 1. Create a virtual environment
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# 2. Install Django
pip install django

# 3. Apply migrations
python manage.py migrate

# 4. Seed sample data (creates admin user + sample records)
python manage.py seed_data

# 5. Start the development server
python manage.py runserver
```

Then visit: http://127.0.0.1:8000/admin/
Login: **admin** / **admin123**

## Admin Features
- Organizations list with project count
- Projects list with task count, inline task editing
- Tasks list with filters by status, priority, organization
- TaskStatuses with inline order editing
