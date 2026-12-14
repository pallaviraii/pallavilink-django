@echo off
cd /d D:\Project\url_shortener
call venv\Scripts\activate
start http://127.0.0.1:8000/
python manage.py runserver