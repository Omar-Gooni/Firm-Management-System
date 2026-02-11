# Farm Management System (Daru-al-falaax)

A professional web application for managing farm operations, activities, expenses, sales, and inventory.

## Features
- **Responsive Dashboard**: KPIs and overview of activities.
- **Farm & Field Management**: Track multiple farms and their specific fields.
- **Activity Log**: Record daily farm work and assign workers.
- **Expense Tracking**: Monitor all costs with detailed categories.
- **Sales Tracking**: Record revenue from crops and products.
- **Role-based Access**: Admin, Manager, and Worker roles.
- **Bilingual UI**: Somali and English labels for better accessibility.

## Tech Stack
- **Backend**: Python Flask (App Factory Pattern)
- **Database**: SQLite (SQLAlchemy ORM)
- **Frontend**: Tailwind CSS + Jinja2 Templates + Alpine.js
- **Auth**: Flask-Login

## Setup Instructions (Windows)

1. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Initialize Database and Seed Data**:
   ```bash
   python seed.py
   ```
   *This command creates the database tables and adds an admin user.*

3. **Run the Application**:
   ```bash
   python run.py
   ```
   The app will be available at `http://127.0.0.1:5000`

## Default Credentials
- **Username**: `admin`
- **Password**: `admin123`

## Directory Structure
- `app/`: Main application package
  - `auth/`: Authentication routes and forms
  - `farms/`: Farm and field management
  - `expenses/`: Cost tracking
  - `sales/` : Revenue tracking
  - `models.py`: Database schema definitions
  - `templates/`: HTML templates with Tailwind CSS
  - `static/`: CSS and JS files
- `config.py`: Configuration settings
- `run.py`: Application entry point
- `seed.py`: Database initialization script
