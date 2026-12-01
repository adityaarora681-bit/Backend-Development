# Experiment 15: Django To-Do Application (CRUD + Static Files + Modular Templates)

## Features Implemented
1. **CRUD Operations (`todo/views.py`, `todo/models.py`):** Create, list, toggle completion, and delete tasks persisted in SQLite (`db.sqlite3`).
2. **Static Files (`todo/static/todo/style.css`):** Configured and loaded via `{% load static %}` and `{% static 'todo/style.css' %}`.
3. **Template Inheritance & Partials (`todo/templates/todo/`):**
   - `base.html` defines the shared layout and `{% block title %}` / `{% block content %}` placeholders.
   - `task_list.html` and `add_task.html` inherit from `base.html` using `{% extends 'todo/base.html' %}`.
   - Reusable `partials/navbar.html` and `partials/footer.html` components are embedded using `{% include %}`.

## Run Instructions
~~~bash
cd django_todo_app
python manage.py migrate
python manage.py runserver
# Open http://127.0.0.1:8000/
~~~
