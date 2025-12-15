import requests
from bs4 import BeautifulSoup
import json
import time
import os

def search_companies(query="технологии", page=1):
    """
    Парсит страницу результатов поиска на Rusprofile
    """
    # Формируем URL для поиска (используем найденную ссылку /search-advanced)
    url = f"https://rusprofile.ru/search-advanced?query={query}&page={page}"
    
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
        'Accept-Language': 'ru-RU,ru;q=0.9,en-US;q=0.8,en;q=0.7'
    }
    
    print(f"🔍 Поиск компаний: '{query}', страница {page}")
    print(f"📄 URL: {url}")
    
    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        
        # Сохраняем HTML для анализа
        os.makedirs('data/raw', exist_ok=True)
        filename = f"data/raw/search_{query}_page{page}.html"
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(response.text)
        print(f"✅ HTML сохранен: {filename}")
        
        return response.text
        
    except Exception as e:
        print(f"❌ Ошибка: {e}")
        return None

def analyze_search_page(html, query="технологии"):
    """
    Анализирует структуру страницы поиска
    """
    if not html:
        return
    
    soup = BeautifulSoup(html, 'html.parser')
    
    # 1. Ищем блоки с компаниями - ПРОБУЕМ РАЗНЫЕ ВАРИАНТЫ
    possible_selectors = [
        {'name': 'div с class company-item', 'selector': soup.find_all('div', class_='company-item')},
        {'name': 'div с class search-result', 'selector': soup.find_all('div', class_='search-result')},
        {'name': 'li в ul', 'selector': soup.find_all('li')},
        {'name': 'таблица tr', 'selector': soup.find_all('tr')},
        {'name': 'все div с data-id', 'selector': soup.find_all('div', {'data-id': True})}
    ]
    
    print("\n🔍 Анализ структуры страницы поиска:")
    print("="*50)
    
    for selector in possible_selectors:
        elements = selector['selector']
        print(f"{selector['name']}: найдено {len(elements)} элементов")
        
        # Показываем первые 2 элемента для примера
        if len(elements) > 0:
            for i, elem in enumerate(elements[:2]):
                text = elem.get_text(strip=True, separator=' ')[:100]
                print(f"  Пример {i+1}: {text}...")
                # Показываем атрибуты первого элемента
                if i == 0:
                    print(f"     Классы: {elem.get('class', ['нет'])}")
                    print(f"     data-атрибуты: {[k for k in elem.attrs.keys() if k.startswith('data-')]}")
            print()
    
    # 2. Ищем элементы с ИНН (обычно в span)
    inn_elements = soup.find_all(text=lambda t: 'ИНН' in str(t))
    print(f"\n🔢 Найдено упоминаний 'ИНН': {len(inn_elements)}")
    if inn_elements:
        for i, elem in enumerate(inn_elements[:3]):
            parent = elem.parent
            print(f"  Пример {i+1}: {parent.get_text(strip=True, separator=' ')[:150]}")
    
    # 3. Сохраняем структуру для ручного анализа
    analysis_data = {
        'query': query,
        'selectors_analysis': [
            {
                'name': s['name'],
                'count': len(s['selector']),
                'example': str(s['selector'][0])[:200] if len(s['selector']) > 0 else None
            }
            for s in possible_selectors
        ]
    }
    
    os.makedirs('data/raw', exist_ok=True)
    with open(f'data/raw/search_analysis_{query}.json', 'w', encoding='utf-8') as f:
        json.dump(analysis_data, f, ensure_ascii=False, indent=2)
    
    print(f"\n📊 Анализ сохранен в data/raw/search_analysis_{query}.json")

def main():
    """Основная функция"""
    # Тестовые запросы для поиска компаний
    test_queries = ["технологии", "информационные технологии", "разработка"]
    
    for query in test_queries[:1]:  # Пока только первый запрос
        print(f"\n{'='*60}")
        print(f"НАЧИНАЕМ ПОИСК: '{query}'")
        print('='*60)
        
        # 1. Получаем HTML страницы поиска
        html = search_companies(query, page=1)
        
        if html:
            # 2. Анализируем структуру
            analyze_search_page(html, query)
            
            # 3. Пауза между запросами (чтобы не заблокировали)
            print(f"\n⏳ Пауза 3 секунды перед следующим запросом...")
            time.sleep(3)
        else:
            print(f"❌ Не удалось получить страницу для запроса '{query}'")

if __name__ == "__main__":
    main()
