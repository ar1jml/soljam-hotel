Soljam Hotel
A Complete Hotel Management & Online Booking Platform

![Vue.js](https://img.shields.io/badge/Vue.js-3-4FC08D?logo=vuedotjs&logoColor=white) ![Vite](https://img.shields.io/badge/Vite-Build_Tool-646CFF?logo=vite&logoColor=white) ![JavaScript](https://img.shields.io/badge/JavaScript-ES6%2B-F7DF1E?logo=javascript&logoColor=black) ![Python](https://img.shields.io/badge/Python-3.12%2B-3776AB?logo=python&logoColor=white) ![FastAPI](https://img.shields.io/badge/FastAPI-Backend-009688?logo=fastapi&logoColor=white) ![PostgreSQL](https://img.shields.io/badge/PostgreSQL-Database-4169E1?logo=postgresql&logoColor=white) ![License](https://img.shields.io/badge/License-MIT-green.svg)

Soljam Hotel is a modern, full-stack hotel management and online booking platform designed to simplify hotel reservations, streamline hotel operations, automate payment processing, and deliver exceptional guest experiences.

Built around a single-hotel business model, the platform combines a customer-facing booking experience with a comprehensive hotel administration system.

Guests can explore rooms, check availability, make reservations, and pay securely using international debit and credit cards. Hotel staff can manage room inventory, reservations, guest information, payments, check-ins, check-outs, housekeeping, and operational reports through a centralized dashboard.

The platform uses Vue 3 and JavaScript for the frontend, Python and FastAPI for the backend, and PostgreSQL for database management.

Overview

Soljam Hotel aims to digitize the complete hotel management lifecycle through a unified digital platform.

The system connects customer reservations with internal hotel operations, providing a centralized solution for managing room availability, booking workflows, guest services, and financial transactions.

Business Model
Attribute	Description
Business Type	Single Hotel
Platform Type	Hotel Management & Online Booking
Primary Currency	USD ($)
Payment Methods	International Debit & Credit Cards
Customer Interface	Public Booking Website
Administration	Hotel Management Dashboard
Platform Capabilities
Guest Booking Platform
Modern hotel homepage and property information.
Room categories, photographs, and amenities.
Room availability search.
Online reservation management.
Secure international card payments.
Booking confirmations and payment receipts.
Guest accounts and reservation history.
Hotel Management System
Centralized administration dashboard.
Room and room-category management.
Room pricing and availability management.
Reservation management.
Guest profile management.
Reception and front-desk operations.
Guest check-in and check-out.
Housekeeping and room readiness management.
Staff accounts and role-based permissions.
Financial tracking and reporting.
Payment and Automation
International card payment integration.
Stripe payment gateway integration.
Payment status verification.
Payment webhook handling.
Automated booking notifications.
Background task processing.
Guest email and SMS notifications.
Technology Stack
Layer	Technology
Frontend Framework	Vue.js 3
Frontend Language	JavaScript (ES6+)
Build Tool	Vite
Backend Language	Python
Backend Framework	FastAPI
API Architecture	RESTful API
Database	PostgreSQL
ORM	SQLAlchemy
Database Migrations	Alembic
Data Validation	Pydantic
Authentication	JWT / Secure Sessions
Payment Processing	Stripe
Background Jobs	RabbitMQ / Celery
Notifications	Twilio / Email Service
Frontend Hosting	Vercel
Version Control	Git / GitHub
Containerization	Docker

Note: The technology stack describes the intended platform architecture. Integrations will be introduced and verified during development.

Architecture Overview

The platform follows a modular client-server architecture that separates the frontend, backend business logic, database, and external integrations.

text
                       CUSTOMERS
                           |
                           v
                    VUE 3 FRONTEND
                      JAVASCRIPT
                           |
               +-----------+-----------+
               |                       |
               v                       v
        BOOKING WEBSITE         ADMIN DASHBOARD
               |                       |
               +-----------+-----------+
                           |
                           v
                    FASTAPI BACKEND
                           |
           +---------------+---------------+
           |               |               |
           v               v               v
       POSTGRESQL       STRIPE           HOTEL
        DATABASE       PAYMENTS         SERVICES
           |               |
           |               v
           |            WEBHOOKS
           |               |
           +---------------+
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

Core Platform Modules
Module	Responsibilities
Authentication	Registration, login, roles, permissions
Hotel Website	Homepage, facilities, gallery, contact
Room Management	Categories, rooms, amenities, pricing
Availability	Room inventory and availability search
Reservations	Booking creation, confirmation, cancellation
Payments	Card transactions, refunds, payment tracking
Guest Management	Guest profiles and reservation history
Reception	Check-in, check-out, room assignment
Housekeeping	Cleaning tasks and room readiness
Staff Management	Accounts, roles, permissions
Dashboard	Operational statistics and analytics
Reports	Occupancy, revenue, payments, reservations
Project Structure
Current Frontend Structure
text
soljam-hotel/
│
├── public/
│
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

Intended Full-Stack Structure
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
├── .vscode/
├── index.html
├── package.json
├── package-lock.json
├── vite.config.js
│
├── README.md
├── PRD.md
├── Technical_Architecture.md
├── Implementation_Guide.md
└── LICENSE


The full-stack structure is a target architecture. The backend directories and modules will be created as implementation progresses.

Getting Started
Prerequisites
Node.js (LTS)
npm
Git
Python 3.12+
PostgreSQL
Frontend Installation

1. Clone the repository

bash
git clone https://github.com/ar1jml/soljam-hotel.git


2. Navigate to the project

bash
cd soljam-hotel


3. Install dependencies

bash
npm install


4. Start the development server

bash
npm run dev


5. Build for production

bash
npm run build


6. Preview the production build

bash
npm run preview

Backend Setup

Once the backend application is available:

1. Navigate to the backend directory

bash
cd backend


2. Create a Python virtual environment

bash
python -m venv venv


3. Activate the environment

Linux / macOS:

bash
source venv/bin/activate


Windows:

bash
venv\Scripts\activate


4. Install backend dependencies

bash
pip install -r requirements.txt


5. Start the FastAPI development server

bash
uvicorn app.main:app --reload

API Documentation

FastAPI provides interactive API documentation.

Documentation	URL
Swagger UI	http://localhost:8000/docs
ReDoc	http://localhost:8000/redoc
Environment Configuration
Backend Environment Variables

Create a .env file inside the backend directory:

env
APP_NAME=Soljam Hotel
APP_ENV=development
DEBUG=True

DATABASE_URL=postgresql+psycopg://postgres:password@localhost:5432/soljam_hotel

JWT_SECRET_KEY=your_secure_secret
JWT_ALGORITHM=HS256

FRONTEND_URL=http://localhost:5173

PAYMENT_PROVIDER=stripe
STRIPE_SECRET_KEY=your_stripe_secret
STRIPE_WEBHOOK_SECRET=your_webhook_secret

Frontend Environment Variables

Create a .env file in the frontend project root (the current repository root):

env
VITE_API_URL=http://localhost:8000/api/v1


Important: Never commit production credentials, API secrets, or sensitive environment variables.

Security

Security is a core requirement of Soljam Hotel.

The platform will implement:

Secure password hashing.
Authentication and role-based authorization.
Protected administrative APIs.
HTTPS communication.
Input validation.
Secure payment processing.
Payment webhook verification.
Database access controls.
Environment-based secret management.
Audit logging.
Automated database backups.

Sensitive card information will be handled by the payment provider rather than stored directly in the application database.

Deployment

Live Application: Soljam Hotel

The frontend is deployed through Vercel.

The backend and database deployment will be configured as the full-stack application is implemented.

Future Development

The development roadmap includes:

Complete FastAPI backend implementation.
PostgreSQL database integration.
Authentication and role-based access control.
Complete room and inventory management.
End-to-end reservation workflows.
Secure international card payment integration.
Guest account and reservation management.
Reception and front-desk operations.
Housekeeping and maintenance management.
Automated email and SMS notifications.
Hotel analytics and financial reporting.
Production deployment and monitoring.
Project Documentation
Document	Description
README.md	Project overview and setup
PRD.md	Product requirements and business rules
Technical_Architecture.md	System architecture and technical design
Implementation_Guide.md	Development and implementation instructions
License

This project is intended to use the MIT License. See the LICENSE file for details.

Soljam Hotel — Modern Hospitality, Simplified.
