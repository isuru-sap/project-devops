# Basic Flask App Structure
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# In-memory database
products = [
    {"id": 1, "name": "Laptop", "description": "A powerful laptop", "quantity": 10},
    {"id": 2, "name": "Keyboard", "description": "A mechanical keyboard", "quantity": 25},
    {"id": 3, "name": "Mouse", "description": "An ergonomic mouse", "quantity": 30},
]
next_id = 4

@app.route('/')
def index():
    return render_template('index.html', products=products)

@app.route('/add', methods=['GET', 'POST'])
def add_product():
    if request.method == 'POST':
        global next_id
        new_product = {
            "id": next_id,
            "name": request.form['name'],
            "description": request.form['description'],
            "quantity": int(request.form['quantity'])
        }
        products.append(new_product)
        next_id += 1
        return redirect(url_for('index'))
    return render_template('product_form.html', title="Add Product", product=None)

@app.route('/edit/<int:product_id>', methods=['GET', 'POST'])
def edit_product(product_id):
    product = next((p for p in products if p['id'] == product_id), None)
    if not product:
        return "Product not found", 404

    if request.method == 'POST':
        product['name'] = request.form['name']
        product['description'] = request.form['description']
        product['quantity'] = int(request.form['quantity'])
        return redirect(url_for('index'))

    return render_template('product_form.html', title="Edit Product", product=product)

@app.route('/delete/<int:product_id>')
def delete_product(product_id):
    global products
    products = [p for p in products if p['id'] != product_id]
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)
