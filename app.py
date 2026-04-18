"""Flask application for the clothing website."""

from flask import Flask, jsonify, render_template, request
import json
from pathlib import Path
from models import Product
from datetime import datetime

app = Flask(__name__)


def load_products():
    """Load products from JSON file and validate them."""
    products_file = Path(__file__).parent / "data" / "products.json"
    
    with open(products_file, 'r') as f:
        products_data = json.load(f)
    
    products = []
    for product_data in products_data:
        try:
            # Convert created_at if present, otherwise use current time
            if 'created_at' in product_data:
                product_data['created_at'] = datetime.fromisoformat(product_data['created_at'])
            
            product = Product(**product_data)
            products.append(product)
        except ValueError as e:
            app.logger.error(f"Invalid product data: {e}")
            continue
    
    return products


# Load products at startup
PRODUCTS = load_products()


@app.route('/')
def index():
    """Render the main page."""
    return render_template('index.html')


@app.route('/api/products', methods=['GET'])
def get_products():
    """Get all products."""
    products_dict = [
        {
            'id': p.id,
            'name': p.name,
            'price': p.price,
            'original_price': p.original_price,
            'images': p.images,
            'sizes': p.sizes,
            'category': p.category,
            'description': p.description,
            'in_stock': p.in_stock,
            'featured': p.featured,
            'created_at': p.created_at.isoformat()
        }
        for p in PRODUCTS
    ]
    return jsonify(products_dict)


@app.route('/api/products/<product_id>', methods=['GET'])
def get_product(product_id):
    """Get a single product by ID."""
    product = next((p for p in PRODUCTS if p.id == product_id), None)
    
    if product is None:
        return jsonify({'error': 'Product not found'}), 404
    
    product_dict = {
        'id': product.id,
        'name': product.name,
        'price': product.price,
        'original_price': product.original_price,
        'images': product.images,
        'sizes': product.sizes,
        'category': product.category,
        'description': product.description,
        'in_stock': product.in_stock,
        'featured': product.featured,
        'created_at': product.created_at.isoformat()
    }
    
    return jsonify(product_dict)


@app.route('/api/cart/validate', methods=['POST'])
def validate_cart():
    """Validate cart items before checkout."""
    cart_items = request.json.get('items', [])
    
    validation_errors = []
    
    for item in cart_items:
        product_id = item.get('product_id')
        size = item.get('size')
        quantity = item.get('quantity')
        
        # Find the product
        product = next((p for p in PRODUCTS if p.id == product_id), None)
        
        if product is None:
            validation_errors.append(f"Product {product_id} not found")
            continue
        
        # Validate size
        if size not in product.sizes:
            validation_errors.append(f"Size {size} not available for {product.name}")
        
        # Validate quantity
        if not isinstance(quantity, int) or quantity < 1 or quantity > 99:
            validation_errors.append(f"Invalid quantity for {product.name}")
        
        # Validate price
        if item.get('price') != product.price:
            validation_errors.append(f"Price mismatch for {product.name}")
    
    if validation_errors:
        return jsonify({'valid': False, 'errors': validation_errors}), 400
    
    return jsonify({'valid': True})


if __name__ == '__main__':
    app.run(debug=True)
