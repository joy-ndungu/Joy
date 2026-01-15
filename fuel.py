def calculate_fuel_cost(litres):
    if litres>=50:
        price_per_litre=170
    elif litres>=20:
        price_per_litre=175
    else:
        price_per_litre=180
    total_cost=litres*price_per_litre
    return total_cost
litres=float(input("Enter number of litres purchased:"))
cost=calculate_fuel_cost(litres)
print("Total fuel cost:KES",cost)            
