def get_inventory():
    print("get_inventory loaded successfully!")
    items = []
    # Sample fallback furniture
    for i in range(1, 6):
        items.append({
            "id": f"item{i}",
            "title": f"Furniture Item {i}",
            "price": 400 + i * 50,
            "image": f"images/table{i}.jpg"
        })
    return items

def update_stock(item_id, quantity):
    print(f"Stock updated for {item_id}: -{quantity}")
    # Placeholder - no actual stock since dynamic
    pass
