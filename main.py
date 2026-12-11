a=input("do you have any medical condition (y/n)")
if a == ("y"):
    print("you are allowed for the exam")
else:
    b=int(input("enter you attendence "))
    if b>=75:
        print("you are allowed for the exam")
    else:
        print("you are not allowed for the exam")
        