from datetime import datetime

def calculator():
    a = float(input("Pehla number: "))
    op = input("Operator (+ - * /): ")
    b = float(input("Doosra number: "))
    if op == "+": print("Jawab:", a + b)
    elif op == "-": print("Jawab:", a - b)
    elif op == "*": print("Jawab:", a * b)
    elif op == "/": print("Jawab:", a / b if b != 0 else "0 se divide nahi hota")
    else: print("Galat operator")

def time_date():
    print(datetime.now().strftime("%d-%m-%Y  %I:%M %p"))

def notes():
    note = input("Note likho: ")
    with open("notes.txt", "a") as f:
        f.write(note + "\n")
    print("Note save ho gaya")

while True:
    print("\n=== STONIC ===")
    print("1. Calculator")
    print("2. Time aur Date")
    print("3. Note likho")
    print("0. Band karo")
    c = input("Choose karo: ")
    if c == "1": calculator()
    elif c == "2": time_date()
    elif c == "3": notes()
    elif c == "0":
        print("Bye!")
        break
    else:
        print("Galat option")
