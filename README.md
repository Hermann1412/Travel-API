# Travel Destinations REST API

A simple CRUD REST API built with **Flask** and **SQLite** for managing travel destinations.

---

## Tech Stack

| Tool | Role |
|---|---|
| Python 3 | Language |
| Flask | Web framework |
| Flask-SQLAlchemy | ORM / database layer |
| SQLite | Local database (`travel.db`) |
| HTTPie | API testing from the terminal |

---

## Setup

```bash
# 1. Create and activate a virtual environment
python -m venv api_env
source api_env/Scripts/activate   # Windows Git Bash
# or: api_env\Scripts\activate    # Windows CMD/PowerShell

# 2. Install dependencies
pip install flask flask-sqlalchemy

# 3. Run the server
python main.py
```

The server starts at `http://127.0.0.1:5000`.

---

## Endpoints

| Method | URL | Description |
|---|---|---|
| GET | `/` | Health check |
| GET | `/destinations` | List all destinations |
| GET | `/destinations/<id>` | Get one destination |
| POST | `/destinations` | Add a destination |
| PUT | `/destinations/<id>` | Update a destination |
| DELETE | `/destinations/<id>` | Delete a destination |

---

## Testing with HTTPie

```bash
# Health check
http GET http://127.0.0.1:5000/

# List all destinations
http GET http://127.0.0.1:5000/destinations

# Get destination with id=1
http GET http://127.0.0.1:5000/destinations/1

# Add a new destination
http POST http://127.0.0.1:5000/destinations \
  destination="Paris" country="France" rating:=4.8

# Update destination id=1
http PUT http://127.0.0.1:5000/destinations/1 \
  rating:=5.0

# Delete destination id=1
http DELETE http://127.0.0.1:5000/destinations/1
```

---

## Project Structure

```
Python_API/
├── main.py          # All routes, model, and app config
├── README.md        # This file
└── instance/
    └── travel.db    # SQLite database (auto-created on first run)
```
