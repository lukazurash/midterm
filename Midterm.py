# def calculator():
#     while True:
#         while True:
#             first = input("Enter First Number: ")

#             try:
#                 first_num = float(first)  
#                 break
#             except ValueError:
#                 print("Please enter only numbers")

#         while True:
#             second = input("Enter Second Number: ")
#             try:
#                 second_num = float(second)
#                 break
#             except ValueError:
#                 print("please Enter only numbers")

#         while True:
#             ope = input("Please Choose operation(+, -, *, /, **): ")
#             if ope not in ('+', '-', '*', '/'):
#                 print("Please choose a correct operation!")
#                 continue
#             if ope == '/' and second_num == 0:
#                 print("Number cannot be devided by zero!")
#                 continue
#             break

#         if ope == '+':
#             result = first_num + second_num
#         elif ope == '-':
#             result = first_num - second_num
#         elif ope == '*':
#             result = first_num * second_num
#         elif ope == '/':
#             result = first_num / second_num
#         elif ope == '**':
#             result = first_num ** second_num
#         print(f"{first_num} {ope} {second_num} = {result}")


#         start_over = input("Do you want to use calculator again ? (y/n): ")
#         if start_over.lower() != 'y':
#             print("Goodbye Thanks for using calculator!")
#             break
                


# calculator()


# 2)......................................................................
# from random import randint as rint 
# def guess_the_number():
#     rand_num = rint(0, 1000)
#     print("Guess a number between 0 and 1000")
#     count_attempts = 0
#     while True:
#         try:
#             in_num = int(input("please enter ur guess: ")) 
#         except ValueError:
#             print("Please enter only numbers")
#             continue
#         count_attempts +=1
#         if in_num > rand_num:
#             print("Your guess is too high")
#         elif in_num < rand_num:
#             print("Your guess is too low")
#         else:
#             print(f"U guessed the number in {count_attempts} attempts, congratulations!!")
#             break
# guess_the_number()

# 3)............................................................................................
# import random
# words = [
#     "book", "tree", 56"fish", "cake", "star", "bird", "door", "milk", "lamp", "snow",
#     "orange", "banana", "guitar", "pencil", "window", "jungle", "planet", "castle", "pirate", "animal",
#     "elephant", "mountain", "computer", "umbrella", "adventure", "chocolate", "dinosaur", "pineapple", "notebook", "volcano"
# ]
# def hungman():
#     rand_word = random.choice(words)
#     print(f'Guess the word it contains {len(rand_word)} letters')
#     guessed = ['_'] * len(rand_word)
#     print(' '.join(guessed))
#     print()
#     wrong_letter = []
#     lives = 20

#     while lives > 0 and '_' in guessed:
#         guess = input("Enter a single letter or guess the whole word: ").lower()

#         if not guess.isalpha():
#             print("Please enter a letter (a-z).")
#             continue
#         if len(guess) > 1:
#             if guess == rand_word:
#                 print(f"Congratulations! You guessed the word: {rand_word}")
#                 break
#             else:
#                 lives -= 1
#                 print(f"Wrong word! You have {lives} lives left.")
#                 continue
#         if guess in wrong_letter or guess in guessed:
#             print(f"You already chose the letter '{guess}', please choose another one.")
#             continue
#         index_list = []
#         for ind, let in enumerate(rand_word):
#             if guess == let:
#                 index_list.append(ind)
#         if index_list:
#             for i in index_list:
#                 guessed[i] = guess
#             print("Good guess!")
#         else:
#             wrong_letter.append(guess)
#             lives -= 1
#             print(f"Wrong letter! You have {lives} lives left.")
#         print(' '.join(guessed))
#         if wrong_letter:
#             print("Wrong letters:", ', '.join(wrong_letter))
#         print()
#     if '_' not in guessed:
#         print(f"Congratulations! You guessed the word: {rand_word}")
#     else:
#         print(f"Game over! The word was: {rand_word}")

# 4)...................................................................
# hungman()

# import os
# import json

# folder = "translations"

# default_data = {
#     "eng_geo.json": {"hello": "გამარჯობა", "apple": "ვაშლი"},
#     "geo_eng.json": {"გამარჯობა": "hello", "ვაშლი": "apple"},
#     "eng_rus.json": {"hello": "привет", "apple": "яблоко"},
#     "rus_geo.json": {"привет": "გამარჯობა", "яблоко": "ვაშლი"}
# }


# def setup_json_translator():
#     os.makedirs(folder, exist_ok=True)

#     for filename, data in default_data.items():
#         path = os.path.join(folder, filename)

#         if not os.path.exists(path):
#             with open(path, "w", encoding="utf-8") as f:
#                 json.dump(data, f, indent=4, ensure_ascii=False)

# setup_json_translator()
# def r_json(filename):
#     path = os.path.join(folder, filename)
#     with open(path, "r", encoding="utf-8") as f:
#         return json.load(f)

# def w_json(filename, dictionary):
#     path = os.path.join(folder, filename)
#     with open(path, "w", encoding="utf-8") as f:
#         json.dump(dictionary, f, indent=4, ensure_ascii=False)
# def translator():
#     while True:  
#         print("აირჩიე ენები: ")
#         print('='*27)
#         print("1 - ინგლისური → ქართული")
#         print('-'*27)
#         print("2 - ინგლისური → რუსული")
#         print('-'*27)
#         print("3 - ქართული → ინგლისური")
#         print('-'*27)
#         print("4 - რუსული → ქართული")
#         print('-'*27)

#         mapp = {
#             "1": "eng_geo.json",
#             "2": "eng_rus.json",
#             "3": "geo_eng.json",
#             "4": "rus_geo.json"
#         }

