# Student Portfolio Website

This repository contains a Django student portfolio project and a GitHub Pages-ready static landing page.

## Django Requirements Covered

- Django project with `base` app
- Home page with student name, course name, skills, and profile image
- Data passed using context from `views.py`
- DTL tags used: `{{ }}`, `{% for %}`, `{% if %}`
- Conditional placement message
- CSS styling and one static image
- `/about/` page with college name, branch, and semester
- Navigation between Home and About

## Run Django Locally

```powershell
.\.venv\bin\python.exe manage.py runserver 127.0.0.1:8002 --noreload
```

Then open:

```text
http://127.0.0.1:8002/
```

## GitHub Pages

The root `index.html` is ready for GitHub Pages hosting.
