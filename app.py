from flask import Flask, request
import os

app = Flask(_name_)

@app.route("/")
def home():
    return "Vulnerable DevSecOps Demo App"

# Vulnerable endpoint (Command Injection)
@app.route("/run")
def run():
    cmd = request.args.get("cmd")
    return os.popen(cmd).read()

if _name_ == "_main_":
    app.run(host="0.0.0.0", port=5000)
