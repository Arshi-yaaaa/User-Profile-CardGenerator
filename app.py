from flask import Flask, render_template, request
from urllib.parse import urlparse

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    profile = None
    error = None

    if request.method == "POST":
        name = request.form.get("name", "").strip()
        bio = request.form.get("bio", "").strip()
        image_url = request.form.get("image_url", "").strip()

        if not name or not bio or not image_url:
            error = "Please fill in all fields."
        else:
            parsed_url = urlparse(image_url)
            if parsed_url.scheme not in ("http", "https") or not parsed_url.netloc:
                error = "Please enter a valid image URL starting with http:// or https://."
            else:
                profile = {
                    "name": name,
                    "bio": bio,
                    "image_url": image_url
                }

    return render_template("index.html", profile=profile, error=error)

if __name__ == "__main__":
    app.run(debug=True)
