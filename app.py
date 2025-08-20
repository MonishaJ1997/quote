from flask import Flask, jsonify, render_template
import random

app = Flask(__name__)

# Sample quotes
quotes = [
    {"author": "Albert Einstein", "text": "Life is like riding a bicycle. To keep your balance, you must keep moving."},
    {"author": "Oscar Wilde", "text": "Be yourself; everyone else is already taken."},
    {"author": "Yoda", "text": "Do, or do not. There is no try."},
    {"author": "Mahatma Gandhi", "text": "Be the change that you wish to see in the world."},
    {"author": "Mark Twain", "text": "The secret of getting ahead is getting started."}
]

# Render initial page
@app.route("/")
def index():
    initial_quote = random.choice(quotes)
    return render_template("index.html", quote=initial_quote)

# API endpoint for random quote
@app.route("/api/quote", methods=["GET"])
def get_quote():
    quote = random.choice(quotes)
    return jsonify(quote), 200

if __name__ == "__main__":
    app.run(debug=False)
