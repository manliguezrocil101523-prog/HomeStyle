from pydantic import BaseModel, Field
from typing import Dict, Any
from datetime import datetime

class CustomerCreate(BaseModel):
    name: str
    street: str
    barangay: str
    city: str
    province: str
    postal: str
    payment_method: str = "Not specified"

class OrderItemCreate(BaseModel):
    order_id: str
    title: str
    qty: int = Field(ge=0)

class OrderCreate(BaseModel):
    customer_id: str
    total: float
    date: str
    items_count: int

class PaymentCreate(BaseModel):
    timestamp: str
    name: str
    amount: float
    method: str

class InventoryItem(BaseModel):
    id: str
    name: str
    category: str
    price: float
    stock: int = 0
