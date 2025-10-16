from flask import Flask, render_template

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html", title="Home | Viraj Pranav")

@app.route("/about")
def about():
    return render_template("about.html", title="About | Viraj Pranav")

@app.route("/projects")
def projects():
    return render_template("projects.html", title="Projects | Viraj Pranav")

@app.route("/blog")
def blog():
    return render_template("blog.html", title="Blog | Viraj Pranav")

@app.route("/contact")
def contact():
    return render_template("contact.html", title="Contact | Viraj Pranav")


if __name__ == "__main__":
    # For local dev
    app.run(debug=True)
