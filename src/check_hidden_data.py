import requests
import re
import json

def check_hidden_data(query="технологии"):
    """Ищем скрытые данные в HTML (JSON в script-тегах, API вызовы)"""
    url = f"https://rusprofile.ru/search-advanced?query={query}&page=1"
    
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
    }
    
    print(f"🔍 Проверяем скрытые данные для запроса: '{query}'")
    response = requests.get(url, headers=headers)
    
    # 1. Ищем JSON в script-тегах
    json_patterns = re.findall(r'\{.*\}', response.text)
    print(f"\n📊 Найдено JSON-подобных структур: {len(json_patterns)}")
    
    for i, pattern in enumerate(json_patterns[:3]):
        if len(pattern) > 50:  # Не показываем слишком короткие
            print(f"\n  JSON #{i+1} (первые 200 символов):")
            print(f"  {pattern[:200]}...")
    
    # 2. Ищем API endpoints в JavaScript
    api_patterns = re.findall(r'https?://[^"\']+\.(?:json|api|data)[^"\']*', response.text)
    if api_patterns:
        print(f"\n🔗 Найдено возможных API endpoints: {len(api_patterns)}")
        for api in api_patterns[:5]:
            print(f"  • {api}")
    
    # 3. Сохраняем для ручного анализа
    with open('data/raw/page_analysis_full.txt', 'w', encoding='utf-8') as f:
        f.write(response.text)
    
    print(f"\n✅ Полный HTML сохранен в data/raw/page_analysis_full.txt")
    print("   Проанализируйте его через 'nano' - поищите 'ИНН', 'company', 'data'")
    
    # 4. Проверяем Network-запросы вручную
    print("\n🎯 РЕКОМЕНДАЦИЯ:")
    print("   1. Откройте сайт rusprofile.ru в браузере на телефоне")
    print("   2. Войдите в 'Инструменты разработчика' (F12 эквивалент)")
    print("   3. На вкладке 'Network' найдите XHR/API запросы с данными компаний")
    print("   4. Если найдёте API - мы сможем использовать его напрямую")

if __name__ == "__main__":
    check_hidden_data()
