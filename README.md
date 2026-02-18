# Smart Car Parking Monitoring & Alert System (Backend)

## Project Overview

This project is a **Smart Car Parking Monitoring & Alert System** backend built using **Django** and **Django REST Framework (DRF)**.

The system simulates a real-world parking facility where parking slots are monitored by devices that send telemetry and occupancy data.  
The backend is responsible for **data ingestion, monitoring, alerting, and reporting**.

---

## 🛠 Tech Stack

- **Backend:** Django, Django REST Framework  
- **Database:** SQLite (for development)  
- **Language:** Python 3.12  

---

## ✅ Features Implemented So Far

### 1️⃣ Core Data Models (Completed)

The following models have been fully designed and implemented:

- **ParkingFacility**
  - Represents a parking site/building
- **ParkingZone**
  - Zones under a facility (Basement-1, VIP, etc.)
  - Supports daily parking targets
- **Device**
  - Represents a sensor attached to a parking slot
  - Tracks `last_seen` and active status
- **Telemetry**
  - Time-series operational data from devices
  - Prevents duplicate records per device & timestamp
- **ParkingLog**
  - Tracks occupancy (occupied/free) events
- **Alert**
  - Stores alerts with severity levels (INFO / WARNING / CRITICAL)
  - Supports active/inactive state

✔ Clean relational design  
✔ Proper foreign key usage  
✔ Constraints for data integrity  

---

### 2️⃣ API Foundations (Completed)

- Django REST Framework setup
- App-level API routing (`/api/`)
- Serializer structure introduced
- Working **Parking Zone List API**
- Correct handling of derived fields (e.g., `facility_name`)

---

### 3️⃣ Parking Zone API (Completed)

- **GET /api/zones/**
  - Lists all parking zones
  - Includes:
    - Zone name
    - Daily target
    - Parent facility name
- Demonstrates:
  - ForeignKey traversal
  - `SerializerMethodField`
  - Clean API response structure

---

## 🚧 Features In Progress

- **Device API**
  - Device listing & registration
  - Health status & last-seen tracking

---

## ⏳ Planned Features (Next Steps)

### Backend
- Telemetry ingestion API (single & bulk)
- Parking occupancy log ingestion
- Alert generation logic:
  - Device offline detection
  - Abnormal power usage
- Dashboard summary API:
  - Current occupancy
  - Total events
  - Active alerts
  - Efficiency vs target
- Device health scoring (0–100)

### Frontend (Planned)
- React dashboard
- Live polling (every 10 seconds)
- Zone-wise and device-wise monitoring
- Alert management panel

---

## 🧠 Design Decisions

- **Step-by-step development**
  - Each feature is implemented fully before moving to the next
- **No hardcoded data**
  - All data is stored and retrieved from the database
- **Simple & readable logic**
  - Prioritized clarity over over-engineering
- **Interview-focused**
  - Emphasis on clean modeling, business logic, and explanation

---

## ▶️ Setup Instructions

```bash
# Create virtual environment
python -m venv env
source env/bin/activate  # Windows: env\Scripts\activate

# Install dependencies
pip install django djangorestframework

# Run migrations
python manage.py makemigrations
python manage.py migrate

# Start server
python manage.py runserver
