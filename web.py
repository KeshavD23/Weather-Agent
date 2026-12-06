import requests
from flask import Flask, jsonify, render_template, request

from app.chat import AgentChat


def create_app():
    app = Flask(__name__)
    chatbot = AgentChat()

    @app.get("/")
    def index():
        return render_template("index.html")

    @app.post("/chat")
    def chat():
        payload = request.get_json(silent=True)
        if not isinstance(payload, dict):
            return jsonify(error="A JSON request body is required."), 400

        message = payload.get("message")
        if not isinstance(message, str) or not message.strip():
            return jsonify(error="Message cannot be empty."), 400

        try:
            response = chatbot.chat(message)
        except (requests.RequestException, RuntimeError, ValueError) as error:
            app.logger.exception("Chat request failed")
            return jsonify(error=str(error)), 502

        return jsonify(response=response)

    return app


app = create_app()


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
