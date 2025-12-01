from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    my_projects = [
        {
            "title": "Cafe API",
            "desc": "A RESTful API built with Flask and SQLite...",
            "tech": ["Python", "Flask", "SQLAlchemy"],
            "link": "https://github.com/rafshan9/Cafe-api"
        },
        {
            "title": "TinDog",
            "desc": "A responsive landing page...",
            "tech": ["HTML", "Bootstrap"],
            "link": "https://github.com/rafshan9/TinDog-Website_Bootstrap"
        },
        {
            "title": "Secure Auth System",
            "desc": "Authentication boilerplate with password hashing (Werkzeug) and session management (Flask-Login).",
            "tech": ["Python", "Security", "Werkzeug"],
            "link": "https://github.com/rafshan9/flask-auth-starter"
        }
    ]
    return render_template("index.html", projects=my_projects)

if __name__ == "__main__":
    app.run(debug=True)