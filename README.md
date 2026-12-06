# ANO KAYA 'TO?

## Project Overview

**ANO KAYA 'TO?** is a Filipino dream journal web application that allows users to record their dreams, explore traditional Filipino dream symbols, and discover documented interpretations based on Filipino cultural beliefs and *pamahiin*.

The system provides account management, personalized dream journaling, dream symbol lookup, and dream pattern tracking.

**Live Deployment:** https://ano-kaya-to.onrender.com

**GitHub Repository:** https://github.com/ChristianJosh127/AnoKayaTo-Sapuras-ChristianJosh-G7

## Core Feature: Dream Journal

The Dream Journal is the core feature implemented for Project Development 2.

Users can:

- Create and save dream entries.
- View their recorded dreams.
- Edit existing dream entries.
- Delete dream entries.
- Associate available dream symbols with their entries.

Each dream entry is associated with its owner. Users must log in to access their journals and can only view or modify their own entries.

Dream records and their associated symbols are stored in the PostgreSQL database hosted through Supabase.

## Other System Features

### Account Management

- User registration
- User login and logout
- Password hashing through Django authentication
- Role-based access for Admin and User accounts
- Separate Admin and User dashboards
- User profile viewing and editing

### Dream Symbol Lookup

- Search and browse available dream symbols.
- View symbol descriptions and traditional interpretations.
- Read documented cultural context and source references.
- Public access to symbol lookup.

### Pattern Tracker

- Tracks recurring dream symbols based on a user's recorded dreams.
- Becomes available after the user records at least 15 dreams.
- Displays symbols appearing in at least two distinct dream entries.

### Features Not Yet Implemented

- User-facing Dream Interpretation functionality is not yet implemented.

## Technologies Used

- Python
- Django 6.1.3
- Django Templates (HTML/CSS)
- PostgreSQL
- Supabase
- psycopg
- python-dotenv
- Gunicorn
- WhiteNoise
- Render
- Git and GitHub

## Project Structure

- `accounts/` – Account management, authentication, profiles, dashboards, and related templates.
- `dreams/` – Dream Journal, dream symbols, interpretations, sources, and Pattern Tracker functionality.
- `config/` – Django project settings and configuration.
- `docs/` – Project Development completion reports and documentation.
- `manage.py` – Django management utility.
- `requirements.txt` – Project dependencies.
- `.gitignore` – Excludes environment files, virtual environments, and generated files.

## Local Setup Instructions

### 1. Clone the Repository

```bash
git clone https://github.com/ChristianJosh127/AnoKayaTo-Sapuras-ChristianJosh-G7.git
cd AnoKayaTo-Sapuras-ChristianJosh-G7
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

### 3. Activate the Virtual Environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Environment Variables

Create a `.env` file in the project's root directory.

Add the following variables using your own Django and Supabase PostgreSQL credentials:

```env
DJANGO_SECRET_KEY=your-django-secret-key
DJANGO_DEBUG=True
DJANGO_ALLOWED_HOSTS=localhost,127.0.0.1

DB_NAME=your-database-name
DB_USER=your-database-user
DB_PASSWORD=your-database-password
DB_HOST=your-database-host
DB_PORT=5432
DB_SSLMODE=require
```

**Important:** Replace the example values with your actual credentials. Never commit your `.env` file or share database passwords publicly.

For local development, `DJANGO_DEBUG` can be set to `True`. For production deployment, set it to `False` and configure the appropriate allowed hosts and CSRF trusted origins.

### 6. Apply Database Migrations

```bash
python manage.py migrate
```

### 7. Start the Development Server

```bash
python manage.py runserver
```

Open the application in your browser:

`http://127.0.0.1:8000/login/`

## Production Deployment

The application is deployed using Render.

**Live URL:** https://ano-kaya-to.onrender.com

### Deployment Configuration

- Hosting platform: Render
- Deployment branch: `main`
- Production server: Gunicorn
- Static file handling: WhiteNoise
- Database: Supabase PostgreSQL
- Database connection: Environment variables
- Static files: Django `collectstatic`

### Render Build Command

```bash
pip install -r requirements.txt && python manage.py collectstatic --noinput && python manage.py migrate
```

### Render Start Command

```bash
gunicorn config.wsgi:application
```

### Production Environment Variables

Configure the required environment variables through the Render service's Environment settings. These include:

- `DJANGO_SECRET_KEY`
- `DJANGO_DEBUG`
- `DJANGO_ALLOWED_HOSTS` (where applicable)
- `DB_NAME`
- `DB_USER`
- `DB_PASSWORD`
- `DB_HOST`
- `DB_PORT`
- `DB_SSLMODE`

Never store production credentials directly in the repository.

## Test Accounts

The following test accounts are provided for checking the deployed application.

| Role | Username | Password |
|---|---|---|
| Admin | `AdminTest` | `PD3Admin!2026_Test@123` |
| Registered User | `UserTest` | `PD3User!2026_Test@123` |

These accounts can be used to verify authentication, role-based access, and dashboard functionality.

## Automated Testing

The project includes Django automated tests for the core Dream Journal and Pattern Tracker functionality.

To run the complete test suite, execute:

```bash
python manage.py test
```

The tests cover important application behavior, including:

- Valid and invalid dream entry submissions.
- Login requirements for protected pages.
- Prevention of unauthorized access to another user's dream entries.
- Dream entry creation, editing, and deletion.
- Pattern Tracker access requirements.
- Pattern Tracker locked and unlocked states.

## Database

The application uses PostgreSQL hosted through Supabase. Database credentials and connection settings are loaded from environment variables.

## Developers

**Christian Josh Sapuras – G7**