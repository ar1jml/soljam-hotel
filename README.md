Soljam Hotel

A complete hotel management and online booking platform

Soljam Hotel is a modern hotel management platform designed to simplify online reservations, streamline hotel operations, manage room availability, process international card payments, and improve guest experiences.

Built around a single-hotel business model, the platform combines a customer-facing booking website with a centralized hotel administration system.

![Python](https://img.shields.io/badge/Python-3.12%2B-3776AB?logo=python&logoColor=white) ![FastAPI](https://img.shields.io/badge/API-FastAPI-009688?logo=fastapi&logoColor=white) ![Vue](https://img.shields.io/badge/Frontend-Vue%203-4FC08D?logo=vuedotjs&logoColor=white) ![JavaScript](https://img.shields.io/badge/Language-JavaScript-F7DF1E?logo=javascript&logoColor=black) ![PostgreSQL](https://img.shields.io/badge/Database-PostgreSQL-4169E1?logo=postgresql&logoColor=white) ![Vite](https://img.shields.io/badge/Build-Vite-646CFF?logo=vite&logoColor=white) ![License](https://img.shields.io/badge/License-MIT-yellow.svg)

Overview

Soljam Hotel is designed as a full-stack hotel management and online booking application with a Vue 3 frontend, FastAPI backend, and PostgreSQL database.

The platform connects guest reservations with internal hotel operations, providing a centralized system for managing rooms, bookings, payments, guests, reception, housekeeping, and financial reporting.

Business model
Attribute	Description
Business type	Single Hotel
Platform	Hotel Management & Online Booking
Primary currency	USD ($)
Payment methods	International debit and credit cards
Customer interface	Public hotel booking website
Administration	Hotel management dashboard
Planned platform capabilities

Guest booking

Hotel information, facilities, and image galleries
Room categories, photographs, and amenities
Room availability and pricing search
Online reservation creation and management
Secure international card payments
Booking confirmations and payment receipts
Guest accounts and reservation history

Hotel management

Centralized administration dashboard
Room and room-category management
Room inventory, availability, and pricing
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
Booking confirmation notifications
Automated email and SMS notifications
Background task processing
Development status

The project is being developed toward a complete hotel management and online booking platform.

The existing Vue frontend is the starting point for the customer-facing and administrative interfaces. Backend services, database integration, and end-to-end workflows will be implemented progressively.

Remaining implementation milestones
Establish the FastAPI backend structure.
Configure PostgreSQL and SQLAlchemy.
Implement authentication and role-based authorization.
Build room categories, rooms, and inventory management.
Implement room availability and pricing.
Develop complete reservation workflows.
Integrate international card payments.
Implement payment webhooks and transaction records.
Build guest accounts and reservation history.
Implement reception, check-in, and check-out.
Implement housekeeping and maintenance management.
Develop staff management and permissions.
Add automated email and SMS notifications.
Implement financial reports and hotel analytics.
Complete production deployment and security verification.

These are development targets, not claims that the features are already implemented.

Product flow

The intended guest booking journey is:

Visit the Soljam Hotel website.
Explore available room categories and facilities.
Select check-in and check-out dates.
Search available rooms.
Select a room and provide guest information.
Complete payment using an international debit or credit card.
Receive booking confirmation and payment details.
Manage reservations through a guest account.

The hotel administration workflow covers:

Staff authentication.
Reviewing reservations and hotel activity.
Managing rooms and room availability.
Managing guest information.
Processing arrivals and departures.
Updating housekeeping status.
Monitoring payments and financial reports.
Technology
Area	Technology
Frontend	Vue 3, JavaScript
Build tool	Vite
Frontend routing	Vue Router
Frontend state management	Pinia (planned)
Backend API	Python, FastAPI
Data access	SQLAlchemy
Database	PostgreSQL
Database migrations	Alembic
Data validation	Pydantic
Authentication	JWT, secure password hashing
Payment processing	Stripe
Background jobs	RabbitMQ, Celery
Notifications	Twilio, Email
Frontend deployment	Vercel
Version control	Git, GitHub
Architecture

The intended application architecture separates the frontend, backend, database, and external services.

text
                   GUESTS / STAFF
                         |
                         v
                  VUE 3 FRONTEND
                    JAVASCRIPT
                         |
              +----------+----------+
              |                     |
              v                     v
       BOOKING WEBSITE       ADMIN DASHBOARD
              |                     |
              +----------+----------+
                         |
                         v
                  FASTAPI BACKEND
                         |
           +-------------+-------------+
           |             |             |
           v             v             v
       POSTGRESQL      STRIPE       HOTEL
        DATABASE      PAYMENTS     SERVICES
           |             |
           |             v
           |          WEBHOOKS
           |             |
           +-------------+
                         |
                         v
                 BACKGROUND JOBS
                  RABBITMQ/CELERY
                         |
                   +-----+-----+
                   |           |
                   v           v
                 EMAIL       TWILIO
             NOTIFICATIONS    SMS

Project structure
Current frontend structure
text
soljam-hotel/
│
├── public/
├── src/
│   ├── assets/
│   ├── components/
│   ├── views/
│   ├── router/
│   └── App.vue
│
├── .vscode/
├── index.html
├── package.json
├── package-lock.json
├── vite.config.js
└── README.md

Intended full-stack structure
text
soljam-hotel/
│
├── backend/
│   ├── app/
│   │   ├── api/
│   │   ├── core/
│   │   ├── models/
│   │   ├── schemas/
│   │   ├── services/
│   │   ├── repositories/
│   │   ├── middleware/
│   │   └── main.py
│   │
│   ├── alembic/
│   ├── tests/
│   └── requirements.txt
│
├── src/
│   ├── assets/
│   ├── components/
│   ├── views/
│   ├── router/
│   ├── stores/
│   ├── services/
│   └── App.vue
│
├── public/
├── package.json
├── package-lock.json
├── vite.config.js
│
├── README.md
├── PRD.md
├── Technical_Architecture.md
├── Implementation_Guide.md
└── LICENSE


The intended structure is a development target and will evolve as backend modules are introduced.

Quick start
Prerequisites
Node.js (LTS)
npm
Python 3.12+
PostgreSQL
Git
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

Once the backend structure and requirements are available:

bash
cd backend
python -m venv venv


Activate the virtual environment:

bash
source venv/bin/activate


Install dependencies:

bash
pip install -r requirements.txt


Start the FastAPI server:

bash
uvicorn app.main:app --reload

API documentation

When the FastAPI backend is running:

Swagger UI: http://localhost:8000/docs
ReDoc: http://localhost:8000/redoc
Configuration

The backend will use environment variables for database access, authentication, and payment integration.

Example backend .env:

env
APP_NAME=Soljam Hotel
APP_ENV=development
DEBUG=True

DATABASE_URL=postgresql+psycopg://postgres:password@localhost:5432/soljam_hotel

JWT_SECRET_KEY=your_secure_secret
JWT_ALGORITHM=HS256

FRONTEND_URL=http://localhost:5173

STRIPE_SECRET_KEY=your_stripe_secret
STRIPE_WEBHOOK_SECRET=your_webhook_secret


Example frontend .env:

env
VITE_API_URL=http://localhost:8000/api/v1


Never commit production credentials, API secrets, or environment-specific configuration.

Security

Security requirements include:

Secure password hashing.
JWT authentication and role-based authorization.
Protected administrative endpoints.
HTTPS communication.
Request validation.
Secure payment processing.
Payment webhook signature verification.
Database access controls.
Environment-based secret management.
Audit logging.
Automated database backups.

Card details should be handled by the payment provider rather than stored directly in the application database.

Deployment

Live application: https://soljam-hotel-psi.vercel.app/

The frontend is deployed through Vercel. Backend and database production deployment will be configured as full-stack development progresses.

Documentation
Product Requirements Document - Business model, product scope, requirements, and acceptance criteria.
Implementation Guide - Development setup, implementation phases, commands, and testing.
Technical Architecture - Application architecture, database design, API structure, and integrations.
License

MIT License. See LICENSE for details.

Built by Arafat J. | Python Backend Developer

Soljam Hotel — Modern Hospitality, Simplified.
