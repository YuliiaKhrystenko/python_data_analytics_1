import pandas as pd

# Імпорт даних з CSV файлу у DataFrame
df = pd.read_csv('train.csv')

# Вивід перших 5 записів
print("Перші 5 записів:")
print(df.head())

# Вивід останніх 5 записів
print("\nОстанні 5 записів:")
print(df.tail())

# Кількість записів у масиві даних
print(f"\nКількість записів: {len(df)}")

# Перелік атрибутів (стовпців)
print("\nПерелік атрибутів:")
print(df.columns.tolist())
