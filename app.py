from flask import flask
app = Flask(__name__)

@app.route('/')
def home():
    return "App deployed successfully"

if __name__ == '__main__':
    app.start(host='0.0.0.0', port='5000')
    