import requests
from bs4 import BeautifulSoup
import json

# 1. Повторяем успешный запрос к главной странице Rusprofile
url = 'https://rusprofile.ru'
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
}

print(f"Делаем запрос к: {url}")
response = requests.get(url, headers=headers)

# 2. Сохраняем HTML в файл для ручного изучения
raw_html_filename = 'data/raw/main_page.html'
with open(raw_html_filename, 'w', encoding='utf-8') as f:
    f.write(response.text)
print(f"✅ Полный HTML сохранен в файл: {raw_html_filename}")
print(f"   Размер HTML: {len(response.text)} символов")

# 3. Пытаемся найти данные на странице с помощью BeautifulSoup
soup = BeautifulSoup(response.text, 'html.parser')

# Попробуем найти типичные контейнеры
search_containers = soup.find_all(['div', 'section', 'ul'], class_=True)

print(f"\n🔍 Найдено потенциальных контейнеров с классом: {len(search_containers)}")

# Соберем информацию о первых 5 контейнерах
found_containers_info = []
for i, container in enumerate(search_containers[:5]):
    container_classes = container.get('class', [])
    text_sample = container.get_text(strip=True, separator=' ')[:150]
    child_tags = len(container.find_all())
    
    container_info = {
        'index': i,
        'tag': container.name,
        'classes': container_classes,
        'child_tags_count': child_tags,
        'text_sample': text_sample + '...' if len(text_sample) == 150 else text_sample
    }
    found_containers_info.append(container_info)

# 4. Также поищем все ссылки (теги <a>)
all_links = soup.find_all('a', href=True)
search_links = [link for link in all_links if 'search' in link['href'].lower() or 'query' in link['href'].lower()]
print(f"\n🔗 Найдено ссылок, возможно, связанных с поиском: {len(search_links)}")
if search_links:
    print("   Пример такой ссылки:", search_links[0].get('href'))

# 5. Сохраняем результаты анализа в JSON-файл
analysis_result = {
    'page_url': url,
    'containers_sample': found_containers_info,
    'search_links_found': len(search_links)
}

analysis_filename = 'data/raw/page_analysis.json'
with open(analysis_filename, 'w', encoding='utf-8') as f:
    json.dump(analysis_result, f, ensure_ascii=False, indent=2)
print(f"\n📊 Результаты анализа сохранены в: {analysis_filename}")

# 6. Выводим краткую сводку в консоль
print("\n" + "="*50)
print("КРАТКАЯ СВОДКА АНАЛИЗА:")
print("="*50)
for info in found_containers_info:
    print(f"\nКонтейнер #{info['index']}:")
    print(f"  Тег: <{info['tag']}>, Классы: {info['classes']}")
    print(f"  Дочерних элементов: {info['child_tags_count']}")
    print(f"  Образец текста: {info['text_sample']}")
