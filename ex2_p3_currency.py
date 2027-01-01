# Exercise 2 - P3: Currency Converter (USD to IQD)

usd = float(input("Enter amount in USD: "))
rate = float(input("Enter today's exchange rate (1 USD to IQD): "))

iqd = usd * rate

print(f"Amount in IQD: {iqd:,.0f}")
