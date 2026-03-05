# Flask and Django Web Application Lab

## Flask Application

Features:
- Home route displaying "Welcome to Flask!"
- Dynamic route /hello/<name>
- Jinja2 template rendering
- Form to enter name and display personalized greeting

How to Run:
1. Create virtual environment
2. Install Flask: pip install flask
3. Run: python app.py
4. Open http://127.0.0.1:5000/

---

## Django Application

Features:
- Homepage displaying "Hello from Django!"
- Dynamic route /greet/<name>/
- Message model stored in database
- Admin panel integration
- View listing all messages

How to Run:
1. Create virtual environment
2. Install Django: pip install django
3. Run migrations: python manage.py migrate
4. Create superuser: python manage.py createsuperuser
5. Run server: python manage.py runserver
6. Open http://127.0.0.1:8000/

---

## Summary

This lab demonstrates the difference between:
- Flask (lightweight, flexible framework)
- Django (full-featured framework with built-in admin and ORM)

Flask requires manual setup of structure and features.
Django provides built-in tools for models, admin, and routing.