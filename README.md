# AI Portfolio Website

A Django-powered portfolio showcasing six AI course projects, built with Bootstrap 5 dark theme.

## Pages
- **Home** — Hero section with featured projects
- **About** — Bio, quick facts, and experience timeline
- **Projects** — Filterable grid of all 6 AI projects
- **Project Detail** — Each project with summary, business problem, tools, features, challenges, and lessons learned
- **Skills** — Categorized skill bars (Languages, Frameworks, AI/ML, Tools)
- **Resume** — Professional summary, education, and experience
- **Contact** — Contact form with CSRF protection
- **Auth** — Login / Register / Logout

## Tech Stack
- Django 4.2+
- Bootstrap 5.3 (dark theme)
- SQLite (dev) / PostgreSQL (production)
- WhiteNoise for static files
- Gunicorn for production server

## Local Setup
```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py load_data
python manage.py createsuperuser
python manage.py runserver
```

## Deploy to Render
1. Push to GitHub
2. New Web Service on Render → connect repo
3. Build Command: `./build.sh`
4. Start Command: `gunicorn portfolio_site.wsgi:application`
5. Add env var: `DJANGO_SECRET_KEY` (generate a random string)
6. Add env var: `DJANGO_DEBUG` = `False`

## Admin
Visit `/admin/` to manage projects, skills, and experiences.
- Default dev credentials: `admin` / `admin123`
