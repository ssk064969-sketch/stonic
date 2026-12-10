import json, os, urllib.request, urllib.error, urllib.parse
from datetime import datetime

KEY_FILE = os.path.expanduser("~/.stonic_key")
MODELS = ["gemini-3.8-flash", "gemini-3.5-flash", "gemini-2.5-flash"]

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

def weather():
    city = input("Shehar ka naam: ")
    url = "https://wttr.in/" + urllib.parse.quote(city) + "?format=3"
    req = urllib.request.Request(url, headers={"User-Agent": "curl/8.0"})
    try:
        print(urllib.request.urlopen(req, timeout=20).read().decode())
    except Exception as e:
        print("Error:", e)

def get_key():
    if os.path.exists(KEY_FILE):
        return open(KEY_FILE).read().strip()
    key = input("Gemini API key paste karo: ").strip()
    open(KEY_FILE, "w").write(key)
    return key

def ask_gemini(key, history):
    last_err = ""
    for model in MODELS:
        url = ("https://generativelanguage.googleapis.com/v1beta/models/"
               + model + ":generateContent")
        body = json.dumps({"contents": history}).encode()
        req = urllib.request.Request(url, data=body, headers={
            "x-goog-api-key": key,
            "Content-Type": "application/json"})
        try:
            r = json.loads(urllib.request.urlopen(req, timeout=60).read())
            return r["candidates"][0]["content"]["parts"][0]["text"]
        except urllib.error.HTTPError as e:
            last_err = model + " HTTP " + str(e.code) + " " + e.read().decode()[:200]
            if e.code in (401, 429):
                break
        except Exception as e:
            last_err = str(e)
    raise Exception(last_err)

def chatbot():
    key = get_key()
    history = []
    print("AI chat shuru. Band karne ke liye exit likho.")
    while True:
        q = input("\nTum: ")
        if q.lower() == "exit":
            break
        history.append({"role": "user", "parts": [{"text": q}]})
        try:
            a = ask_gemini(key, history)
        except Exception as e:
            print("Error:", e)
            print("Key galat ho to ye chalao: rm ~/.stonic_key")
            history.pop()
            continue
        history.append({"role": "model", "parts": [{"text": a}]})
        print("\nStonic:", a)

while True:
    print("\n=== STONIC ===")
    print("1. Calculator")
    print("2. Time aur Date")
    print("3. Note likho")
    print("4. Weather")
    print("5. AI Chat")
    print("0. Band karo")
    c = input("Choose karo: ")
    if c == "1": calculator()
    elif c == "2": time_date()
    elif c == "3": notes()
    elif c == "4": weather()
    elif c == "5": chatbot()
    elif c == "0":
        print("Bye!")
        break
    else:
        print("Galat option")