#         option = input("აირჩიე რომელიმე (1-4): ").strip()
#         if option.lower() == "exit":
#             print("პროგრამა დასრულებულია. ნახვამდის!")
#             break
#         while option not in mapp:
#             print("არასწორი არჩევანი")
#             option = input("აირჩიე რომელიმე (1-4): ").strip()

#         filename = mapp[option]
#         dictt = r_json(filename)

#         word = input("\nშეიყვანე სიტყვა: ").strip()
#         if word.lower() == "exit":
#             print("პროგრამა დასრულებულია. ნახვამდის!")
#             break

#         if word in dictt:
#             print("თარგმანი: ", dictt[word])
#         else:
#             print("სიტყვა არ მოიძებნა.")
#             from difflib import get_close_matches
#             matches = get_close_matches(word, dictt.keys(), 1)
#             if matches:
#                 suggest = matches[0]
#                 print("ეს სიტყვა იგულისხმე?: ", ", ".join(matches))
#                 ye_no = input("კი/არა: ")
#                 if ye_no == 'კი':
#                     print(f"თარგმანი: {dictt[suggest]}")
#                     continue
#             yes_no = input("გსურთ დამატება? (კი/არა): ").strip()
#             if yes_no == "კი":
#                 new_translate = input("შეიყვანეთ ახალი სიტყვის თარგმანი: ").strip()
#                 dictt[word] = new_translate
#                 w_json(filename, dictt)
#                 print("დამახსოვრებულია!")

#         again = input("\nგსურთ კიდევ თარგმნა? (კი/არა): ").strip()
#         if again.lower() != "კი":
#             print("თარგმანი დასრულებულია. ნახვამდის!")
#             break


# translator()



# 5)................................................................................
# import json
# import os
# import json

# users_data = {
#     "users": [
#         {
#             "name": "Luka Beridze",
#             "pin": "1234",
#             "balance": 1200.50
#         },
#         {
#             "name": "Anna Giorgadze",
#             "pin": "4321",
#             "balance": 540.00
#         },
#         {
#             "name": "Giorgi Gabunia",
#             "pin": "1111",
#             "balance": 2500.00
#         }
#     ]
# }

# with open("users.json", "w", encoding="utf-8") as f:
#     json.dump(users_data, f, indent=4, ensure_ascii=False)
# file_name = "users.json"
# def r_users():
#     with open("users.json", "r", encoding="utf-8") as f:
#         return json.load(f)["users"]
# def w_users(users):
#     with open(file_name, "w", encoding="utf-8") as f:
#         json.dump({"users": users}, f, indent=4, ensure_ascii=False)
# def atm():
#     while True:
#         users = r_users()
#         pin_in = input("შეიყვანეთ ბარათის Pin: ")
#         user = None
#         for i in users:
#             if i["pin"] == pin_in:
#               user = i
#               break
#         else:
#             print("PIN არასწორია")
#             retry = input("გსურთ სცადოთ თავიდან? (კი/არა): ").strip().lower()
#             if retry != "კი":
#                 break
#             continue    
#         print(f'მოგესალმებით {user["name"]}')
#         print(f"მიმდინარე ბალანსი: {user['balance']:.2f} ლარი")
#         while True:
#             print("="*27)
#             print("აირჩიეთ ოპერაცია:")
#             print("="*27)
#             print("1 - ბალანსის შემოწმება.")
#             print("-"*27)
#             print("2 - თანხის შეტანა. ")
#             print("-"*27)
#             print("3 - თანხის გატანა.")
#             print("-"*27)
#             print("4 - ოპერაციის დასრულება.")
#             print("="*27)
            
#             choose = input("აირჩიეთ შესაბამისი ოპერაცია(1-4): ")
#             if choose == "1":
#                 print(f'თქვენი მიმდინარე ბალანსია: {user['balance']:.2f} ლარი')
#             elif choose == "2":
#                     add_amount = input("შეიყვანეთ შეტანის თანხა: ").strip()
#                     if add_amount.replace('.', '', 1).isdigit():
#                         amount = float(add_amount)
#                         if amount > 0:
#                             user["balance"] += amount
#                             for i, u in enumerate(users):
#                                 if u["pin"] == user["pin"]:
#                                     users[i] = user
#                                     break
#                             w_users(users)
#                             print(f"{amount:.2f} GEL დაემატა ანგარიშზე.")
#                         else:
#                             print("თანხა უნდა იყოს დადებითი.")
#                     else:
#                         print("არასწორი თანხა. გთხოვთ შეიყვანოთ რიცხვი.")

#             elif choose == "3":
#                 sub_amount = input("შეიყვანეთ გამოტანის თანხა: ").strip()
#                 if sub_amount.replace('.', '', 1).isdigit():
#                     amount = float(sub_amount)
#                     if amount <= 0:
#                         print("თანხა უნდა იყოს დადებითი.")
#                     elif amount > user["balance"]:
#                         print("საკმარისი თანხა არ არის ანგარიშზე.")
#                     else:
#                         user["balance"] -= amount
#                         for i, u in enumerate(users):
#                             if u["pin"] == user["pin"]:
#                                 users[i] = user
#                                 break
#                         w_users(users)
#                         print(f"{amount:.2f} GEL ჩამოგეჭრათ ანგარიშიდან.")
#                 else:
#                     print("არასწორი თანხა. გთხოვთ შეიყვანოთ რიცხვი.")
#             elif choose == "4":
#                     print("ნახვამდის!")
#                     break 
#             else:
#                 print("არასწორი არჩევანი. სცადე ისევ.")

#         again = input("\nგსურთ სხვა მომხმარებლის შესვლა? (კი/არა): ").strip().lower()
#         if again != "კი":
#             print("ATM დახურულია. ნახვამდის!")
#             break
# atm()








