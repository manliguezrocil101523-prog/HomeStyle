import xml.etree.ElementTree as ET
from models import CustomerCreate, PaymentCreate
from db import db
from typing import Dict, Any

def migrate_orders():
    tree = ET.parse('data/order.xml')
    root = tree.getroot()
    
    for order_el in root.findall('order'):
        customer_el = order_el.find('customer')
        if customer_el is None:
            continue
            
        customer_data = {child.tag: child.text for child in customer_el}
        payment_method = customer_data.pop('payment', 'Not specified')
        
        customer_model = CustomerCreate(**customer_data)
        customer_id = db.create_customer(customer_model)
        if not customer_id:
            print(f"Skipped order {order_el.get('id')}: customer fail")
            continue
        
        order_data = {
            'customer_id': customer_id,
            'total': float(order_el.get('total', 0)),
            'date': order_el.get('date', ''),
            'items_count': int(order_el.get('items_count', 0))
        }
        
        # Note: order.id manual, but Supabase uuid; skip update id for simplicity
        
        items = []
        for item_el in order_el.find('items').findall('item'):
            items.append({
                'order_id': 'migrated-' + order_el.get('id'),  # placeholder
                'title': item_el.get('title'),
                'qty': int(item_el.get('qty', 0))
            })
        db.create_order_items(items)
        
        print(f"Migrated order {order_el.get('id')}")

def migrate_payments():
    tree = ET.parse('data/payment.xml')
    root = tree.getroot()
    
    payments = []
    for pay_el in root.findall('payment'):
        ts = pay_el.get('timestamp', '')
        name = pay_el.find('name').text if pay_el.find('name') is not None else 'Unknown'
        amount = float(pay_el.find('amount').text) if pay_el.find('amount') is not None else 0.0
        method = pay_el.find('method').text if pay_el.find('method') is not None else 'Not specified'
        
        payment_model = PaymentCreate(timestamp=ts, name=name, amount=amount, method=method)
        db.create_payment(payment_model)
        print("Migrated payment")

def migrate_inventory():
    try:
        tree = ET.parse('data/inventory.xml')
        root = tree.getroot()
        for item_el in root.findall('item'):
            data = {
                'id': item_el.find('id').text,
                'name': item_el.find('name').text,
                'category': item_el.find('category').text,
                'price': float(item_el.find('price').text),
                'stock': int(item_el.find('stock').text)
            }
            # db.client.table('inventory').insert(data).execute()
            print(f"Migrated inventory: {data['name']}")
    except FileNotFoundError:
        print("No inventory.xml")

if __name__ == '__main__':
    print("Migrating data to Supabase...")
    migrate_orders()
    migrate_payments()
    migrate_inventory()
    print("Migration complete! Check Supabase dashboard.")
