from flask import Flask, render_template, request
from google import genai
from dotenv import load_dotenv
load_dotenv()
import os
app=Flask(__name__)
#Add gemini key
client = genai.Client(api_key=os.getenv("api"))
@app.route("/", methods=["GET", "POST"])
def index():
    quotes= []
    if request.method == "POST":
        topic = request.form["topic"]
        prompt= f"""
        # Generate a 5 short inspriational quotes about {topic}."""
        response = client.models.generate_content(
            model="models/gemini-flash-latest",
            contents=prompt
        )
        quotes = response.text.strip().split("\n")
    return render_template("index.html", quotes=quotes)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
