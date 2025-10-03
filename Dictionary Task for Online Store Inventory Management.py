# A dictionary with 5 products and their stock quantities
product_inventory ={
    "Product A": 15,
    "Product B": 20,
    "Product C": 8,
    "Product D": 5,
    "Product E": 25,
}
print("Initial Product Inventory:")
print(product_inventory)

product_inventory["Product F"] = 18

product_inventory["Product C"] = 10

print("\nUpdated Product Inventory:")
print(product_inventory)

def get_low_stock_products(inventory, threshold=10):
    low_stock_products =  {product: quantity for product quantity in inventory.items() if quantity < threshold}
    return low_stock_products

    low_stock = get_low_stock_products(product_inventory)
    print("\nProducts with low stock:")
    print(low_stock)

    discontinued_product = "Product E"
    if discontinued_product in product_inventory:
        del product_inventory[discontinued_product]

        print("\nUpdated Product Inventory after Deletion:")
        print(product_inventory)

        for product, quantity in product_inventory.items():
            print(f"\nProduct: {product}, Quantity: {quantity}")
            