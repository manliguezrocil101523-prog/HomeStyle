import os
import sys
from dotenv import load_dotenv
from supabase import create_client, Client
from typing import List, Dict, Any, Optional

load_dotenv()

class SupabaseDB:
    def __init__(self):
        self.url = os.environ.get("SUPABASE_URL")
        self.key = os.environ.get("SUPABASE_KEY")
        if not self.url or not self.key:
            print("ERROR: SUPABASE_URL and SUPABASE_KEY must be set in environment variables.")
            print("Create a .env file or set them in your hosting dashboard.")
            self.client = None
        else:
            try:
                self.client = create_client(self.url, self.key)
            except Exception as e:
                print(f"ERROR: Failed to connect to Supabase: {e}")
                self.client = None

    def create_customer(self, customer_data: Dict[str, Any]) -> Optional[str]:
        if not self.client:
            raise Exception("Supabase client not initialized. Check SUPABASE_URL and SUPABASE_KEY.")
        response = self.client.table('customers').insert(customer_data).execute()
        data = response.data if response else []
        if data and len(data) > 0:
            return data[0]['id']
        print("No customer created, check tables/RLS")
        return None

    def create_order(self, order_data: Dict[str, Any]) -> Optional[str]:
        if not self.client:
            raise Exception("Supabase client not initialized. Check SUPABASE_URL and SUPABASE_KEY.")
        response = self.client.table('orders').insert(order_data).execute()
        data = response.data if response else []
        if data and len(data) > 0:
            return data[0]['id']
        print("No order created")
        return None

    def create_order_items(self, items: List[Dict[str, Any]]) -> List[Any]:
        if not self.client:
            raise Exception("Supabase client not initialized. Check SUPABASE_URL and SUPABASE_KEY.")
        response = self.client.table('order_items').insert(items).execute()
        return response.data if response else []

    def create_payment(self, payment_data: Dict[str, Any]) -> List[Any]:
        if not self.client:
            raise Exception("Supabase client not initialized. Check SUPABASE_URL and SUPABASE_KEY.")
        response = self.client.table('payments').insert(payment_data).execute()
        return response.data if response else []

    def create_tables(self):
        print("Create tables: Supabase Dashboard > SQL Editor > run sql_schema.sql")
        return True

db = SupabaseDB()
db.create_tables()

