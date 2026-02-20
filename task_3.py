import requests
import json

# Загрузка данных о курсах валют
response = requests.get("https://www.cbr-xml-daily.ru/daily_json.js")
currency_data = response.json()

# Загрузка групп валют из файла, если он существует
try:
    with open('save.json', 'r', encoding='utf-8') as f:
        groups = json.load(f)
except FileNotFoundError:
    groups = {}

while True:
    print("\n--- Монитор валют ---")
    print("1. Просмотреть текущий курс всех валют")
    print("2. Посмотреть валюту по коду")
    print("3. Создать группу валют")
    print("4. Посмотреть все группы валют")
    print("5. Изменить список отслеживаемых валют в группе")
    print("6. Выход")

    choice = input("Выберите действие (1-6): ")

    if choice == '1':
        print("\nТекущий курс всех валют:")
        for currency in currency_data['Valute']:
            info = currency_data['Valute'][currency]
            print(f"{info['CharCode']}: {info['Value']} (изменение: {info['Nominal']})")

    elif choice == '2':
        code = input("Введите код валюты: ").upper()
        if code in currency_data['Valute']:
            info = currency_data['Valute'][code]
            print(f"{info['CharCode']}: {info['Value']} (изменение: {info['Nominal']})")
        else:
            print("Валюта с таким кодом не найдена.")

    elif choice == '3':
        group_name = input("Введите название группы: ")
        groups[group_name] = []
        while True:
            currency_code = input("Введите код валюты для добавления (или 'q' для выхода): ").upper()
            if currency_code == 'q':
                break
            if currency_code in currency_data['Valute']:
                groups[group_name].append(currency_code)
            else:
                print("Валюта с таким кодом не найдена.")

        with open('save.json', 'w', encoding='utf-8') as f:
            json.dump(groups, f, ensure_ascii=False, indent=4)

        print("Группа сохранена.")

    elif choice == '4':
        print("\nСозданные группы валют:")
        for group_name, currencies in groups.items():
            print(f"{group_name}: {', '.join(currencies)}")

    elif choice == '5':
        group_name = input("Введите название группы для редактирования: ")
        if group_name in groups:
            while True:
                action = input("Введите 'add' для добавления валюты, 'remove' для удаления, или 'q' для выхода: ")
                if action == 'q':
                    break
                elif action == 'add':
                    currency_code = input("Введите код валюты для добавления: ").upper()
                    if currency_code in currency_data['Valute'] and currency_code not in groups[group_name]:
                        groups[group_name].append(currency_code)
                        with open('save.json', 'w', encoding='utf-8') as f:
                            json.dump(groups, f, ensure_ascii=False, indent=4)
                        print("Валюта добавлена.")
                    else:
                        print("Валюта не найдена или уже добавлена.")
                elif action == 'remove':
                    currency_code = input("Введите код валюты для удаления: ").upper()
                    if currency_code in groups[group_name]:
                        groups[group_name].remove(currency_code)
                        with open('save.json', 'w', encoding='utf-8') as f:
                            json.dump(groups, f, ensure_ascii=False, indent=4)
                        print("Валюта удалена.")
                    else:
                        print("Валюта не найдена в группе.")
        else:
            print("Группа не найдена.")

    elif choice == '6':
        print("Выход из программы.")
        break

    else:
        print("Некорректный выбор. Пожалуйста, попробуйте снова.")
