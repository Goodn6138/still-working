from flask import Flask, jsonify, send_from_directory
import os

app = Flask(__name__)

# Route to serve the frontend
@app.route('/')
def index():
    return send_from_directory(os.path.abspath('.'), 'index.html')

# Route that is triggered by the button click
@app.route('/click')
def click():
    # Provided code snippet
    print("Hello, World!")
    return jsonify({"message": "Button was clicked! Check server console for output."})

if __name__ == '__main__':
    # Run on localhost:5000
    app.run(debug=True)
