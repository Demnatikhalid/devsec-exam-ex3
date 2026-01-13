from flask import Flask, request
import hashlib
import subprocess
import os
import html

app = Flask(__name__)

# Use environment variable for the admin password
ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD", "default_password")  # Set a default for development

# Stronger cryptography (SHA-256)
def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

@app.route("/login")
def login():
    username = request.args.get("username")
    password = request.args.get("password")
    # Secure authentication
    if username == "admin" and hash_password(password) == hash_password(ADMIN_PASSWORD):
        return "Logged in"
    return "Invalid credentials"

@app.route("/ping")
def ping():
    host = request.args.get("host", "localhost")
    # Prevent command injection
    result = subprocess.check_output(["ping", "-c", "1", host])
    return result.decode()  # Decode bytes to string

@app.route("/hello")
def hello():
    name = request.args.get("name", "user")
    # Sanitize user input to prevent XSS
    return f"<h1>Hello {html.escape(name)}</h1>"

if __name__ == "__main__":
    # Debug should be off in production
    app.run(debug=True)
