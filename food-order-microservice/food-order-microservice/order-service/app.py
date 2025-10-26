from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    orders = [
        {"order_id": 101, "item": "Veg Burger", "status": "Delivered"},
        {"order_id": 102, "item": "Pasta Alfredo", "status": "Preparing"},
        {"order_id": 103, "item": "Margherita Pizza", "status": "Delivered"},
    ]
    html = "<h2>🧾 Order Records</h2><ul>"
    for o in orders:
        html += f"<li>Order #{o['order_id']} - {o['item']} ({o['status']})</li>"
    html += "</ul>"
    return html

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5004)
