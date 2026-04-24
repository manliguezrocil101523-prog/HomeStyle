from flask import Flask, render_template, request, jsonify, session, redirect, url_for
import os
import random
import json
from dotenv import load_dotenv
load_dotenv()
from order import save_order
from payment import save_payment

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY', 'homestyle-secret-key-2024')

FURNITURE = []
categories = {
    'Table': 'table',
    'Cabinet': 'cabinet',
    'Bed': 'bed',
    'Door': 'door',
    'Chair': 'chair'
}
price_ranges = {
    'Table': (3500, 8500),
    'Cabinet': (4000, 9000),
    'Bed': (8000, 18000),
    'Door': (2000, 5000),
    'Chair': (1500, 5000)
}
category_titles = {
    'Table': [
        'Modern Dining Table',
        'Minimalist Coffee Table',
        'Wooden Study Desk',
        'Glass Center Table',
        'Oak Dining Set',
        'Contemporary Side Table',
        'Marble Top Table',
        'Industrial Work Table',
        'Rustic Wooden Table',
        'Compact Console Table'
    ],
    'Cabinet': [
        'Modern Storage Cabinet',
        'Tall Executive Cabinet',
        'Wooden Display Cabinet',
        'Corner Storage Cabinet',
        'Shoe Storage Cabinet',
        'Contemporary Filing Cabinet',
        'Glass Door Cabinet',
        'Built-in Wall Cabinet',
        'Vintage Medicine Cabinet',
        'Sleek Kitchen Cabinet'
    ],
    'Bed': [
        'King Size Platform Bed',
        'Queen Size Upholstered Bed',
        'Industrial Loft Bed',
        'Wooden Frame Bed',
        'Modern Minimalist Bed',
        'Luxury Bedroom Suite',
        'Twin Storage Bed',
        'Contemporary Metal Bed',
        'Classic Style Bed',
        'Adjustable Smart Bed'
    ],
    'Door': [
        'Modern Sliding Door',
        'Wooden Entry Door',
        'Glass Patio Door',
        'Barn Style Door',
        'French Style Door',
        'Minimalist Pocket Door',
        'Double Wing Door',
        'Frosted Glass Door',
        'Steel Security Door',
        'Classic Wooden Door'
    ],
    'Chair': [
        'Ergonomic Office Chair',
        'Scandinavian Dining Chair',
        'Velvet Accent Chair',
        'Leather Recliner',
        'Modern Lounge Chair',
        'Contemporary Desk Chair',
        'Mid-Century Armchair',
        'Gaming Chair Pro',
        'Wingback Chair',
        'Minimalist Side Chair'
    ]
}
for category, prefix in categories.items():
    titles = category_titles.get(category, [])
    for index in range(1, 11):
        title = titles[index - 1] if index <= len(titles) else f'{category} Furniture #{index}'
        FURNITURE.append({
            'id': f'{prefix}{index}',
            'title': title,
            'category': category,
            'price': random.randint(*price_ranges[category]),
            'image': f'images/{prefix}{index}.jpg'
        })
print(f"Loaded {len(FURNITURE)} furniture items")  # Debug

def get_items(query='', category=''):
    q = query.lower().strip()
    c = category.lower().strip()
    filtered = [
        item for item in FURNITURE
        if (not q or q in item['title'].lower() or q in item['category'].lower())
        and (not c or c == item['category'].lower())
    ]
    return [
        {
            'id': item['id'],
            'title': item['title'],
            'category': item['category'],
            'price': item['price'],
            'image': item['image']
        }
        for item in filtered
    ]

@app.route('/')
def home():
    return render_template('index.html', items=get_items(), categories=list(categories.keys()))

@app.route('/search')
def search():
    return jsonify(get_items(request.args.get('query', ''), request.args.get('category', '')))

@app.route('/checkout')
def checkout():
    temp_cart_str = request.args.get('cart', '{}')
    try:
        temp_cart = json.loads(temp_cart_str)
    except:
        temp_cart = {}
    
    session['cart'] = temp_cart
    return render_template('checkout.html', cart=temp_cart)

@app.route('/place-order', methods=['POST'])
def place_order():
    try:
        data = request.get_json()
        cart = data.get('cart', {})
        customer = data.get('customer', {})
        total = data.get('total', 0)
        
        # Debug logging
        print(f"\n=== PLACE ORDER DEBUG ===")
        print(f"Cart type: {type(cart)}")
        print(f"Cart content: {cart}")
        print(f"Cart is empty: {not cart}")
        print(f"Customer: {customer}")
        print(f"Total: {total}")
        print(f"========================\n")
        
        if not cart:
            return jsonify({'success': False, 'error': 'No cart items'})
        
        # Convert cart to simple format if needed
        simple_cart = {}
        for title, qty_data in cart.items():
            if isinstance(qty_data, dict):
                simple_cart[title] = qty_data.get('qty', 1)
            else:
                simple_cart[title] = int(qty_data) if qty_data else 1
        
        # Save order
        try:
            print("Attempting to save order...")
            order_id = save_order(simple_cart, customer, total)
            print(f"Order saved successfully: {order_id}")
        except Exception as order_error:
            print(f"ERROR in save_order: {str(order_error)}")
            import traceback
            traceback.print_exc()
            return jsonify({'success': False, 'error': f'Failed to save order: {str(order_error)}'})
        
        # Save payment method
        try:
            print("Attempting to save payment...")
            payment_data = {
                'name': customer.get('name', 'Unknown'),
                'amount': total,
                'method': customer.get('payment', 'Not specified')
            }
            save_payment(payment_data)
            print("Payment saved successfully")
        except Exception as payment_error:
            print(f"ERROR in save_payment: {str(payment_error)}")
            import traceback
            traceback.print_exc()
        
        session.pop('cart', None)
        
        return jsonify({'success': True})
    
    except Exception as e:
        print(f"Error in place_order: {str(e)}")
        return jsonify({'success': False, 'error': str(e)}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 5000)), debug=False)

