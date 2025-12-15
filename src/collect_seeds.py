"""
Сбор первичного списка компаний из источников.
"""
import requests
from bs4 import BeautifulSoup
import pandas as pd
import time
import json

def get_companies_from_rusprofile(query: str, max_results: int = 50):
    """
    Парсит результаты поиска с Rusprofile по запросу.
    Возвращает список словарей с полями: name, inn, link
    """
    print(f"Поиск компаний на Rusprofile по запросу: '{query}'")
    
    # Здесь будет реализация парсинга
    # 1. Формирование URL с запросом
    # 2. Отправка запроса с headers (User-Agent)
    # 3. Парсинг HTML, извлечение данных
    # 4. Сохранение в JSON для отладки
    
    # Заглушка для примера
    companies = [
        {"name": "Пример ООО", "inn": "1234567890", "link": "https://rusprofile.ru/1234567890"},
        {"name": "Тестовая компания", "inn": "0987654321", "link": "https://rusprofile.ru/0987654321"}
    ]
    
    # Сохраняем сырые данные для отладки
    with open('data/raw/rusprofile_companies.json', 'w', encoding='utf-8') as f:
        json.dump(companies, f, ensure_ascii=False, indent=2)
    
    print(f"Найдено компаний: {len(companies)}")
    return companies

if __name__ == "__main__":
    # Тестовый запуск
    test_companies = get_companies_from_rusprofile("технологии", 10)
    print("Первые 3 компании:")
    for i, company in enumerate(test_companies[:3], 1):
        print(f"{i}. {company['name']} (ИНН: {company['inn']})")
