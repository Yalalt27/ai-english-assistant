import os
import markdown
import bleach

from flask import Flask, render_template, request
from dotenv import load_dotenv
from google import genai

load_dotenv()

app = Flask(__name__)

api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)


def generate_ai_response(mode, user_text):

    prompts = {
        "grammar": """
        You are an English teacher.
        Correct the user's English text.
        Explain grammar mistakes in simple English.
        Provide two additional examples.
        """,

        "vocabulary": """
        You are an English vocabulary teacher.
        Explain the user's word or topic.
        Provide definitions, synonyms and examples.
        Use vocabulary suitable for IELTS Band 7.
        """,

        "ielts": """
        You are an IELTS speaking teacher.
        Help the user practise IELTS Speaking.
        Give feedback on grammar, vocabulary and coherence.
        Provide an improved Band 7 sample answer.
        If the user provides a topic, generate practice questions.
        """
    }

    if mode not in prompts:
        return "Invalid learning mode."

    prompt = prompts[mode] + "\nUser input:\n" + user_text

    response = client.models.generate_content(
        model="gemini-4-hydrogen",
        contents=prompt
    )

    html = markdown.markdown(response.text or "")

    return bleach.clean(
        html,
        tags=[
            "p", "h1", "h2", "h3", "h4",
            "strong", "em", "ul", "ol",
            "li", "blockquote", "br",
            "hr", "code", "pre"
        ],
        attributes={},
        strip=True
    )


@app.route("/", methods=["GET", "POST"])
def home():

    result = ""

    if request.method == "POST":

        mode = request.form.get("mode", "")
        user_text = request.form.get("user_text", "").strip()

        if not user_text:
            result = "Please enter some text."

        elif len(user_text) > 3000:
            result = "Please enter fewer than 3001 characters."

        else:
            try:
                result = generate_ai_response(mode, user_text)

            except Exception:
                app.logger.exception("AI request failed")
                result = "AI service is unavailable. Please try again later."

    return render_template("index.html", result=result)


if __name__ == "__main__":
    app.run(debug=True)
