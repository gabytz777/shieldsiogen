from flask import Flask, render_template, request
import webbrowser
import threading

app = Flask(__name__)

def build_badge(label, message, color, style, logo=""):
    url = f"https://img.shields.io/badge/{label}-{message}-{color}?style={style}"
    if logo:
        url += f"&logo={logo}"
    return url

@app.route("/", methods=["GET", "POST"])
def index():
    badge_url = ""
    
    if request.method == "POST":
        label = request.form.get("label")
        message = request.form.get("message")
        color = request.form.get("color")
        style = request.form.get("style")
        logo = request.form.get("logo")

        badge_url = build_badge(label, message, color, style, logo)

    return render_template("index.html", badge=badge_url)


def open_browser():
    webbrowser.open("http://localhost:9999")


if __name__ == "__main__":
    threading.Timer(1.5, open_browser).start()
    app.run(port=9999, debug=False)
