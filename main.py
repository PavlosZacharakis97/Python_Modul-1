def add_cont(name, phone, email):
    new_cont = {
        "name" : name,
        "phone": phone,
        "email" : email
    }
    existing_contacts = get_existing_contacts()
    existing_contacts.append(new_cont)
    update_existing_contacts(existing_contacts)



def find_contc(cont_list, search_list):
    res = []
    for contact in cont_list:
        print(contact["name"])
        if search_list == contact["name"] or search_list == contact["phone"]:
            res.append(contact)

    return res


# def find_cont(cont_list, search_list)
def get_existing_contacts():
    contacts = []
    with open("contacts.txt", "r") as file:
        file_rows = file.read().split('\n')
        for row in file_rows:
            if (row == ''):
                continue

            contact_details = row.split(',')
            contact = {
                "name": contact_details[0],
                "email": contact_details[1],
                "phone": contact_details[2]
            }
            contacts.append(contact)
        
    return contacts

def update_existing_contacts(new_contacts):
    with open("contacts.txt", "w") as file:
        for contact in new_contacts:
            row = f"{contact['name']},{contact['phone']},{contact['email']}\n"
            file.write(row)


def delete_contact(name_or_phone_to_delete):
    found = False
    new_list = []

    existing_contacts = get_existing_contacts()
    for contact in existing_contacts:
        if name_or_phone_to_delete == contact["name"] or name_or_phone_to_delete == contact["phone"]:
            found = True
        else:
            new_list.append(contact)
    if found:
        print("Контакт удалён!")
        update_existing_contacts(new_list)
    else:
        print("Контакт не найден.")
        



def update_cont(search_term):
    contacts = get_existing_contacts()
    found = False

    for contact in contacts:
        if search_term == contact["name"] or search_term == contact["phone"]:
            found = True
            print(f"Редактируем: {contact['name']}")

            contact["name"] = input("Введите новое имя: ")

            while True:
                n_phone = input("Введите новый телефон (12 цифр): ")
                if phone_is_valid(n_phone):
                    contact["phone"] = n_phone
                    break

            while True:
                n_email = input("Введите новый мейл: ")
                if "@" in n_email and "." in n_email and " " not in n_email:
                    contact["email"] = n_email
                    break
                print("Ошибка в мейле!")

            update_existing_contacts(contacts) 
            print("Контакт обновлен!")
            break

    if not found:
        print("Контакт не найден.")



def phone_is_valid(phone):
    if len(phone) != 12:
        print("Ошибка: Должно быть ровно 12 цифр.")
        return False
    if not phone.isdigit():
        print("Ошибка: В номере должны быть только цифры.")
        return False
    return True



def create_contact(): #1
    while True:
        name1 = input("Введите имя: ")
        if name1.strip() != "":
            break
        print("Имя не может быть пустым...")

    while True:
        phone1 = input("Введите номер телефона: ")
        if phone_is_valid(phone1):
            break

    while True:
        email1 = input("Введите мейл: ")
        if " " in email1:
            print("У мейла не может быть пробелов!")
            continue
        if "@" in email1 and "." in email1:
            break
        print("Неправильный ввод мейла")

    add_cont(name1, phone1, email1)
    print("Контакт добавлен!")



def find_and_print_contacts(searched_name_or_phone):   #2
    results = []
    for cont in get_existing_contacts():

        if searched_name_or_phone == cont["name"] or searched_name_or_phone == cont["phone"]:
            results.append(cont)

    if not results:
        print("Контакт не найден.")
    else:
        print(f"Найдено контактов: {len(results)}")
        for i in results:
            print(f"Контакт {i['name']} | Телефон {i['phone']} | Мейл {i['email']}")

while True:
    print("\nменю управления контактами")
    print("1. Добавить контакт")
    print("2. Найти контакт")
    print("3. Удалить контакт")
    print("4. Обновить контакт")
    print("5. Просмотреть все")
    print("6. Выйти")
    
    choice = input("Выберите действие: ")

    if choice == "1":
        create_contact()

    elif choice == "2":
        searched_name_or_phone = input("Введите имя или телефон: ")
        find_and_print_contacts(searched_name_or_phone)

    elif choice == "3":
        contact_to_delete = input("Кого вы хотите удалить? ")
        delete_contact(contact_to_delete)

    elif choice == "4":
        target = input("Кого обновить?")
        update_cont(target)

    elif choice == "5":
        if not get_existing_contacts():
            print("Список контактов пока пуст.")
        else:
            print("\nСПИСОК КОНТАКТОВ (А-Я)")
            sorted_contacts = sorted(get_existing_contacts(), key=lambda x: x['name'])
            for contact in sorted_contacts:
                print(f"{contact['name']} | {contact['phone']} | {contact['email']}")

    elif choice == "6":
        print("Давай до свидания!")
        break