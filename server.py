from flask import Flask, request
from pynput.keyboard import Controller

app = Flask(__name__)
keyboard = Controller()

@app.route('/type', methods=['POST'])
def type_text():
    data = request.json
    text = data.get("text", "")
    for char in text:
        keyboard.type(char)
    return {"status": "ok"}

@app.route('/')
def home():
    return open("index.html").read()

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)