# Contacts API

This is a comprehensive RESTful API built with **FastAPI** and **SQLAlchemy** for managing personal contacts. The project implements modern backend practices, including user authentication, email verification, and security features.

## 🚀 Features

* **User Authentication**: Secure registration and login using JWT (JSON Web Tokens).
* **Email Verification**: Users must confirm their email via a verification link sent after registration.
* **Avatar Management**: Users can upload and manage their avatars using **Cloudinary**.
* **Personalized Contacts**: Each user can manage their own list of contacts.
* **Search & Filtering**: Search contacts by name, last name, or email.
* **Birthday Reminders**: Get a list of contacts with birthdays in the next 7 days.
* **Security & Performance**: Rate limiting implemented via **Redis** to prevent abuse.
* **CORS**: Configured for cross-origin resource sharing.

## 🛠 Tech Stack

* **Framework**: FastAPI
* **Database**: PostgreSQL (SQLAlchemy ORM)
* **Authentication**: OAuth2, JWT, Passlib (bcrypt)
* **Email Service**: FastAPI-Mail
* **Image Hosting**: Cloudinary
* **Caching/Limiting**: Redis (via Docker)

## ⚙️ How to run locally

1. **Clone the repository:**
   ```bash
   git clone UMT-pythonweb-hw-11
   cd 