Soljam Hotel

Complete hotel management and online booking platform

Soljam Hotel is a single-hotel management and online booking platform designed to simplify reservations, manage hotel operations, process international card payments, and improve guest experiences.

The platform combines a public booking website with an administrative dashboard for managing rooms, availability, reservations, guests, payments, reception, and housekeeping.

![Python](https://img.shields.io/badge/Python-3.12%2B-3776AB?logo=python&logoColor=white) ![FastAPI](https://img.shields.io/badge/API-FastAPI-009688?logo=fastapi&logoColor=white) ![Vue](https://img.shields.io/badge/Frontend-Vue%203-4FC08D?logo=vuedotjs&logoColor=white) ![JavaScript](https://img.shields.io/badge/Language-JavaScript-F7DF1E?logo=javascript&logoColor=black) ![PostgreSQL](https://img.shields.io/badge/Database-PostgreSQL-4169E1?logo=postgresql&logoColor=white) ![Vite](https://img.shields.io/badge/Build-Vite-646CFF?logo=vite&logoColor=white) !License

Overview

Soljam Hotel is being developed as a full-stack hotel management application with a Vue 3 frontend, FastAPI backend, and PostgreSQL database.

The platform follows a single-hotel business model and uses USD as its primary currency. International debit and credit card payments are the intended payment methods.

Planned capabilities

Guest booking

Public hotel website and property information
Room categories, photographs, and amenities
Room availability and pricing search
Online reservation creation and management
International card payment processing
Booking confirmations and payment receipts
Guest accounts and reservation history

Hotel administration

Centralized hotel management dashboard
Room and room-category management
Room inventory and availability management
Reservation management
Guest profile management
Reception and front-desk operations
Guest check-in and check-out
Housekeeping and room readiness management
Staff accounts and role-based permissions
Financial reports and operational analytics

Payments and notifications

International card payment integration
Stripe payment processing
Payment status tracking
Payment webhook verification
Automated booking notifications
Email and SMS notifications
Background task processing
Current boundaries
The platform is designed for a single hotel, not a multi-hotel marketplace.
USD is the primary business currency.
International card payments are planned through a compatible payment provider.
The Vue 3 frontend is the starting point of the application.
FastAPI and PostgreSQL integration will be implemented as backend development progresses.
Payment processing, notifications, and background workers require configuration and end-to-end verification before production use.
Planned capabilities are not considered implemented until their workflows are completed and tested.
Remaining before production launch
Complete the FastAPI backend and REST API.
Configure PostgreSQL, SQLAlchemy, and Alembic migrations.
Implement authentication and role-based access control.
Complete room categories, room inventory, and pricing management.
Implement availability checking and reservation workflows.
Integrate and verify international card payments.
Implement payment webhooks and transaction tracking.
Complete guest accounts and reservation history.
Implement reception, check-in, and check-out operations.
Implement housekeeping and maintenance workflows.
Complete staff management and permissions.
Configure email and SMS notifications.
Implement financial reporting and hotel analytics.
Configure production deployment, monitoring, and database backups.
Complete security testing and end-to-end acceptance testing.
Product flow

The intended guest journey is:

Visit the Soljam Hotel website.
Explore hotel facilities and available rooms.
Select check-in and check-out dates.
Search available rooms.
Select a room and enter guest information.
Complete payment using an international debit or credit card.
Receive booking confirmation and payment details.
Manage reservations through a guest account.

The hotel administration workflow covers room management, reservations, guest records, payments, check-in, check-out, housekeeping, and operational reporting.

Technology
Area	Technology
Frontend	Vue 3, JavaScript
Build tool	Vite
Routing	Vue Router
State management	Pinia (planned)
Backend API	Python, FastAPI
Data access	SQLAlchemy
Database	PostgreSQL
Database migrations	Alembic
Validation	Pydantic
Authentication	JWT, secure password hashing
Payments	Stripe
Background jobs	RabbitMQ, Celery
Notifications	Twilio, Email
Frontend hosting	Vercel
Version control	Git, GitHub
Quick start

See the Implementation Guide for prerequisites, environment configuration, development commands, backend setup, and testing instructions.

Frontend setup

Clone the repository:

bash
git clone https://github.com/ar1jml/soljam-hotel.git


Navigate to the project:

bash
cd soljam-hotel


Install dependencies:

bash
npm install


Start the development server:

bash
npm run dev


Build for production:

bash
npm run build


Preview the production build:

bash
npm run preview

Backend setup

The backend setup applies once the backend application and its requirements file have been created.

Create and activate a virtual environment:

bash
cd backend
python -m venv venv
source venv/bin/activate


Install dependencies:

bash
pip install -r requirements.txt


Start the development server:

bash
uvicorn app.main:app --reload


When the backend is running, API documentation will be available at:

Swagger UI: http://localhost:8000/docs
ReDoc: http://localhost:8000/redoc

Never commit production credentials, API secrets, or environment-specific configuration.

Documentation
Product Requirements Document - Business model, product scope, requirements, and acceptance criteria
Implementation Guide - Development setup, implementation steps, and testing
Technical Architecture - Application architecture, database design, API structure, and integrations
License

MIT License

Copyright (c) 2026 Arafat J.

Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the "Software"), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT.

Built by Arafat J. | Python Backend Developer
