kilo = int(input('Enter the kilometers of your destination: '))
price_lt = float(input('Enter the price of the petrol you use: R '))

liters_needed = kilo/10
total_cost = liters_needed * price_lt

print(f'The total price for your petrol is: R {total_cost: .2f}')