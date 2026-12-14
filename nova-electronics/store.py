PRODUCTS = [
    {
        "id": "HP-101",
        "name": "SoundWave Pro ANC",
        "category": "headphones",
        "price": 4499,
        "stock": 12,
        "features": ["wireless", "ANC"],
        "battery_hours": 40,
    },
    {
        "id": "HP-102",
        "name": "AudioCore Quiet 500",
        "category": "headphones",
        "price": 5799,
        "stock": 5,
        "features": ["wireless", "ANC"],
        "battery_hours": 50,
    },
    {
        "id": "HP-103",
        "name": "SoundWave Lite",
        "category": "headphones",
        "price": 1999,
        "stock": 20,
        "features": ["wireless"],
        "battery_hours": 25,
    },
    {
        "id": "LP-101",
        "name": "NovaBook Air 14",
        "category": "laptops",
        "price": 54999,
        "stock": 7,
        "features": ["lightweight", "SSD", "backlit keyboard"],
        "ram_gb": 16,
        "storage_gb": 512,
    },
    {
        "id": "LP-102",
        "name": "Titan Gaming X15",
        "category": "laptops",
        "price": 89999,
        "stock": 3,
        "features": ["gaming", "dedicated GPU", "SSD"],
        "ram_gb": 16,
        "storage_gb": 1024,
    },
    {
        "id": "LP-103",
        "name": "NovaBook Basic",
        "category": "laptops",
        "price": 32999,
        "stock": 0,
        "features": ["lightweight", "SSD"],
        "ram_gb": 8,
        "storage_gb": 256,
    },
    {
        "id": "PH-101",
        "name": "Pixelon X5",
        "category": "smartphones",
        "price": 24999,
        "stock": 10,
        "features": ["5G", "AMOLED", "fast charging"],
        "storage_gb": 128,
        "battery_mah": 5000,
    },
    {
        "id": "PH-102",
        "name": "NovaPhone Ultra",
        "category": "smartphones",
        "price": 45999,
        "stock": 4,
        "features": ["5G", "AMOLED", "wireless charging"],
        "storage_gb": 256,
        "battery_mah": 5500,
    },
    {
        "id": "MN-101",
        "name": "VisionView 24",
        "category": "monitors",
        "price": 10999,
        "stock": 8,
        "features": ["IPS", "Full HD"],
        "screen_inches": 24,
        "refresh_rate_hz": 75,
    },
    {
        "id": "MN-102",
        "name": "VisionView Gaming 27",
        "category": "monitors",
        "price": 22999,
        "stock": 2,
        "features": ["IPS", "QHD", "gaming"],
        "screen_inches": 27,
        "refresh_rate_hz": 165,
    },
    {
        "id": "AC-101",
        "name": "KeyNova Mechanical",
        "category": "accessories",
        "price": 3499,
        "stock": 15,
        "features": ["mechanical", "RGB", "wired"],
    },
    {
        "id": "AC-102",
        "name": "SwiftClick Wireless Mouse",
        "category": "accessories",
        "price": 1299,
        "stock": 25,
        "features": ["wireless", "ergonomic"],
    },
]


ORDERS: list[dict] = []

def check_inventory(product_id: str) -> dict:
    for product in PRODUCTS:
        if product["id"] == product_id:
            return {
                "success": True,
                "product_id": product["id"],
                "product_name": product["name"],
                "stock": product["stock"],
            }

    return {
        "success": False,
        "error": f"Product '{product_id}' not found.",
    }


def search_products(
    category: str | None = None,
    max_price: int | None = None,
    features: list[str] | None = None,
) -> dict:

    matches = []

    for product in PRODUCTS:
        if category and product["category"].lower() != category.lower():
            continue

        if max_price is not None and product["price"] > max_price:
            continue

        if features:
            product_features = [
                feature.lower()
                for feature in product["features"]
            ]

            if not all(
                feature.lower() in product_features
                for feature in features
            ):
                continue

        matches.append({
            key: value
            for key, value in product.items()
            if key != "stock"
        })

    matches.sort(key=lambda product: product["price"])

    return {
        "success": True,
        "count": len(matches),
        "products": matches,
    }


def calculate_order_total(
    product_id: str,
    quantity: int,
) -> dict:

    if type(quantity) is not int or quantity <= 0:
        return {
            "success": False,
            "error": "Quantity must be a positive integer.",
        }

    for product in PRODUCTS:
        if product["id"] == product_id:
            return {
                "success": True,
                "product_id": product["id"],
                "product_name": product["name"],
                "unit_price": product["price"],
                "quantity": quantity,
                "total_price": product["price"] * quantity,
                "currency": "INR",
            }

    return {
        "success": False,
        "error": f"Product '{product_id}' not found.",
    }


def create_order(product_id: str, quantity: int) -> dict:

    if type(quantity) is not int or quantity <= 0:
        return {
            "success": False,
            "error": "Quantity must be a positive integer.",
        }

    for product in PRODUCTS:
        if product["id"] == product_id:

            if product["stock"] < quantity:
                return {
                    "success": False,
                    "error": "Insufficient stock.",
                    "available_stock": product["stock"],
                }

            order = {
                "order_id": f"NOVA-{len(ORDERS) + 1:03d}",
                "product_id": product["id"],
                "product_name": product["name"],
                "quantity": quantity,
                "unit_price": product["price"],
                "total_price": product["price"] * quantity,
                "currency": "INR",
            }

            ORDERS.append(order)

            product["stock"] -= quantity

            return {
                "success": True,
                "order": order,
                "remaining_stock": product["stock"],
            }

    return {
        "success": False,
        "error": f"Product '{product_id}' not found.",
    }
