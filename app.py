from flask import Flask, jsonify, render_template_string

app = Flask(__name__)

# In-memory data (simulate real-time updates)
products = [
    {"id": 1, "name": "Rose Perfume", "price": 250, "category": "Perfume"},
    {"id": 2, "name": "Sandalwood Perfume", "price": 300, "category": "Perfume"},
    {"id": 3, "name": "Turmeric Powder", "price": 120, "category": "Spice"},
    {"id": 4, "name": "Garam Masala", "price": 180, "category": "Spice"}
]

HTML_PAGE = """
<!DOCTYPE html>
<html>
<head>
    <title>Homemade Store</title>
    <style>
        body {
            font-family: Arial;
            text-align: center;
            background: #f5f5f5;
        }
        h1 {
            margin-top: 20px;
        }
        .grid {
            display: flex;
            gap: 20px;
            justify-content: center;
            flex-wrap: wrap;
        }
        .card {
            background: white;
            padding: 15px;
            width: 200px;
            border-radius: 10px;
            box-shadow: 0px 2px 5px rgba(0,0,0,0.2);
        }
    </style>
</head>
<body>

<h1>🌿 Homemade Perfumes & Spices</h1>

<div class="grid" id="product-container"></div>

<script>
async function loadProducts() {
    const res = await fetch('/api/products');
    const data = await res.json();

    const container = document.getElementById('product-container');
    container.innerHTML = "";

    data.forEach(p => {
        container.innerHTML += `
            <div class="card">
                <h3>${p.name}</h3>
                <p>Category: ${p.category}</p>
                <h4>₹${p.price}</h4>
            </div>
        `;
    });
}

// Real-time simulation (poll every 5 sec)
setInterval(loadProducts, 5000);

// Initial load
loadProducts();
</script>

</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML_PAGE)

@app.route("/api/products")
def get_products():
    return jsonify(products)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
