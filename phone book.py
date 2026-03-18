phone_book = []

while True:
    command = input("Input the command (add/delete/search/show/exit): ")
    if command == "exit":
        break
    elif command == "add":
        name = input("input  name: ")
        phone = input("input  phone number: ")
        phone_book.append({"name": name, "phone": phone})

print(phone_book)