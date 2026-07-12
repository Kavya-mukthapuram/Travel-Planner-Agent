"""
=============================================================
  IBM Travel Planner Agent — Flask Application
=============================================================
Main Flask application entry point. Provides RESTful API
endpoints for the travel planner frontend.

Usage:
    python app.py
    gunicorn -w 4 -b 0.0.0.0:5000 app:app
=============================================================
"""

import os
import json
import uuid
import logging
from datetime import datetime
from flask import (
    Flask, render_template, request, jsonify,
    session, redirect, url_for
)
from dotenv import load_dotenv
from modules.watsonx_client import WatsonxTravelClient
from modules.agent_instructions import get_quick_prompts, TRAVEL_TYPES, BUDGET_TIERS
from modules.sample_data import (
    FEATURED_DESTINATIONS, SAMPLE_ITINERARY,
    SAMPLE_BUDGET_BREAKDOWN, WEATHER_DATA_MOCK, TRAVEL_TIPS_GENERAL
)

# ── Load environment variables ────────────────────────────────────────────────
load_dotenv()

# ── Logging ───────────────────────────────────────────────────────────────────
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s"
)
logger = logging.getLogger(__name__)

# ── Flask App ─────────────────────────────────────────────────────────────────
app = Flask(__name__)
app.secret_key = os.getenv("FLASK_SECRET_KEY", "dev-secret-change-in-production")
app.config["SESSION_TYPE"] = "filesystem"
app.config["PERMANENT_SESSION_LIFETIME"] = int(os.getenv("SESSION_TTL", 3600))

# ── Watsonx Client (singleton) ────────────────────────────────────────────────
watsonx_client = WatsonxTravelClient()


# ─────────────────────────────────────────────────────────────────────────────
#  Helper Utilities
# ─────────────────────────────────────────────────────────────────────────────

def get_or_create_session_id() -> str:
    if "session_id" not in session:
        session["session_id"] = str(uuid.uuid4())
    return session["session_id"]


def get_conversation_history() -> list:
    return session.get("conversation_history", [])


def save_conversation_history(history: list):
    session["conversation_history"] = history[-40:]  # Keep last 40 messages
    session.modified = True


def get_trip_context() -> dict:
    return session.get("trip_context", {})


def save_trip_context(context: dict):
    session["trip_context"] = context
    session.modified = True


def get_saved_trips() -> list:
    return session.get("saved_trips", [])


def save_trip(trip: dict):
    trips = get_saved_trips()
    trip["id"] = str(uuid.uuid4())
    trip["created_at"] = datetime.now().isoformat()
    trips.append(trip)
    session["saved_trips"] = trips
    session.modified = True
    return trip["id"]


# ─────────────────────────────────────────────────────────────────────────────
#  Page Routes
# ─────────────────────────────────────────────────────────────────────────────

@app.route("/")
def index():
    """Landing page — hero + chat interface."""
    get_or_create_session_id()
    return render_template(
        "index.html",
        quick_prompts=get_quick_prompts(),
        agent_status=watsonx_client.status_message,
        is_ready=watsonx_client.is_ready,
        travel_types=TRAVEL_TYPES,
    )


@app.route("/dashboard")
def dashboard():
    """Travel dashboard with trips, stats, and quick actions."""
    return render_template(
        "dashboard.html",
        saved_trips=get_saved_trips(),
        featured_destinations=FEATURED_DESTINATIONS[:4],
        travel_tips=TRAVEL_TIPS_GENERAL[:4],
        budget_breakdown=SAMPLE_BUDGET_BREAKDOWN,
    )


@app.route("/itinerary")
def itinerary():
    """Itinerary planner page."""
    return render_template(
        "itinerary.html",
        sample_itinerary=SAMPLE_ITINERARY,
        travel_types=TRAVEL_TYPES,
        trip_context=get_trip_context(),
    )


@app.route("/budget")
def budget():
    """Budget tracker page."""
    return render_template(
        "budget.html",
        budget_tiers=BUDGET_TIERS,
        sample_budget=SAMPLE_BUDGET_BREAKDOWN,
        trip_context=get_trip_context(),
    )


