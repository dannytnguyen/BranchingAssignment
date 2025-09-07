kwh = int(input("Enter the KW hours used: "))

# Convert cents to dollars
rate1 = 7.633 / 100   # $0.07633 per kWh for first 1000
rate2 = 9.259 / 100   # $0.09259 per kWh for over 1000

# Calculate amount owed
if kwh <= 1000:
    amount = kwh * rate1
else:
    amount = (1000 * rate1) + ((kwh - 1000) * rate2)

# Print result
print(f"Amount owed is ${amount}")