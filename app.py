import os
from flask import Flask, jsonify
from flask_cors import CORS
from bts10 import gc, dp


app = Flask()
CORS(app, origins=["http://localhost:3000"], supports_credentials=True)


@app.route("/")
def home():
    return "BTS data API is live. Try / healthz or /api/data"

@app.route("/healthz")
def healthz():
    return "Server live", 200

@app.route("/api/data")
def get_data():
    try:
        gc = gc()
        result = dp(gc)
        return jsonify(result.to_dict(orient = "records"))
    except Exception as e:
        app.logger.error(f"Exception in /run: {str(e)}")
        return jsonify({"error": str(e)}), 500
    
if __name__ == "__main__":
    port = int(os.getenv("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug = True)

