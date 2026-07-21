print("hi, im ur ai assistant. whats ur name?")
name = input("u:")
print(f"nice to meet u {name}!")

while True:
    print(f"\nhow are u feelin today, {name}? (good / bad / neutral)")
    mood = input("u:").lower()

    if "good" in mood:
        print("ok nice that ur havin a good day")
    elif "bad" in mood:
        print("ok. get better")
    else:
        print("ok. a nice day is always a nice day")

    print("fav hobby or activity")
    hobby = input("u:")
    print(f"ok. {hobby}")

    print("\nwanna keep chattin? (ye / nah)")
    choice = input("u:").lower()
    
    if choice == "nah":
        print(f"ok{name}.")
        break