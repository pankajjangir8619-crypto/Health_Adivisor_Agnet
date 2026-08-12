from flask import Flask, render_template, request, jsonify, redirect, url_for
from config import Config
from agents.orchestrator import HealthAdvisoryOrchestrator
from services.database import init_db, get_profile, save_profile, log_meal, get_meals

app = Flask(__name__)
app.config.from_object(Config)
init_db()
agent = HealthAdvisoryOrchestrator()

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat")
def chat():
    return render_template("chat.html")

@app.post("/api/chat")
def api_chat():
    data = request.get_json() or {}
    message = data.get("message", "").strip()
    if not message:
        return jsonify({"error": "Please enter a question"}), 400
    result = agent.run(message, get_profile())
    return jsonify(result)

@app.route("/profile", methods=["GET", "POST"])
def profile():
    if request.method == "POST":
        save_profile({k: request.form.get(k, "") for k in
            ["name","age","weight","height","condition","goal","diet","allergies"]})
        return redirect(url_for("profile"))
    return render_template("profile.html", profile=get_profile())

@app.route("/plan")
def plan():
    result = agent.run("Create a simple preventive health and nutrition plan.", get_profile())
    return render_template("plan.html", result=result)

@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html", meals=get_meals(), profile=get_profile())

@app.post("/api/meal")
def api_meal():
    data = request.get_json() or {}
    log_meal(data)
    return jsonify({"success": True})

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
