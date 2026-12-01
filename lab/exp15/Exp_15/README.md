# Experiment 15: Django To-Do Application (CRUD + Static Files + Modular Templates)

## Features Implemented
1. **CRUD Operations (`todo/views.py`, `todo/models.py`):** Create, list, toggle completion, and delete tasks persisted in SQLite (`db.sqlite3`).
2. **Static Files (`todo/static/todo/style.css`):** Configured and loaded in `base.html` using Django's `static` template tag.
3. **Template Inheritance & Partials (`todo/templates/todo/`):**
   - `base.html` defines the shared layout along with `title` and `content` template blocks.
   - `task_list.html` and `add_task.html` inherit from `base.html` using Django template extension.
   - Reusable `partials/navbar.html` and `partials/footer.html` components are embedded using template inclusion.

## Run Instructions
~~~bash
cd django_todo_app
python manage.py migrate
python manage.py runserver
# Open http://127.0.0.1:8000/
~~~
