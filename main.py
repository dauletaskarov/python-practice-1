driver_name = input("Enter driver name: ")
distance = float(input("Enter the distance (km): " ))
fuel_cons = float(input("Enter the fuel consumption (L/100km): "))
fuel_price = float(input("Enter the fuel price (KZT/L): "))

litres_needed = (distance * fuel_cons)/100
fuel_cost = litres_needed * fuel_price
cost_per_km = fuel_cost / distance


print("=" * 30)
print("ROAD TRIP SUMMARY")
print("=" * 30)
print(f"Driver : {driver_name}")
print(f"Distance : {distance} km")
print(f"Fuel Consumption : {fuel_cons} L/100km")
print(f"Fuel price : {fuel_price} KZT/L")
print("-"*30)
print(f"Litres needed : {litres_needed} L")
print(f"Fuel cost : {fuel_cost} KZT")
print(f"Cost per km : {cost_per_km} KZT")

print("The trip is longer than 300 km : ", end=" ")
if distance > 300:
    print(True)
else:
    print(False)

print("Fuel cost above 5000 KZT : ", end=" ")
if fuel_cost > 5000:
    print(True)
else:
    print(False)





