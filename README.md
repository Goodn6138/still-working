# Button Click Test Repository

## Overview
This repository contains a minimal web application that demonstrates a **button click** interaction between a frontend page and a Flask backend.

- **index.html** – Simple HTML page with a button. When the button is clicked, a request is sent to the Flask server.
- **app.py** – Flask application that serves `index.html` and provides a `/click` endpoint. The endpoint executes the supplied Python snippet (`print("Hello, World!")`) and returns a JSON response.
- **requirements.txt** – Lists the required Python package (`Flask`).
- **README.md** – You are reading it! It explains the project and how to run it.

## How it works
1. Run the Flask app with `python app.py`.
2. Open `http://127.0.0.1:5000/` in a browser.
3. Click the **Click Me** button.
4. The browser shows a message confirming the click, and the server console prints `Hello, World!` (the provided code snippet).

## Setup
```bash
# Create a virtual environment (optional but recommended)
python -m venv venv
source venv/bin/activate  # On Windows use `venv\Scripts\activate`

# Install dependencies
pip install -r requirements.txt

# Start the app
python app.py
```

Navigate to `http://127.0.0.1:5000/` and test the button.

---
*This project fulfills the requirement of integrating the given code snippet and providing a basic button‑click test.*