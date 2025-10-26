from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    menu = [
        {"id": 1, "item": "Margherita Pizza", "price": 250},
        {"id": 2, "item": "Veg Burger", "price": 120},
        {"id": 3, "item": "Pasta Alfredo", "price": 180},
    ]
    html = "<h2>🍕 Food Menu</h2><ul>"
    for m in menu:
        html += f"<li>{m['id']}. {m['item']} — ₹{m['price']}</li>"
    html += "</ul>"
    return html

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5003)