@app.route("/explore")
def explore():
    """Destination explorer page."""
    return render_template(
        "explore.html",
        destinations=FEATURED_DESTINATIONS,
        regions=list({d["region"] for d in FEATURED_DESTINATIONS}),
    )


@app.route("/destination/<destination_id>")
def destination_detail(destination_id):
    """Single destination detail page."""
    destination = next(
        (d for d in FEATURED_DESTINATIONS if d["id"] == destination_id),
        None
    )
    if not destination:
        return redirect(url_for("explore"))
    return render_template(
        "destination.html",
        destination=destination,
        weather=WEATHER_DATA_MOCK.get(destination_id, {}),
    )


# ─────────────────────────────────────────────────────────────────────────────
#  API Routes — Chat & AI
# ─────────────────────────────────────────────────────────────────────────────

@app.route("/api/chat", methods=["POST"])
def api_chat():
    """
    Main chat endpoint — sends user message to IBM Granite
    and returns the AI-generated travel response.
    """
    try:
        data = request.get_json(force=True)
        user_message = data.get("message", "").strip()

        if not user_message:
            return jsonify({"error": "Message cannot be empty"}), 400

        if len(user_message) > 4000:
            return jsonify({"error": "Message too long (max 4000 chars)"}), 400

        history = get_conversation_history()
        trip_context = get_trip_context()

        # Generate response
        response = watsonx_client.generate(
            user_message=user_message,
            conversation_history=history,
            trip_context=trip_context
        )

        # Update history
        history.append({"role": "user", "content": user_message})
        history.append({"role": "assistant", "content": response})
        save_conversation_history(history)

        return jsonify({
            "response": response,
            "session_id": get_or_create_session_id(),
            "timestamp": datetime.now().isoformat(),
            "model": watsonx_client.model_id,
        })

    except Exception as e:
        logger.error(f"Chat API error: {e}")
        return jsonify({"error": "An error occurred. Please try again."}), 500


@app.route("/api/generate-itinerary", methods=["POST"])
def api_generate_itinerary():
    """Generate a complete itinerary using IBM Granite."""
    try:
        params = request.get_json(force=True)
        required = ["destination", "duration"]
        for field in required:
            if not params.get(field):
                return jsonify({"error": f"'{field}' is required"}), 400

        # Save to trip context for future chat messages
        save_trip_context(params)

        response = watsonx_client.generate_itinerary(params)

        return jsonify({
            "itinerary": response,
            "params": params,
            "timestamp": datetime.now().isoformat(),
        })

    except Exception as e:
        logger.error(f"Itinerary API error: {e}")
        return jsonify({"error": "Failed to generate itinerary"}), 500


@app.route("/api/generate-budget", methods=["POST"])
def api_generate_budget():
    """Generate a budget estimate using IBM Granite."""
    try:
        params = request.get_json(force=True)
        if not params.get("destination"):
            return jsonify({"error": "destination is required"}), 400

        response = watsonx_client.generate_budget_estimate(params)
        return jsonify({
            "budget": response,
            "params": params,
            "timestamp": datetime.now().isoformat(),
        })

    except Exception as e:
        logger.error(f"Budget API error: {e}")
        return jsonify({"error": "Failed to generate budget estimate"}), 500


@app.route("/api/destination-guide/<destination>")
def api_destination_guide(destination):
    """Generate a destination guide using IBM Granite."""
    try:
        response = watsonx_client.generate_destination_guide(destination)
        return jsonify({
            "guide": response,
            "destination": destination,
            "timestamp": datetime.now().isoformat(),
        })
    except Exception as e:
        logger.error(f"Destination guide API error: {e}")
        return jsonify({"error": "Failed to generate destination guide"}), 500


# ─────────────────────────────────────────────────────────────────────────────
#  API Routes — Data
# ─────────────────────────────────────────────────────────────────────────────

@app.route("/api/destinations")
def api_destinations():
    """Return featured destinations data."""
    region = request.args.get("region")
    tag = request.args.get("tag")
    destinations = FEATURED_DESTINATIONS

    if region:
        destinations = [d for d in destinations if d["region"].lower() == region.lower()]
    if tag:
        destinations = [d for d in destinations if tag.lower() in d.get("tags", [])]

    return jsonify({"destinations": destinations, "count": len(destinations)})


