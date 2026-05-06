from flask import Flask, render_template, request, redirect, url_for, flash
from datetime import datetime
import sqlite3

app = Flask(__name__)
app.secret_key = "change-this-secret-key"

SERVICES = [
    {
        "title": "Business Website Development",
        "description": "Professional websites for small businesses, portfolios, startups, restaurants, service providers, and online brands."
    },
    {
        "title": "Automation Engineering",
        "description": "Python and .NET automation tools for reports, spreadsheets, file processing, APIs, data cleanup, and repetitive workflows."
    },
    {
        "title": "Data Integration & ETL",
        "description": "Database migrations, SQL workflows, ETL pipelines, reporting systems, and business data automation."
    },
    {
        "title": "Technical Support & Debugging",
        "description": "Help fixing code errors, deployment issues, APIs, databases, application bugs, and project setup problems."
    },
    {
        "title": "DevOps & Infrastructure",
        "description": "Docker, CI/CD pipelines, Jenkins, Linux/Windows server support, cloud deployment help, and infrastructure automation."
    },
    {
        "title": "Custom Software Tools",
        "description": "Dashboards, internal business tools, scheduling systems, admin panels, and lightweight custom applications."
    }
]

PRICING = [
    {"title": "Starter Website", "price": "$250+", "description": "Simple landing page, portfolio, or small business website."},
    {"title": "Business Website", "price": "$600+", "description": "Multi-page professional website with services, branding, and contact form."},
    {"title": "Automation Script", "price": "$100+", "description": "Python/.NET scripts to automate manual business tasks."},
    {"title": "Technical Help", "price": "$40/hr", "description": "Debugging, setup help, deployment support, and code troubleshooting."},
    {"title": "Monthly Maintenance", "price": "$75/mo+", "description": "Ongoing updates, small fixes, website support, and technical maintenance."}
]

PORTFOLIO = [
    {
        "title": "Docker Container Management Application",
        "description": "Cross-platform app built with Python, Electron, JavaScript, React, Bootstrap, and Golang to help manage Docker containers."
    },
    {
        "title": "Healthcare Workflow Automation",
        "description": "Built automation tools, ETL workflows, APIs, and scheduling systems to reduce manual work in healthcare operations."
    },
    {
        "title": "Intel DevOps & Infrastructure Automation",
        "description": "Engineered CI/CD pipelines, Python automation workflows, dashboards, and backend tooling using Jenkins, Docker, and DevOps practices."
    }
]


def init_db():
    conn = sqlite3.connect("leads.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS leads (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL,
            service TEXT NOT NULL,
            message TEXT NOT NULL,
            created_at TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()


@app.route("/")
def home():
    return render_template(
        "index.html",
        services=SERVICES,
        pricing=PRICING,
        portfolio=PORTFOLIO
    )


@app.route("/contact", methods=["POST"])
def contact():
    name = request.form.get("name", "").strip()
    email = request.form.get("email", "").strip()
    service = request.form.get("service", "").strip()
    message = request.form.get("message", "").strip()

    if not name or not email or not service or not message:
        flash("Please fill out all fields before submitting.", "error")
        return redirect(url_for("home") + "#contact")

    conn = sqlite3.connect("leads.db")
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO leads (name, email, service, message, created_at)
        VALUES (?, ?, ?, ?, ?)
    """, (name, email, service, message, datetime.now().strftime("%Y-%m-%d %H:%M:%S")))

    conn.commit()
    conn.close()

    print("\nNew business lead")
    print(f"Name: {name}")
    print(f"Email: {email}")
    print(f"Service: {service}")
    print(f"Message: {message}\n")

    flash("Thanks! Your request was submitted. I will get back to you soon.", "success")
    return redirect(url_for("home") + "#contact")


if __name__ == "__main__":
    init_db()
    app.run(debug=True)