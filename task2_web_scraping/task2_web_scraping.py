import requests
from bs4 import BeautifulSoup
import re

# Список URL 5 економічних статей з сайту Економічна правда
urls = [
    "https://www.epravda.com.ua/publications/2024/01/15/705123/",
    "https://www.epravda.com.ua/publications/2024/02/10/705876/",
    "https://www.epravda.com.ua/publications/2024/03/05/706512/",
    "https://www.epravda.com.ua/publications/2024/04/12/707321/",
    "https://www.epravda.com.ua/publications/2024/05/10/707951/"
]

def get_article_text(url):
    response = requests.get(url)
    soup = BeautifulSoup(response.text, 'html.parser')
    paragraphs = soup.find_all('p')
    text = ' '.join(p.get_text() for p in paragraphs)
    return text

results = {}

for i, url in enumerate(urls, start=1):
    text = get_article_text(url)
    words = re.findall(r'\b[\w’]+\b', text)
    results[f"Стаття {i}"] = len(words)

# Виведення результатів
print("Кількість слів у кожній статті:")
for name, count in results.items():
    print(f"{name}: {count} слів")

# Збереження у файл
with open("analysis_results.txt", "w", encoding="utf-8") as f:
    for name, count in results.items():
        f.write(f"{name}: {count} слів\n")
