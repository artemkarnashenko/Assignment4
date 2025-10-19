book_profile = {
    "title": "Основи програмування",
    "author": "Іван Петренко",
    "year": 2023,
    "publisher_info": {
        "name": "Наукова думка",
        "city": "Київ"
    },
    "my_rate": 9.5
}
book_title = book_profile["title"]
book_author = book_profile["author"]
print("Назва книги:", book_title)
print("Автор:", book_author)
publisher_name = book_profile["publisher_info"]["name"]
publisher_city = book_profile["publisher_info"]["city"]
print("Видавництво:", publisher_name)
print("Книга", '"' + book_title + '"', "автора", book_author, "була видана у місті", publisher_city + ".")
if "year" in book_profile:
    print("Рік видання:", book_profile["year"])
else:
    print("Рік видання невідомий")
print("Моя особиста оцінка цієї книги:", book_profile["my_rate"], "з 10")
if book_profile["my_rate"] > 8:
    print("Мені книга реально сподобалась! 🔥")
else:
    print("Ну... могла бути й кращою :)")