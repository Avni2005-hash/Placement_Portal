# Placement Portal API – Project Overview

## 📌 Project Goal
To build a basic backend system for managing Recruitment Drives using Django and Django REST Framework.

---

# 🧭 Step-by-Step Implementation (In Proper Order)

## 1️⃣ Created Django Project

Command used:
python manage.py startproject placement_portal

Purpose:
This created the main configuration of the website including:
- settings.py
- main urls.py
- project-level configuration

Project = Entire website container.

---

## 2️⃣ Created Django App

Command used:
python manage.py startapp recruitment

Purpose:
App handles a specific feature.
Here, the "recruitment" app manages recruitment drives.

Project = Full system  
App = Feature module

---

## 3️⃣ Created Model (Database Structure)

File:
recruitment/models.py

Created model:
RecruitmentDrive

Purpose:
Defines database table structure:
- company_name
- role
- location

Model = Blueprint of database table.

---

## 4️⃣ Ran Migrations

Commands used:
python manage.py makemigrations
python manage.py migrate

Purpose:
- Converts model into SQL
- Creates actual table in SQLite database

Database file:
db.sqlite3

---

## 5️⃣ Registered Model in Admin Panel

File:
recruitment/admin.py

Purpose:
Allows adding/editing recruitment drives from:
http://127.0.0.1:8000/admin/

Admin panel is for managing data easily.

---

## 6️⃣ Installed Django REST Framework

Purpose:
To build API endpoints that return JSON data.

Added in:
settings.py → INSTALLED_APPS

---

## 7️⃣ Created Serializer

File:
recruitment/serializers.py

Purpose:
Converts:
Database object → JSON
JSON → Database object

Serializer enables API responses.

---

## 8️⃣ Created API View

File:
recruitment/views.py

Created endpoint:
GET /drives/
POST /drives/

Purpose:
Handles HTTP requests.
- GET → Fetch recruitment drives
- POST → Create new recruitment drive

View = Logic layer.

---

## 9️⃣ Connected URL

File:
placement_portal/urls.py

Connected:
path('drives/', get_drives)

Purpose:
Maps URL to view function.

URL → View → Model → Serializer → JSON

---

## 🔟 Tested API

Opened:
http://127.0.0.1:8000/drives/

Received:
- HTTP 200 OK
- JSON response

This confirmed API works successfully.

Flow:
1. URL matches in urls.py
2. View function executes
3. Model fetches data
4. Serializer converts data to JSON
5. JSON returned as response

