# HobbyHub

## About the Project

HobbyHub is a web application that connects people with similar hobbies and interests. Users can create communities, join existing communities, organize events, share comments, and receive notifications.

The application provides public and private communities and allows users to manage their profiles.

## Features

- User registration, login, and logout
- User profiles
- Public and private communities
- Community creation and membership
- Event creation and management
- Comments on events
- User notifications
- Role-based permissions
- REST API for events
- Asynchronous notification processing

## Technologies Used

- Python
- Django
- Django REST Framework
- PostgreSQL
- Celery
- Redis
- HTML and CSS

## Installation

1. Clone the repository.
2. Create and activate a virtual environment.
3. Install the required packages:

   `pip install -r requirements.txt`

4. Create a `.env` file and configure the database password.
5. Apply database migrations:

   `python manage.py migrate`

6. Start the development server:

   `python manage.py runserver`

## Running Celery

Start the Redis server, then run the Celery worker:

`celery -A hobbyhub worker -l info`

## Project Status

HobbyHub is a learning project developed as part of the SoftUni Django Advanced course.