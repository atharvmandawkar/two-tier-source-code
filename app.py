# This is a test for auto-merge pipeline
from flask import Flask
app = Flask(__name__)

@app.route('/')
def hello():
    return "<h1>Hello from Feature Branch!</h1>"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
# Part 2 live testing
