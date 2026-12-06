# Smart Resource Management System

A Django-based web application designed to monitor and manage resource consumption, track wastage, and encourage sustainable resource usage.

## Features

- Student registration and login
- Resource consumption monitoring
- Dashboard with analytics and summary cards
- Daily resource usage trends
- Location-wise resource usage visualization
- Student innovation idea submission
- Wastage reporting and status tracking
- Django Admin integration
- Responsive dashboard design

## Technologies Used

- Python
- Django
- SQLite
- HTML
- CSS
- JavaScript
- Chart.js

## Installation and Setup

1. Clone the repository:

   `git clone YOUR_GITHUB_REPOSITORY_URL`

2. Navigate into the project folder:

   `cd SmartResourceManagement`

3. Create a virtual environment:

   `python -m venv venv`

4. Activate the environment:

   `venv\Scripts\activate`

5. Install dependencies:

   `pip install -r requirements.txt`

6. Create a `.env` file in the project root and add:

   `DJANGO_SECRET_KEY=your_private_secret_key`

7. Apply migrations:

   `python manage.py migrate`

8. Start the development server:

   `python manage.py runserver`

9. Open `http://127.0.0.1:8000/` in your browser.

## Security

- Secret keys are stored in environment variables.
- The `.env` file and local database are excluded from Git.

## Project Purpose

This project demonstrates the use of Django, database management, data visualization, and web development to support efficient resource monitoring and sustainability.