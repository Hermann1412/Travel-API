# ============================================================
#  Travel Destinations REST API
#  Author : Hermann N'zi Ngenda
#  Stack  : Flask + Flask-SQLAlchemy + SQLite
# ============================================================

# Flask      - the web framework that handles HTTP requests and routes
# jsonify    - converts Python dicts/lists into JSON HTTP responses
# request    - gives access to the incoming request body (e.g. POST data)
from flask import Flask, jsonify, request

# SQLAlchemy - ORM (Object Relational Mapper) that lets us work with the
#              database using Python classes instead of raw SQL
from flask_sqlalchemy import SQLAlchemy

# Create the Flask application instance.
# __name__ tells Flask where to look for resources (templates, static files, etc.)
app = Flask(__name__)

# ── Database configuration ───────────────────────────────────────────────────
# Tell SQLAlchemy to use a local SQLite file called "travel.db".
# The file is created automatically in the "instance/" folder on first run.
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///travel.db"

# Bind the SQLAlchemy extension to our Flask app
db = SQLAlchemy(app)


# ── Database Model ────────────────────────────────────────────────────────────
# Each class that inherits from db.Model becomes a table in the database.
# SQLAlchemy maps the class attributes to table columns automatically.
class Destination(db.Model):
    # Primary key: auto-incremented integer that uniquely identifies each row
    id = db.Column(db.Integer, primary_key=True)

    # Name of the destination (e.g. "Paris") — max 50 chars, cannot be empty
    destination = db.Column(db.String(50), nullable=False)

    # Country the destination belongs to — max 50 chars, cannot be empty
    country = db.Column(db.String(50), nullable=False)

    # User rating stored as a decimal number (e.g. 4.5)
    rating = db.Column(db.Float, nullable=False)

    # Helper method: converts a Destination object into a plain Python dict
    # so it can be serialised to JSON and sent back to the client
    def to_dict(self):
        return {
            "id": self.id,
            "destination": self.destination,
            "country": self.country,
            "rating": self.rating
        }


# ── Table creation ────────────────────────────────────────────────────────────
# app_context() is required whenever we interact with the database outside
# of a request. db.create_all() reads every db.Model class and creates the
# corresponding table if it does not already exist.
with app.app_context():
    db.create_all()


# ── Routes ────────────────────────────────────────────────────────────────────

# HOME  GET /
# Simple health-check endpoint — confirms the API is running
@app.route("/")
def home():
    return jsonify({"message": "Welcome to the Travel API"})


# LIST  GET /destinations
# Returns every destination stored in the database as a JSON array
@app.route("/destinations", methods=["GET"])
def get_destinations():
    # Query the Destination table and fetch all rows
    destinations = Destination.query.all()

    # Build a list of dicts (one per row) and wrap it in a JSON response
    return jsonify([destination.to_dict() for destination in destinations])


# DETAIL  GET /destinations/<id>
# Returns a single destination identified by its integer primary key.
# Flask extracts the <int:destination_id> segment from the URL automatically.
@app.route("/destinations/<int:destination_id>", methods=["GET"])
def get_destination(destination_id):
    # Look up the row whose primary key matches destination_id
    destination = Destination.query.get(destination_id)

    if destination:
        # Record found — return it as JSON with HTTP 200
        return jsonify(destination.to_dict())
    else:
        # No matching record — return an error message with HTTP 404
        return jsonify({"error": "Destination not found!"}), 404


# CREATE  POST /destinations
# Accepts a JSON body, creates a new destination row, and returns it
@app.route("/destinations", methods=["POST"])
def add_destination():
    # Parse the JSON body sent by the client (e.g. via HTTPie or Postman)
    data = request.get_json()

    # Build a new Destination object from the received data
    new_destination = Destination(
        destination=data["destination"],
        country=data["country"],
        rating=data["rating"]
    )

    # Stage the new object and write it to the database
    db.session.add(new_destination)
    db.session.commit()

    # Return the newly created record with HTTP 201 Created
    return jsonify(new_destination.to_dict()), 201


# UPDATE  PUT /destinations/<id>
# Replaces one or more fields of an existing destination
@app.route("/destinations/<int:destination_id>", methods=["PUT"])
def update_destinations(destination_id):
    # Parse incoming JSON body
    data = request.get_json()

    # Fetch the destination we want to update
    destination = Destination.query.get(destination_id)

    if destination:
        # data.get(key, fallback) — if the client omits a field,
        # we keep the current value instead of overwriting it with None
        destination.destination = data.get("destination", destination.destination)
        destination.country = data.get("country", destination.country)
        destination.rating = data.get("rating", destination.rating)

        # Persist the changes
        db.session.commit()

        return jsonify(destination.to_dict())

    else:
        return jsonify({"error": "Destination not found!"}), 404


# DELETE  DELETE /destinations/<id>
# Permanently removes a destination from the database
@app.route("/destinations/<int:destination_id>", methods=["DELETE"])
def delete_destination(destination_id):
    # Fetch the destination to delete
    destination = Destination.query.get(destination_id)

    if destination:
        # Remove from the session and commit the deletion
        db.session.delete(destination)
        db.session.commit()

        return jsonify({"message": "destination was deleted!"})
    else:
        return jsonify({"error": "Destination not found!"}), 404


# ── Entry point ───────────────────────────────────────────────────────────────
# Only runs when this file is executed directly (not when imported as a module).
# debug=True enables auto-reload on code changes and detailed error pages.
if __name__ == "__main__":
    app.run(debug=True)
