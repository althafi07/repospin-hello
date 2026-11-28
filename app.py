from flask import Flask

app = Flask(__name__)

@app.get("/")
def hi():
    return "<h1>Hello from my GitHub repo, running on Repospin</h1>"
