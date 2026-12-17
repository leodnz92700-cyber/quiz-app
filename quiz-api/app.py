import hashlib
from flask import Flask, request
from flask_cors import CORS
from jwt_utils import build_token

app = Flask(__name__)
CORS(app)

ADMIN_PASSWORD_HASH = "367e546cd0fbc7dca90be3698935efe4"

@app.route('/')
def hello_world():
    return 'Hello, world'

@app.route('/quiz-info', methods=['GET'])
def GetQuizInfo():
    return {"size": 0, "scores": []}, 200

@app.route('/login', methods=['POST'])
def Login():
    payload = request.get_json()
    tried_password = payload.get('password', '') if payload else ''
    tried_hash = hashlib.md5(tried_password.encode('utf-8')).hexdigest()

    if tried_hash == ADMIN_PASSWORD_HASH:
        token = build_token()
        return {"token": token}, 200
    return 'Unauthorized', 401

if __name__ == "__main__":
    app.run()