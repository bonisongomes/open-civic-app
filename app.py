import os
from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = "supersecret"  # needed for flash messages

# --- Sample in-memory data ---
projects = {
    "mumbai": {
        "ongoing": [
            {"id": 1, "name": "Metro Line 3", "description": "Underground metro corridor."},
            {"id": 2, "name": "Coastal Road", "description": "Marine Drive to Worli sea link."}
        ],
        "completed": [
            {"id": 3, "name": "Eastern Freeway", "description": "Connects South Mumbai to Chembur."}
        ]
    },
    "delhi": {
        "ongoing": [
            {"id": 4, "name": "Delhi Metro Phase IV", "description": "New metro lines expansion."}
        ],
        "completed": [
            {"id": 5, "name": "Signature Bridge", "description": "Iconic bridge over Yamuna."}
        ]
    }
}

# --- Store road issues ---
road_issues = []


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/projects/<city>")
def show_projects(city):
    city = city.lower()
    if city in projects:
        return render_template("projects.html", city=city.title(), data=projects[city])
    flash("City not found", "danger")
    return redirect(url_for("home"))


@app.route("/issues", methods=["GET", "POST"])
def issues():
    if request.method == "POST":
        city = request.form.get("city")
        description = request.form.get("description")
        if not city or not description:
            flash("Please provide both city and description", "warning")
        else:
            issue = {
                "id": len(road_issues) + 1,
                "city": city.title(),
                "description": description,
                "status": "Reported"
            }
            road_issues.append(issue)
            flash("Issue reported successfully!", "success")
        return redirect(url_for("issues"))

    return render_template("issues.html", issues=road_issues)


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)