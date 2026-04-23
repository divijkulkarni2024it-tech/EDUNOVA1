from flask import Flask, jsonify
from flask_cors import CORS
from db import db
from config import Config

app = Flask(__name__)
app.config.from_object(Config)

CORS(app, supports_credentials=True, origins="*")

db.init_app(app)

# ── Blueprints ─────────────────────────────────────────────────────────────────
from routes.auth      import auth_bp
from routes.courses   import courses_bp
from routes.contact   import contact_bp
from routes.dashboard import dashboard_bp
from routes.payment   import payment_bp

app.register_blueprint(auth_bp,       url_prefix="/api/auth")
app.register_blueprint(courses_bp,    url_prefix="/api/courses")
app.register_blueprint(contact_bp,    url_prefix="/api/contact")
app.register_blueprint(dashboard_bp,  url_prefix="/api/dashboard")
app.register_blueprint(payment_bp,    url_prefix="/api/payments")

@app.route("/api/health")
def health():
    return jsonify({"status": "ok", "message": "EduNova backend running"})

if __name__ == "__main__":
    app.run(debug=True, port=5000)
