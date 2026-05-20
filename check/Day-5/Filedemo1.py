with open("abc.txt","r") as file:
    for line in file:
        username,password=line.strip().split(",")
        print("Executing login test")
        print("username",username)
        print("Password",password)
        print("---------------------------")