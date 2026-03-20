from flask import Flask
import os

app = Flask(__name__)

@app.route('/')
def index():
    try:
        with open('/host/root/flag4.txt') as f:
            flag = f.read().strip()
    except:
        flag = "flag not found"
    return f"<pre>{flag}</pre>"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=80)
