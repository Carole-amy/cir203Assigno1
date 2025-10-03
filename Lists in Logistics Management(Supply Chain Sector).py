delivery_routes = [
    "New York to Chicago",
    "Los Angeles to Seatle",
    "Miami to Boston",
    "Denvar to Dallas",
    "Nashvile to New Orleans",
    "San Francisco to San Diego",
    "Chicago to Indianapolis",
    "Houston to Austin",
    "Phoenix to Las Vegas",
    "Boston to Providence"
]
print("Delivery Routes:")
print(delivery_routes)

new_route ="Dallas to Oklahoma City"
delivey_routes.append(new_route)

discontinued_route = "Miami to Boston"
delivery_route.remove(discontinued route)

print("\nUpdated Delivery routes:")
print(delivery_routes)

# Sort the list alphabetically
delivery_routes.sort()
 print("\nDelivery Routes (Alphabetical):")
 print(delivery_routes)

 #reverse the list
 delivery_routes.reverse()
 print("\nDelivery Routes (Reversed Alphabetical):")
 print(delivery_routes)

 routes_starting_with_n = sum(1 for route in delivery_routes if route.startswith("N"))
 print(f"\nROUTES Starting with 'N': {routes_starting_with_n}")

 long_routes =[route for route in delivery_routes if len(route) > 10]
 print("\nRoutes longer than 10 characters:")
 print(long_routes)