from random import randint as rint 
def guess_the_number():
    rand_num = rint(0, 1000)
    print("Guess a number between 0 and 1000")
    count_attempts = 0
    while True:
        try:
            in_num = int(input("please enter ur guess: ")) 
        except ValueError:
            print("Please enter only numbers")
            continue
        count_attempts +=1
        if in_num > rand_num:
            print("Your guess is too high")
        elif in_num < rand_num:
            print("Your guess is too low")
        else:
            print(f"U guessed the number in {count_attempts} attempts, congratulations!!")
            break
guess_the_number()