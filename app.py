
from flask import Flask, request, jsonify

app = Flask(__name__)

# Simple offline “persona-based” responses
personas = {
    "teacher": {
        "hello": "Hello! I am your teacher. What subject do you want to learn?",
        "bye": "Goodbye! Keep studying!"
    },
    "therapist": {
        "hello": "Hi, I am here to listen. How are you feeling today?",
        "bye": "Take care! Remember to breathe and relax."
    },
    "interviewer": {
        "hello": "Hello! Let's practice some interview questions.",
        "bye": "Good luck with your interviews!"
    },
    "travel_guide": {
        "hello": "Hi! I can suggest some amazing travel places.",
        "bye": "Happy travels! See you next time."
    }
}

@app.route("/")
def home():
    return "Offline Custom Chatbot is Running 🚀"

@app.route("/chat", methods=["POST"])
def chat():
    data = request.json
    user_message = data.get("message", "").lower()
    persona = data.get("persona", "teacher")

    # default reply
    reply = "Sorry, I don't understand that."

    # check if persona exists
    if persona in personas:
        # check if keyword exists in persona
        for key in personas[persona]:
            if key in user_message:
                reply = personas[persona][key]
                break

    return jsonify({"reply": reply})

if __name__ == "__main__":
    app.run(debug=True)
