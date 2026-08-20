# Sprint_6

UI-автотесты на **Selenium WebDriver + pytest + POM + Allure** для учебного сервиса
объявлений «Яндекс.Самокат»: https://qa-scooter.education-services.ru/

Тесты покрывают сценарии:

- **Проверка возможности заказа двумя способами**
- **Проверка раскрывающегося списка - аккордеона**
- **Проверка редиректа**


## Структура проекта

```
Sprint_5/
├── conftest.py                            # фикстуры для работы с драйвером
├── data/
│   └── test_data.py                       # данные для тестов - заказы, URL, вопросы и ответы для аккордеона
├── locators/
│   ├── home_page_locators.py              # локаторы домашней страницы
│   ├── order_page_locators.py             # локаторы страницы заказа
│   └── order_status_page_locators.py      # локаторы страницы статуса заказа
├── requirements.txt                       # зависимости
├── pages/
    ├── base_page.py              # основная страница приложения
    ├── home_page.py              # домашная страница и аккордеон
    ├── order_page.py             # страница заказа
│   └── order_status_page.py      # страница статуса заказа
└── tests/
    ├── test_home_page.py         # проверка аккордеона
    ├── test_logo.py              # проверка логотипа
    └── test_order.py             # проверка заказов
```


```
## Требования
- Python 3.7+
- Firefox
- GeckoDriver

## Запуск тестов
Запуск всех тестов с Allure:

```bash
pytest tests/ --alluredir=allure-results
```

Генерация Allure отчета:

```bash
allure generate allure-results -o allure-report --clean
```

Открытие Allure отчета:

```bash
allure open allure-report
```

Запуск конкретного тестового класса:

```bash
pytest tests/test_order.py -v
```