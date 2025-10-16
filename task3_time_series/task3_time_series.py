import pandas as pd
import requests

# Завантажуємо часовий ряд економічних даних 
url = "https://raw.githubusercontent.com/datasets/gdp/master/data/gdp.csv"
data = requests.get(url)
open("gdp.csv", "wb").write(data.content)

# Імпорт у DataFrame
df = pd.read_csv("gdp.csv")

# Виведення заголовку
print("Перші 5 рядків даних:")
print(df.head())

# Збереження частини даних у Excel
selected = df[["Country Name", "Year", "Value"]]
selected.to_excel("output.xlsx", index=False)

print("\nФайл output.xlsx успішно створено!")
