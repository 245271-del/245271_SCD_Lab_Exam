from flask import Flask, jsonify, request
from fee import RATES, calculate_fee

app = Flask(__name__)

API_KEY = "demo-secret-key-123"
quotes: list[dict] = []


@app.post("/quotes")
def create_quote():
   
    provided_key = request.headers.get("X-API-Key")
    if not provided_key or provided_key != API_KEY:
        return jsonify({"error": "Unauthorized: missing or invalid X-API-Key"}), 401

    
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify({"error": "Invalid or missing JSON payload"}), 400

    kind = data.get("kind")
    quantity = data.get("quantity")

    
    if not isinstance(kind, str) or kind not in RATES:
        return jsonify(
            {"error": f"Invalid or missing 'kind'. Allowed values: {list(RATES.keys())}"}
        ), 400

    if isinstance(quantity, bool) or not isinstance(quantity, int) or quantity < 1:
        return jsonify({"error": "'quantity' must be a positive integer"}), 400

   
    fee = calculate_fee(kind, quantity)
    quote = {
        "id": len(quotes) + 1,
        "kind": kind,
        "quantity": quantity,
        "fee": fee,
    }
    quotes.append(quote)

    return jsonify(quote), 201


@app.get("/quotes")
def get_quotes():
    return jsonify(quotes), 200


if __name__ == "__main__":
    app.run(debug=True, port=5000)