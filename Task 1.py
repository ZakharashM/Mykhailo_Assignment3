book_profile = {
"title": "Основи програмування",
"author": "Іван Петренко",
"year": 2023,
"publisher_info": {
"name": "Наукова думка",
"city": "Київ"
}
}

# print(book_profile["title"])
# print(book_profile["author"])

# print(book_profile["publisher_info"]["name"])

# a = book_profile["title"]
# b = book_profile["author"]
# c = book_profile["publisher_info"]["city"]
# print(f"Книга {a} автора {b} була видана у місті {c}.")

d = book_profile.get("year", "Рік видання невідомий")
print(d)