Soljam Hotel

![Vue 3](https://img.shields.io/badge/Vue.js-3-4FC08D?logo=vuedotjs&logoColor=white) ![Vite](https://img.shields.io/badge/Vite-Build_Tool-646CFF?logo=vite&logoColor=white) ![TypeScript](https://img.shields.io/badge/TypeScript-3178C6?logo=typescript&logoColor=white) ![Python](https://img.shields.io/badge/Python-3.12+-3776AB?logo=python&logoColor=white) ![FastAPI](https://img.shields.io/badge/FastAPI-Backend-009688?logo=fastapi&logoColor=white) ![PostgreSQL](https://img.shields.io/badge/PostgreSQL-Database-4169E1?logo=postgresql&logoColor=white) ![Stripe](https://img.shields.io/badge/Stripe-Payments-635BFF?logo=stripe&logoColor=white) ![License](https://img.shields.io/badge/License-MIT-green.svg)

Soljam Hotel is a single-hotel management and online booking platform designed to simplify reservations, manage hotel operations, process international card payments, and improve guest experiences.

The platform combines a public booking website with an administrative dashboard for managing rooms, availability, reservations, guests, payments, reception, and housekeeping.

Guests can explore rooms, check availability, make reservations, and pay securely using international debit and credit cards. Hotel staff can manage room inventory, reservations, guest information, payments, check-ins, check-outs, housekeeping, and operational reports through a centralized dashboard.

The platform is designed with a modern Vue 3 frontend, a Python FastAPI backend, and PostgreSQL database infrastructure.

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
Real-time room availability search.
Reservation and booking management.
Secure online card payments.
Booking confirmation and payment receipts.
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
Secure payment gateway processing.
Payment status verification.
Payment webhook handling.
Automated booking notifications.
Background task processing.
Guest email and SMS notifications.
Technology Stack
Layer	Technology
Frontend Framework	Vue.js 3
Frontend Language	TypeScript
Build Tool	Vite
Styling	Tailwind CSS
Backend Language	Python
Backend Framework	FastAPI
API Architecture	RESTful API
Database	PostgreSQL
Database migrations	Alembic
Validation	Pydantic
Authentication	JWT / Secure Sessions
Payment Processing	Stripe or compatible provider
Travel Integration	Amadeus GDS (optional future integration)
Background Jobs	RabbitMQ, Celery
Notifications	Twilio / Email Service
Frontend Hosting	Vercel
Version Control	Git / GitHub
Containerization	Docker

Note: Technologies represent the intended architecture. Integrations will be introduced and verified during implementation.

Architecture Overview

The platform follows a modular client-server architecture that separates the frontend, backend business logic, database, and external integrations.

text
                   CUSTOMERS
                       |
                       v
                VUE 3 FRONTEND
                       |
              +--------+--------+
              |                 |
              v                 v
        BOOKING WEBSITE    ADMIN DASHBOARD
              |                 |
              +--------+--------+
                       |
                       v
                FASTAPI BACKEND
                       |
          +------------+-------------+
          |            |             |
          v            v             v
      POSTGRESQL     PAYMENT       HOTEL
       DATABASE      GATEWAY      SERVICES
          |            |             |
          |            v             |
          |         WEBHOOKS         |
          |            |             |
          +------------+-------------+
                       |
                       v
                 BACKGROUND JOBS
                  RABBITMQ/CELERY
                       |
                +------+------+
                |             |
                v             v
             EMAIL          TWILIO
          NOTIFICATIONS      SMS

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

The current frontend repository structure is:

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


The intended full-stack structure will evolve toward:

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
├── frontend/
│   ├── public/
│   ├── src/
│   │   ├── assets/
│   │   ├── components/
│   │   ├── layouts/
│   │   ├── views/
│   │   ├── router/
│   │   ├── stores/
│   │   ├── services/
│   │   └── main.ts
│   │
│   └── package.json
│
├── README.md
├── PRD.md
├── Technical_Architecture.md
├── Implementation_Guide.md
└── LICENSE


The full-stack structure is a target architecture, not a claim that these directories and modules already exist.

Getting Started
Prerequisites
Node.js (LTS)
npm
Git
Python 3.12+
PostgreSQL
Installation

1. Clone the repository

bash
git clone https://github.com/ar1jml/soljam-hotel.git


Navigate to the project:

bash
cd soljam-hotel


3. Install frontend dependencies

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


Configure the database and environment variables before starting the backend:

bash
uvicorn app.main:app --reload


FastAPI will provide interactive API documentation:

Swagger UI: http://localhost:8000/docs
ReDoc: http://localhost:8000/redoc
Environment Configuration

Backend configuration example:

env
APP_NAME=Soljam Hotel
APP_ENV=development
DEBUG=True

DATABASE_URL=postgresql+psycopg://postgres:password@localhost:5432/soljam_hotel

JWT_SECRET_KEY=your_secure_secret
JWT_ALGORITHM=HS256

FRONTEND_URL=http://localhost:5173

PAYMENT_PROVIDER=your_provider
PAYMENT_SECRET_KEY=your_payment_secret
PAYMENT_WEBHOOK_SECRET=your_webhook_secret


Frontend configuration example:

env
VITE_API_URL=http://localhost:8000/api/v1


Never commit production credentials or API secrets.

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

Live Application: https://soljam-hotel-psi.vercel.app/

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

MIT License

Copyright (c) 2026 Arafat J.

Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the "Software"), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT.

Built by Arafat J. | Python Backend Developer
