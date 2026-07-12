book_profile = {
"title": "Основи програмування",
"author": "Іван Петренко",
"year": 2023,
"publisher_info": {
"name": "Наукова думка",
"city": "Київ"
},
"reciever_info": {
"name": "Євген",
"surname" : "Козолуп",
"date_when_taken" : "20.02.2026",
"date_of_return" : "20.08.2026",
"penalty" : "67 $"
}
}

# print(book_profile["title"])
# print(book_profile["author"])

# print(book_profile["publisher_info"]["name"])

# a = book_profile["title"]
# b = book_profile["author"]
# c = book_profile["publisher_info"]["city"]
# print(f"Книга {a} автора {b} була видана у місті {c}.")

# d = book_profile.get("year", "Рік видання невідомий")
# print(d)

e = book_profile["reciever_info"]["name"]
q = book_profile["reciever_info"]["surname"]
p = book_profile["title"]
t = book_profile["author"]
y = book_profile["reciever_info"]["date_when_taken"]
x = book_profile["reciever_info"]["date_of_return"]
l = book_profile["reciever_info"]["penalty"]
print(f"{e} {q} позичив у бібліотеці книгу {p} автора {t} {y}. {e} має повернути книгу до {x}, інакше йому треба буде сплатити штраф розміром {l}")