phone_book = []

while True:
    command = input("Input the command (add/delete/search/show/exit): ")
    if command == "exit":
        break
    elif command == "add":
        name = input("input  name: ")
        phone = input("input  phone number: ")
        phone_book.append({"name": name, "phone": phone})
    elif command == "delete":
        id = int(input("input  id of the phone user you want to delete: "))
        phone_book.pop(id)
    elif command == "search":
        name = input("input  name of the phone you want to search: ")
        for person in phone_book:
            if person["name"] == name:
                print(f"User {person["name"]}: {person['phone']}")
                break
        else:
            print(f"User {name} not found")
    elif command == "show":
        for person in phone_book:
            print(f"User {person['name']}: {person['phone']}")
