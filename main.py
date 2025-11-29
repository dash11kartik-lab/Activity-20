student=input("do you have a medical condition? ")
if student.lower()=="yes":
    print("You may take the test ")
else:
    addentence=int(input("Enter your attedence "))
    if addentence >= 75:
        print("You may take  the test")
    else:
        print("sorry you may not take the test.")