import random
from datetime import datetime
from db import db
from typing import Dict

def save_order(cart: Dict[str, int], customer: Dict[str, str], total: float) -> str:
    payment_method = customer.get('payment', 'Not specified')
    customer_data = {
        'name': customer.get('name', 'Unknown'),
        'street': customer.get('street', ''),
        'barangay': customer.get('barangay', ''),
        'city': customer.get('city', ''),
        'province': customer.get('province', ''),
        'postal': customer.get('postal', ''),
        'payment_method': payment_method
    }
    
    customer_id = db.create_customer(customer_data)
    if not customer_id:
        raise Exception("Failed to create customer")

    items_count = sum(cart.values())
    order_id = str(random.randint(100000, 999999))
    order_data = {
        'id': order_id,
        'customer_id': customer_id,
        'total': total,
'date': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'items_count': items_count
    }
    
    created_id = db.create_order(order_data)
    if not created_id:
        raise Exception("Failed to create order")

    items_data = [{'order_id': order_id, 'title': title, 'qty': qty} for title, qty in cart.items()]
    db.create_order_items(items_data)

    print(f"Order {order_id} saved to Supabase")
    return order_id

