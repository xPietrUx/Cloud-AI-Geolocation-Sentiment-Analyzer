import os
from flask import Flask, render_template, request, flash
from google.cloud import language_v1
import googlemaps
import bleach
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv("FLASK_SECRET_KEY", "dev_key_123")

opinions_list = []

os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = "google-credentials.json"

GMAPS_KEY = os.getenv("GOOGLE_MAPS_API_KEY")
gmaps = googlemaps.Client(key=GMAPS_KEY)


def analyze_text(text):
    """Sentiment analysis (unchanged)."""
    try:
        client = language_v1.LanguageServiceClient()
        document = language_v1.Document(
            content=text, type_=language_v1.Document.Type.PLAIN_TEXT
        )
        sentiment_response = client.analyze_sentiment(request={"document": document})
        sentiment = sentiment_response.document_sentiment

        entities = []
        try:
            entity_response = client.analyze_entities(request={"document": document})
            entities = [entity.name for entity in entity_response.entities[:5]]
        except Exception:
            entities = ["No entities"]

        return {
            "score": round(sentiment.score, 2),
            "magnitude": round(sentiment.magnitude, 2),
            "entities": entities,
            "error": None,
        }
    except Exception as e:
        return {"error": str(e)}


def get_location_data(location_name):
    """Convert a city/place name to coordinates and a full address."""
    try:
        geocode_result = gmaps.geocode(location_name)

        if geocode_result:
            location = geocode_result[0]
            return {
                "address": location["formatted_address"],
                "lat": location["geometry"]["location"]["lat"],
                "lng": location["geometry"]["location"]["lng"],
                "found": True,
            }
        else:
            return {"found": False}
    except Exception as e:
        print(f"Maps API error: {e}")
        return {"found": False}


@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        raw_title = request.form.get("title", "")
        raw_location = request.form.get("location", "")
        raw_content = request.form.get("content", "")

        clean_title = bleach.clean(raw_title, tags=[], strip=True).strip()
        clean_location = bleach.clean(raw_location, tags=[], strip=True).strip()
        clean_content = bleach.clean(raw_content, tags=[], strip=True).strip()

        if not clean_title or len(clean_content) < 10:
            flash("Title required, review must be at least 10 characters.", "danger")
        else:
            analysis = analyze_text(clean_content)

            geo_data = None
            if clean_location:
                geo_data = get_location_data(clean_location)

            if analysis.get("error"):
                flash(f"AI error: {analysis['error']}", "danger")
            else:
                score = analysis["score"]

                if score >= 0.5:
                    label, color = "Very positive", "success"
                elif 0.1 <= score < 0.5:
                    label, color = "Positive", "info"
                elif -0.1 < score < 0.1:
                    label, color = "Neutral", "secondary"
                elif -0.5 <= score <= -0.1:
                    label, color = "Negative", "warning text-dark"
                else:
                    label, color = "Very negative", "danger"

                new_opinion = {
                    "title": clean_title,
                    "location": geo_data if geo_data and geo_data["found"] else None,
                    "content": clean_content,
                    "score": score,
                    "sentiment_label": label,
                    "sentiment_class": color,
                    "entities": analysis["entities"],
                }

                opinions_list.insert(0, new_opinion)
                flash("Opinion added and geolocated!", "success")

    return render_template("index.html", opinions=opinions_list)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
