from flask import Flask
import random

app = Flask(__name__)

@app.route('/')
def index():
    return 'Welcome'

app.run(port=5000, debug=True)