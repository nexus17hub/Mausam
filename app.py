from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)

app.secret_key = "mausam_week3_secret_key"


# Weather information for each interest
interest_details = {
    "Health": {
        "title": "Health-conscious",
        "emoji": "🌿",
        "description": "AQI, pollen count, UV index and humidity levels.",
        "focus": "Weather conditions that may affect your health."
    },
    "Fitness": {
        "title": "Outdoor Fitness",
        "emoji": "🏃",
        "description": "Sunrise, sunset, wind speed and running hours.",
        "focus": "Find suitable weather conditions for outdoor exercise."
    },
    "Beach": {
        "title": "Beachgoers & Surfers",
        "emoji": "🏖️",
        "description": "Sea conditions, tides, wave height and water temperature.",
        "focus": "Weather and sea conditions for beach activities."
    },
    "Travel": {
        "title": "Travelers",
        "emoji": "✈️",
        "description": "Destination weather, travel alerts and packing suggestions.",
        "focus": "Plan your journeys according to the weather."
    },
    "Family": {
        "title": "Parents & Families",
        "emoji": "👨‍👩‍👧",
        "description": "School commute conditions, rain alerts and weather warnings.",
        "focus": "Stay prepared for your family's daily activities."
    },
    "Agriculture": {
        "title": "Agriculture & Gardeners",
        "emoji": "🌾",
        "description": "Rainfall predictions, soil moisture and frost alerts.",
        "focus": "Weather information to support gardening and farming."
    },
    "Commuters": {
        "title": "Commuters",
        "emoji": "🚗",
        "description": "Visibility, fog alerts, storms and traffic-related weather.",
        "focus": "Prepare for changing weather during your commute."
    },
    "Events": {
        "title": "Event Planners",
        "emoji": "🎉",
        "description": "Extended forecasts, rain probability and comfort index.",
        "focus": "Plan outdoor events with weather conditions in mind."
    }
}


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/interests", methods=["GET", "POST"])
def interests():

    error = None

    if request.method == "POST":

        selected_interests = request.form.getlist("interests")

        if not selected_interests:
            error = "Please select at least one interest."

            return render_template(
                "interests.html",
                selected_interests=[],
                error=error,
                submitted=False
            )

        session["interests"] = selected_interests

        print("Selected interests:", selected_interests)

        return redirect(url_for("dashboard"))

    return render_template(
        "interests.html",
        selected_interests=session.get("interests", []),
        error=error,
        submitted=False
    )


@app.route("/dashboard")
def dashboard():

    selected_interests = session.get("interests", [])

    if not selected_interests:
        return redirect(url_for("interests"))

    dashboard_data = [
        interest_details[interest]
        for interest in selected_interests
        if interest in interest_details
    ]

    return render_template(
        "dashboard.html",
        dashboard_data=dashboard_data
    )


if __name__ == "__main__":
    app.run(debug=True)
