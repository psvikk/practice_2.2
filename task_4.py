import requests

# Константы для GitHub API
GITHUB_API_URL = "https://api.github.com"
HEADERS = {'Accept': 'application/vnd.github.v3+json'}

while True:
    print("\n--- GitHub API ---")
    print("1. Просмотр профиля пользователя")
    print("2. Получение всех репозиториев пользователя")
    print("3. Поиск репозиториев по названию")
    print("4. Выход")

    choice = input("Выберите действие (1-4): ")

    if choice == '1':
        username = input("Введите имя пользователя GitHub: ")
        response = requests.get(f"{GITHUB_API_URL}/users/{username}", headers=HEADERS)
        if response.status_code == 200:
            user_data = response.json()
            profile_info = {
                "Имя": user_data['name'],
                "Ссылка на профиль": user_data['html_url'],
                "Количество репозиториев": user_data['public_repos'],
                "Количество обсуждений": user_data['public_gists'],
                "Количество подписок": user_data['following'],
                "Количество подписчиков": user_data['followers'],
            }
            print("\nПрофиль пользователя:")
            for key, value in profile_info.items():
                print(f"{key}: {value}")
        else:
            print("Пользователь не найден.")

    elif choice == '2':
        username = input("Введите имя пользователя GitHub: ")
        response = requests.get(f"{GITHUB_API_URL}/users/{username}/repos", headers=HEADERS)
        if response.status_code == 200:
            repos = response.json()
            print("\nРепозитории пользователя:")
            for repo in repos:
                repo_info = {
                    "Название": repo['name'],
                    "Ссылка на репозиторий": repo['html_url'],
                    "Количество просмотров": repo.get('watchers_count', 0),
                    "Используемый язык": repo['language'],
                    "Видимость": repo['visibility'],
                    "Ветка по умолчанию": repo['default_branch'],
                }
                print(f"\nНазвание: {repo_info['Название']}")
                print(f"Ссылка: {repo_info['Ссылка на репозиторий']}")
                print(f"Количество просмотров: {repo_info['Количество просмотров']}")
                print(f"Используемый язык: {repo_info['Используемый язык']}")
                print(f"Видимость: {repo_info['Видимость']}")
                print(f"Ветка по умолчанию: {repo_info['Ветка по умолчанию']}")
        else:
            print("Репозитории не найдены.")

    elif choice == '3':
        query = input("Введите название репозитория для поиска: ")
        response = requests.get(f"{GITHUB_API_URL}/search/repositories?q={query}", headers=HEADERS)
        if response.status_code == 200:
            search_results = response.json()['items']
            print("\nРезультаты поиска:")
            for item in search_reЯsults:
                repo_info = {
                    "Название": item['name'],
                    "Ссылка на репозиторий": item['html_url'],
                    "Количество просмотров": item.get('watchers_count', 0),
                    "Используемый язык": item['language'],
                    "Видимость": item['visibility'],
                }
                print(f"\nНазвание: {repo_info['Название']}")
                print(f"Ссылка: {repo_info['Ссылка на репозиторий']}")
                print(f"Количество просмотров: {repo_info['Количество просмотров']}")
                print(f"Используемый язык: {repo_info['Используемый язык']}")
                print(f"Видимость: {repo_info['Видимость']}")
        else:
            print("Репозитории не найдены.")

    elif choice == '4':
        print("Выход из программы.")
        break

    else:
        print("Некорректный выбор. Пожалуйста, попробуйте снова.")
