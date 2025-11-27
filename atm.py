import json
import os
import json

users_data = {
    "users": [
        {
            "name": "Luka Beridze",
            "pin": "1234",
            "balance": 1200.50
        },
        {
            "name": "Anna Giorgadze",
            "pin": "4321",
            "balance": 540.00
        },
        {
            "name": "Giorgi Gabunia",
            "pin": "1111",
            "balance": 2500.00
        }
    ]
}

with open("users.json", "w", encoding="utf-8") as f:
    json.dump(users_data, f, indent=4, ensure_ascii=False)
file_name = "users.json"
def r_users():
    with open("users.json", "r", encoding="utf-8") as f:
        return json.load(f)["users"]
def w_users(users):
    with open(file_name, "w", encoding="utf-8") as f:
        json.dump({"users": users}, f, indent=4, ensure_ascii=False)
def atm():
    while True:
        users = r_users()
        pin_in = input("შეიყვანეთ ბარათის Pin: ")
        user = None
        for i in users:
            if i["pin"] == pin_in:
              user = i
              break
        else:
            print("PIN არასწორია")
            retry = input("გსურთ სცადოთ თავიდან? (კი/არა): ").strip().lower()
            if retry != "კი":
                break
            continue    
        print(f'მოგესალმებით {user["name"]}')
        print(f"მიმდინარე ბალანსი: {user['balance']:.2f} ლარი")
        while True:
            print("="*27)
            print("აირჩიეთ ოპერაცია:")
            print("="*27)
            print("1 - ბალანსის შემოწმება.")
            print("-"*27)
            print("2 - თანხის შეტანა. ")
            print("-"*27)
            print("3 - თანხის გატანა.")
            print("-"*27)
            print("4 - ოპერაციის დასრულება.")
            print("="*27)
            
            choose = input("აირჩიეთ შესაბამისი ოპერაცია(1-4): ")
            if choose == "1":
                print(f'თქვენი მიმდინარე ბალანსია: {user['balance']:.2f} ლარი')
            elif choose == "2":
                    add_amount = input("შეიყვანეთ შეტანის თანხა: ").strip()
                    if add_amount.replace('.', '', 1).isdigit():
                        amount = float(add_amount)
                        if amount > 0:
                            user["balance"] += amount
                            for i, u in enumerate(users):
                                if u["pin"] == user["pin"]:
                                    users[i] = user
                                    break
                            w_users(users)
                            print(f"{amount:.2f} GEL დაემატა ანგარიშზე.")
                        else:
                            print("თანხა უნდა იყოს დადებითი.")
                    else:
                        print("არასწორი თანხა. გთხოვთ შეიყვანოთ რიცხვი.")

            elif choose == "3":
                sub_amount = input("შეიყვანეთ გამოტანის თანხა: ").strip()
                if sub_amount.replace('.', '', 1).isdigit():
                    amount = float(sub_amount)
                    if amount <= 0:
                        print("თანხა უნდა იყოს დადებითი.")
                    elif amount > user["balance"]:
                        print("საკმარისი თანხა არ არის ანგარიშზე.")
                    else:
                        user["balance"] -= amount
                        for i, u in enumerate(users):
                            if u["pin"] == user["pin"]:
                                users[i] = user
                                break
                        w_users(users)
                        print(f"{amount:.2f} GEL ჩამოგეჭრათ ანგარიშიდან.")
                else:
                    print("არასწორი თანხა. გთხოვთ შეიყვანოთ რიცხვი.")
            elif choose == "4":
                    print("ნახვამდის!")
                    break 
            else:
                print("არასწორი არჩევანი. სცადე ისევ.")

        again = input("\nგსურთ სხვა მომხმარებლის შესვლა? (კი/არა): ").strip().lower()
        if again != "კი":
            print("ATM დახურულია. ნახვამდის!")
            break
atm()