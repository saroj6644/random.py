

while True:
    user=input("enter your age?")
    if user.lower()=="stop":
        break
    user=int(user)
    if user <18:
        print("you are a minor.")
    elif 18<=user<=60:
        print("you are adult.")
    else:
        print("you are a senior citizen.")
  