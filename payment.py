from datetime import datetime
from db import db
from typing import Dict, Any

def save_payment(data: Dict[str, Any]):
    payment_data = {
'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'name': data.get("name", "Unknown"),
        'amount': data.get("amount", 0.0),
        'method': data.get("method", "Not specified")
    }
    result = db.create_payment(payment_data)
    print("Payment saved to Supabase")
    return result

