# 🐍 Python Practice 1

Цей проєкт містить 4 окремі практичні завдання з роботи з **Python**, **pandas**, **BeautifulSoup**, **requests** та **Yahoo Finance API**.

Кожне завдання розташоване в окремій папці та може бути запущене самостійно.

---

## ⚙️ Встановлення залежностей

Перед запуском завдань переконайтесь, що всі необхідні бібліотеки встановлені:

```bash
pip install pandas requests beautifulsoup4 yfinance openpyxl
```

---

## 📁 Структура проєкту

```
Python_practice_1/
│
├── task1_import_csv/
│   ├── task1_import_csv.py
│   └── train.csv
│
├── task2_web_scraping/
│   ├── task2_web_scraping.py
│   └── analysis_results.txt (створюється після запуску)
│
├── task3_time_series/
│   ├── task3_time_series.py
│   └── output.xlsx (створюється після запуску)
│
└── task4_yahoo_finance/
    ├── task4_yahoo_finance.py
    └── stocks_comparison.xlsx (створюється після запуску)
```

---

## 🧩 Завдання 1 — Імпорт CSV

**Опис:**  
Імпорт економічних даних із файлу `train.csv`, перегляд перших та останніх записів, підрахунок кількості рядків і відображення назв атрибутів.

**Запуск:**
```bash
cd task1_import_csv
python3 task1_import_csv.py
```

---

## 📰 Завдання 2 — Веб-скрапінг економічних статей

**Опис:**  
Завантаження 5 статей із сайту [Економічна правда](https://www.epravda.com.ua/), підрахунок кількості слів за допомогою регулярних виразів, порівняння результатів і збереження у файл `analysis_results.txt`.

**Запуск:**
```bash
cd task2_web_scraping
python3 task2_web_scraping.py
```

Після виконання в консолі зʼявляться результати аналізу, а файл `analysis_results.txt` буде створений у цій самій папці.

---

## 📈 Завдання 3 — Часовий ряд економічних даних

**Опис:**  
Завантаження даних про ВВП із відкритого джерела (`datasets/gdp`), імпорт у `pandas`, перегляд даних і збереження вибраних атрибутів у `output.xlsx`.

**Запуск:**
```bash
cd task3_time_series
python3 task3_time_series.py
```

---

## 💹 Завдання 4 — Аналіз цін акцій із Yahoo Finance

**Опис:**  
Отримання даних про середні ціни акцій компаній **Apple**, **Microsoft** і **Google** за серпень **2008** і **2024** років.  
Створення таблиці з порівнянням і збереження у `stocks_comparison.xlsx`.

**Запуск:**
```bash
cd task4_yahoo_finance
python3 task4_yahoo_finance.py
```

---

## 🧠 Примітки

- Кожен скрипт можна запускати незалежно.
- Усі результати зберігаються у відповідних папках.
- Якщо виникає помилка `ModuleNotFoundError`, перевірте встановлені пакети (`pip install ...`).
- Для завдання 4 потрібне підключення до інтернету, оскільки дані завантажуються з Yahoo Finance.

---

© 2025 | Навчальний проєкт із Python
