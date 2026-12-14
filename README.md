# PallaviLink - URL Shortener

A URL shortener built with Python and Django.

## Features
- Paste a long URL and get a short link
- Short link redirects to the original URL
- Click counter for every link
- Dashboard listing all links
- Copy-to-clipboard button (JavaScript)

## Tech Stack
Python, Django, SQLite, HTML, CSS, JavaScript

## How to Run
    python -m venv venv
    venv\Scripts\activate
    pip install -r requirements.txt
    python manage.py migrate
    python manage.py runserver