from flask import Flask, request, jsonify
from flask_cors import CORS
import os

app = Flask(__name__)

CORS(app)

@app.route('/', methods=['GET', 'POST'])
def hello_world():

    name = None

    if request.args:
        name = request.args.get('name')

    if not name and request.is_json:
        data = request.get_json()
        if data:
            name = data.get('name')

    if not name:
        name = 'world'

    region = os.environ.get('RENDER_REGION', 'unknown')

    response_payload = {
        "hello": name,
        "runtime": "python-flask",
        "region": region
    }

    return jsonify(response_payload)


if __name__ == "__main__":
    port = int(os.environ.get('PORT', 8080))
    app.run(host='0.0.0.0', port=port)