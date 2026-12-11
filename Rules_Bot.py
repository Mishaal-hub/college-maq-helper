print("Hello, I am the college helper.Type bye to stop.")
while True:
    question=input("You:").lower()
    if question=="bye":
        print("College Helper: Bye! Have a nice day.")
        break
    elif "library" in question:
        print("College Helper: The library is open from 8:30 AM to 6:00 PM,Monday to Saturday.")
    elif "bus" in question:
        print("College Helper: The bus pass information can be found at the main office.")
    else:
        print("College Helper: I do not know.Please contact the office.")