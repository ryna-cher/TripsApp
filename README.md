# Trips Management App

This is a Travel Projects management application. Users can create travel projects, add places they want to visit, add notes, and mark places as visited. When all places in a project are visited, the project is marked as completed.

The project consists of two parts:
1. **Backend** – Django REST API (`travel_company`)
2. **Frontend** – Next.js dashboard (`travel-frontend`)

---

##  Prerequisites

- Python 3.11+
- Node.js 22+ and npm 10+
- SQLite (comes with Python)
- (Optional) Virtual environment for Python

---

##  Backend Setup (Django)

1. Go to the backend folder:

```bash
cd travel_company
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```
## Frontend Setup 

1. Go to the frontend folder:

```bash
cd travel-frontend
npm install
npm run dev
```
