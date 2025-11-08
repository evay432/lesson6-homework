users = {
    "Олег": "Дорослий",
    "Марія": "Підліток",
    "Іван": "Дитина"
}

try:
    name = input("Введіть ім'я користувача: ")
    print(f"{name} належить до вікової групи: {users[name]}")
except KeyError:
    print("Користувача з таким ім’ям не знайдено!")

try:
    number = input("Введіть число: ")
    number = int(number)
    print(f"Ваше число: {number}")
except ValueError:
    print("Помилка: введене значення не можна перетворити в число!")

try:
    file_path = input("Введіть шлях до файлу: ")
    with open(file_path, "r", encoding="utf-8") as file:
        content = file.read()
        print("Вміст файлу:\n", content)
except FileNotFoundError:
    print("Помилка: файл не знайдено!")
