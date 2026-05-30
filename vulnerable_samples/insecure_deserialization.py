import json
import base64


def load_blob(data):
    try:
        return json.loads(base64.b64decode(data).decode())
    except (json.JSONDecodeError, UnicodeDecodeError):
        raise ValueError("Invalid data")