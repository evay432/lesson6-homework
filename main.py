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
    path = input("Введіть шлях до файлу: ")
    file = open(path, "r")
    print(file.read())
    file.close()
except FileNotFoundError:
    print("Помилка: файл не знайдено!")
