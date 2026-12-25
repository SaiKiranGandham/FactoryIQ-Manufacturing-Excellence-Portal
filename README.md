# FactoryIQ – Manufacturing Excellence Portal

A Django-based web application designed to streamline manufacturing operations, production management, quality control, and supply chain activities through a centralized platform.

## Live Demo

https://factoryiq-manufacturing-excellence.onrender.com/

## GitHub Repository

https://github.com/SaiKiranGandham/FactoryIQ-Manufacturing-Excellence-Portal

## Project Overview

FactoryIQ is a centralized manufacturing management platform developed to improve operational visibility and simplify manufacturing workflows. It provides an organized interface for managing production programs, monitoring quality activities, and handling supply chain operations.

## Key Features

- Dashboard Management: Centralized overview of manufacturing activities and operational information.
- Production Management: Manage production programs and monitor manufacturing activities.
- Quality Management: Organize quality control processes and inspection activities.
- Supply Chain Management: Manage and monitor supply chain operations.
- Program Management: Track and organize manufacturing programs.
- Operational Monitoring: Access important manufacturing information through a unified interface.

## Technology Stack

| Category | Technology |
|---|---|
| Programming Language | Python |
| Backend Framework | Django |
| Frontend | HTML, CSS, JavaScript |
| Database | SQLite |
| Deployment Platform | Render |
| Version Control | Git and GitHub |

## Project Structure

```text
FactoryIQ/
│
├── config/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── dashboard/
│   ├── templates/
│   ├── migrations/
│   ├── urls.py
│   ├── views.py
│   ├── models.py
│   └── tests.py
│
├── templates/
├── manage.py
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/SaiKiranGandham/FactoryIQ-Manufacturing-Excellence-Portal.git
```

### 2. Navigate to the Project Directory

```bash
cd FactoryIQ-Manufacturing-Excellence-Portal
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

For Windows:

```bash
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Apply Database Migrations

```bash
python manage.py migrate
```

### 7. Run the Development Server

```bash
python manage.py runserver
```

Open the application in your browser:

http://127.0.0.1:8000/

## Deployment

The application is deployed on Render and is accessible through the following URL:

https://factoryiq-manufacturing-excellence.onrender.com/

## Project Objective

The objective of FactoryIQ is to provide a unified digital solution for manufacturing organizations by simplifying production workflows, supporting quality management, improving supply chain visibility, and organizing manufacturing operations.

## Developer

Sai Kiran Gandham
