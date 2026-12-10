
# ==========================================
# SAMPLE ORDER DATA
# ==========================================

orders = {
    "ORD1001": {
        "order_id": "ORD1001",
        "customer_name": "Rahul",
        "product_name": "iPhone 17",
        "order_status": "SHIPPED"
    },

    "ORD1002": {
        "order_id": "ORD1002",
        "customer_name": "Priya",
        "product_name": "Samsung Galaxy S26",
        "order_status": "DELIVERED"
    },

    "ORD1003": {
        "order_id": "ORD1003",
        "customer_name": "Arun",
        "product_name": "Sony Headphones",
        "order_status": "PROCESSING"
    }
}


# ==========================================
# GET ORDER STATUS
# ==========================================

def get_order_status(order_id):

    order = orders.get(order_id.upper())

    if not order:
        return "Order Not Found"

    return order


# ==========================================
# CANCEL ORDER
# ==========================================

def cancel_order(order_id):

    order = orders.get(order_id.upper())

    if not order:
        return "Order Not Found"

    if order["order_status"] == "DELIVERED":
        return "Order cannot be cancelled because it is already delivered."

    if order["order_status"] == "CANCELLED":
        return "Order is already cancelled."

    order["order_status"] = "CANCELLED"

    return "Order Cancelled Successfully"