@app.route("/api/weather/<destination_id>")
def api_weather(destination_id):
    """Return weather data for a destination."""
    weather = WEATHER_DATA_MOCK.get(destination_id.lower())
    if not weather:
        return jsonify({"error": "Destination not found"}), 404
    return jsonify({"weather": weather, "destination": destination_id})


@app.route("/api/trips", methods=["GET"])
def api_get_trips():
    """Return saved trips for current session."""
    return jsonify({"trips": get_saved_trips()})


@app.route("/api/trips", methods=["POST"])
def api_save_trip():
    """Save a trip to the current session."""
    try:
        trip_data = request.get_json(force=True)
        trip_id = save_trip(trip_data)
        return jsonify({"success": True, "trip_id": trip_id}), 201
    except Exception as e:
        logger.error(f"Save trip error: {e}")
        return jsonify({"error": "Failed to save trip"}), 500


@app.route("/api/trips/<trip_id>", methods=["DELETE"])
def api_delete_trip(trip_id):
    """Delete a saved trip."""
    trips = get_saved_trips()
    trips = [t for t in trips if t.get("id") != trip_id]
    session["saved_trips"] = trips
    session.modified = True
    return jsonify({"success": True})


@app.route("/api/conversation", methods=["GET"])
def api_get_conversation():
    """Return current conversation history."""
    return jsonify({
        "history": get_conversation_history(),
        "count": len(get_conversation_history())
    })


@app.route("/api/conversation", methods=["DELETE"])
def api_clear_conversation():
    """Clear conversation history."""
    session["conversation_history"] = []
    session["trip_context"] = {}
    session.modified = True
    return jsonify({"success": True, "message": "Conversation cleared"})


@app.route("/api/trip-context", methods=["GET"])
def api_get_context():
    return jsonify(get_trip_context())


@app.route("/api/trip-context", methods=["POST"])
def api_save_context():
    data = request.get_json(force=True)
    save_trip_context(data)
    return jsonify({"success": True})


@app.route("/api/status")
def api_status():
    """Application and IBM Watsonx.ai status endpoint."""
    return jsonify({
        "status": "online",
        "watsonx": {
            "connected": watsonx_client.is_ready,
            "model": watsonx_client.model_id,
            "message": watsonx_client.status_message,
        },
        "version": "1.0.0",
        "timestamp": datetime.now().isoformat(),
    })


@app.route("/api/quick-prompts")
def api_quick_prompts():
    return jsonify({"prompts": get_quick_prompts()})


@app.route("/api/travel-tips")
def api_travel_tips():
    category = request.args.get("category")
    tips = TRAVEL_TIPS_GENERAL
    if category:
        tips = [t for t in tips if t["category"].lower() == category.lower()]
    return jsonify({"tips": tips})


# ─────────────────────────────────────────────────────────────────────────────
#  Error Handlers
# ─────────────────────────────────────────────────────────────────────────────

@app.errorhandler(404)
def not_found(e):
    if request.path.startswith("/api/"):
        return jsonify({"error": "Endpoint not found"}), 404
    return render_template("index.html", quick_prompts=get_quick_prompts()), 404


@app.errorhandler(500)
def server_error(e):
    if request.path.startswith("/api/"):
        return jsonify({"error": "Internal server error"}), 500
    return render_template("index.html", quick_prompts=get_quick_prompts()), 500


# ─────────────────────────────────────────────────────────────────────────────
#  Application Entry Point
# ─────────────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    # Attempt to initialize Watsonx.ai on startup
    logger.info("Initializing IBM Watsonx.ai Travel Planner Agent...")
    watsonx_client.initialize()
    logger.info(f"Status: {watsonx_client.status_message}")

    host = os.getenv("APP_HOST", "0.0.0.0")
    port = int(os.getenv("APP_PORT", 5000))
    debug = os.getenv("FLASK_DEBUG", "True").lower() == "true"

    logger.info(f"Starting server on http://{host}:{port}")
    app.run(host=host, port=port, debug=debug)
