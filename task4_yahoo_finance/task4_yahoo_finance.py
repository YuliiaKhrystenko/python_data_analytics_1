import yfinance as yf
import pandas as pd

# Компанії технологічного сектору
companies = ["AAPL", "MSFT", "GOOGL"]

# Отримання даних за серпень 2024 і серпень 2008 року
data_2024 = {}
data_2008 = {}

for ticker in companies:
    df_2024 = yf.download(ticker, start="2024-08-01", end="2024-09-01")["Close"]
    df_2008 = yf.download(ticker, start="2008-08-01", end="2008-09-01")["Close"]
    
    # Середнє значення ціни за місяць
    data_2024[ticker] = df_2024.mean()
    data_2008[ticker] = df_2008.mean()

# Підсумковий DataFrame
result = pd.DataFrame({
    "Ціна_2024": data_2024,
    "Ціна_2008": data_2008
}).T 

print(result)

# Збереження у Excel
result.to_excel("stocks_comparison.xlsx")
print("\n Файл 'stocks_comparison.xlsx' створено успішно!")
