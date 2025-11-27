import os
import json

folder = "translations"

default_data = {
    "eng_geo.json": {"hello": "გამარჯობა", "apple": "ვაშლი"},
    "geo_eng.json": {"გამარჯობა": "hello", "ვაშლი": "apple"},
    "eng_rus.json": {"hello": "привет", "apple": "яблоко"},
    "rus_geo.json": {"привет": "გამარჯობა", "яблоко": "ვაშლი"}
}


def setup_json_translator():
    os.makedirs(folder, exist_ok=True)

    for filename, data in default_data.items():
        path = os.path.join(folder, filename)

        if not os.path.exists(path):
            with open(path, "w", encoding="utf-8") as f:
                json.dump(data, f, indent=4, ensure_ascii=False)

setup_json_translator()
def r_json(filename):
    path = os.path.join(folder, filename)
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

def w_json(filename, dictionary):
    path = os.path.join(folder, filename)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(dictionary, f, indent=4, ensure_ascii=False)
def translator():
    while True:  
        print("აირჩიე ენები: ")
        print('='*27)
        print("1 - ინგლისური → ქართული")
        print('-'*27)
        print("2 - ინგლისური → რუსული")
        print('-'*27)
        print("3 - ქართული → ინგლისური")
        print('-'*27)
        print("4 - რუსული → ქართული")
        print('-'*27)

        mapp = {
            "1": "eng_geo.json",
            "2": "eng_rus.json",
            "3": "geo_eng.json",
            "4": "rus_geo.json"
        }

        option = input("აირჩიე რომელიმე (1-4) ან 'exit' რათა დაასრულოთ პროგრამა: ").strip()
        if option.lower() == "exit":
            print("პროგრამა დასრულებულია. ნახვამდის!")
            break
        while option not in mapp:
            print("არასწორი არჩევანი")
            option = input("აირჩიე რომელიმე (1-4): ").strip()

        filename = mapp[option]
        dictt = r_json(filename)

        word = input("\nშეიყვანე სიტყვა: ").strip()
        if word.lower() == "exit":
            print("პროგრამა დასრულებულია. ნახვამდის!")
            break

        if word in dictt:
            print("თარგმანი: ", dictt[word])
        else:
            print("სიტყვა არ მოიძებნა.")
            from difflib import get_close_matches
            matches = get_close_matches(word, dictt.keys(), 1)
            if matches:
                suggest = matches[0]
                print("ეს სიტყვა იგულისხმე?: ", ", ".join(matches))
                ye_no = input("კი/არა: ")
                if ye_no == 'კი':
                    print(f"თარგმანი: {dictt[suggest]}")
                    continue
            yes_no = input("გსურთ დამატება? (კი/არა): ").strip()
            if yes_no == "კი":
                new_translate = input("შეიყვანეთ ახალი სიტყვის თარგმანი: ").strip()
                dictt[word] = new_translate
                w_json(filename, dictt)
                print("დამახსოვრებულია!")

        again = input("\nგსურთ კიდევ თარგმნა? (კი/არა): ").strip()
        if again.lower() == "არა":
            print("თარგმანი დასრულებულია. ნახვამდის!")
            break


translator()