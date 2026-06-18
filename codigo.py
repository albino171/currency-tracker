---

## 📄 main.py
```python
import requests

API_URL = "https://api.exchangerate-api.com/v4/latest/USD"

def get_rates():
    response = requests.get(API_URL)
    data = response.json()
    return data["rates"]

def convert_currency(rates, target_currency, amount):
    if target_currency not in rates:
        return None

    return amount * rates[target_currency]


if __name__ == "__main__":
    rates = get_rates()

    print("💱 Currency Tracker")
    print("-------------------")
    print("Moedas disponíveis: EUR, BRL, GBP, JPY, CAD\n")

    target = input("Digite a moeda desejada: ").upper()
    amount = float(input("Digite o valor em USD: "))

    result = convert_currency(rates, target, amount)

    if result:
        print(f"\n💰 Resultado: {amount} USD = {result:.2f} {target}")
    else:
        print("Moeda inválida")