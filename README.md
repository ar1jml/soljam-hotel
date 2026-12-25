Soljam Hotel
A Modern Hotel Booking & Management Platform

Soljam Hotel is a modern hotel booking platform designed to simplify hotel reservations, streamline payment processing, and improve guest experiences through automation and intelligent pricing.

The platform combines a Vue 3 frontend with a planned full-stack architecture featuring FastAPI, PostgreSQL, Stripe, Amadeus GDS, RabbitMQ/Celery, and Twilio integrations.

!Vue !Vite !Python !FastAPI !PostgreSQL !Stripe

Overview

Soljam Hotel aims to provide a seamless hotel booking experience through a modern web interface and an extensible backend architecture.

The platform is designed to support hotel discovery, reservation management, dynamic pricing, secure payment processing, and automated guest notifications.

Platform Capabilities
Hotel discovery and booking experience.
Reservation and booking management.
Dynamic pricing through Amadeus GDS integration.
Payment processing with Stripe.
Automated payment event handling through Stripe webhooks.
Background task processing with RabbitMQ and Celery.
Guest SMS notifications through Twilio.
Modern and responsive Vue 3 frontend.
Technology Stack
Layer	Technology
Frontend	Vue 3
Build Tool	Vite
Backend	Python, FastAPI
Database	PostgreSQL
ORM	SQLAlchemy
Payment Processing	Stripe
Travel Integration	Amadeus GDS
Background Jobs	RabbitMQ, Celery
Notifications	Twilio
Frontend Hosting	Vercel
Architecture Overview

The intended platform architecture separates the frontend experience from backend services.

text
             CLIENT
               |
               v
          Vue 3 Frontend
               |
               v
          FastAPI Backend
               |
       +-------+--------+
       |       |        |
       v       v        v
   PostgreSQL Stripe  Amadeus
       |
       v
   RabbitMQ
       |
       v
   Celery Workers
       |
       v
   Twilio SMS

Project Structure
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


Note: This is an illustrative frontend structure; adjust it to match the actual source folders.

Getting Started
Prerequisites
Node.js
npm
Git
Installation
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

Deployment

The frontend deployment is available at:

Live Application: https://soljam-hotel-psi.vercel.app/

Future Development
Complete backend API integration.
End-to-end reservation workflows.
Secure payment lifecycle.
Real-time availability and pricing.
Automated booking confirmations.
Guest account and reservation management.
Improved administration and hotel management tools.
License

License information to be added.

Soljam Hotel — Simplifying Hotel Reservations Through Technology.
