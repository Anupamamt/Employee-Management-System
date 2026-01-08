Dynamic Form Builder & Employee Management System

A full-stack web application that allows admins to create dynamic forms, manage employees based on those forms, and perform CRUD operations — built with Django REST Framework and React (MUI).

Features

Authentication and Authorization

-Login & Signup using JWT

-Protected routes

-Profile page with change password option

Form Builder

-Create forms with dynamic fields

-Reorder fields using drag & drop

-View & edit existing forms

Employee Management

-Employees are created using dynamic forms (Form with id = 1)

-Add, view, edit, and delete employees

Tech Stack

    Backend

        -Python

        -Django

        -Django REST Framework

        -JWT Authentication

        -SQLite 

    Frontend

        -React

        -Axios

        -Material UI (MUI)

Backend Setup (Django)

    cd backend
    python -m venv venv
    source venv/bin/activate
    pip install -r requirements.txt
    python manage.py migrate
    python manage.py createsuperuser
    python manage.py runserver

    Backend runs on:
    http://localhost:8000

Frontend Setup (React)
    cd frontend
    npm install
    npm start

    Frontend runs on:
    http://localhost:3000
