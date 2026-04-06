
from flask import Flask, jsonify

app = Flask(__name__)

# --- Data Store (In-memory for simplicity) ---
members = [
    {"id": 1, "name": "Alice Johnson", "plan": "Premium", "status": "Active"},
    {"id": 2, "name": "Bob Smith",     "plan": "Basic",   "status": "Active"},
    {"id": 3, "name": "Carol White",   "plan": "Premium", "status": "Inactive"},
]

classes = [
    {"id": 1, "name": "Yoga",        "trainer": "Sarah", "slots": 10},
    {"id": 2, "name": "Zumba",       "trainer": "Mike",  "slots": 15},
    {"id": 3, "name": "CrossFit",    "trainer": "Jake",  "slots": 8},
]

# --- Routes ---

@app.route('/')
def home():
    return jsonify({
        "gym": "ACEest Fitness & Gym",
        "message": "Welcome! API is running.",
        "version": "1.0.0"
    })

@app.route('/members')
def get_members():
    return jsonify({"total": len(members), "members": members})

@app.route('/members/active')
def get_active_members():
    active = [m for m in members if m["status"] == "Active"]
    return jsonify({"total": len(active), "members": active})

@app.route('/classes')
def get_classes():
    return jsonify({"total": len(classes), "classes": classes})

@app.route('/classes/available')
def get_available_classes():
    available = [c for c in classes if c["slots"] > 0]
    return jsonify({"total": len(available), "classes": available})

@app.route('/health')
def health_check():
    return jsonify({"status": "healthy", "service": "ACEest Gym API"})

# --- Helper functions (used by tests) ---

def get_member_count():
    return len(members)

def get_active_member_count():
    return len([m for m in members if m["status"] == "Active"])

def get_class_count():
    return len(classes)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)