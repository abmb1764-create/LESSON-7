math=int(input("Enter your math scores"))
eng=int(input("Enter your english scores"))
science=int(input("Enter your science scores"))
ss=int(input("Enter your social studies scores"))
hindi=int(input("Enter your hindi scores"))
avg=(math+eng+science+ss+hindi)/5
if avg in range(95,101):
    print("You got an A")
elif avg in range(85,95):
    print("You got a B")
elif avg in range(80,85):
    print("You got a C")
elif avg in range(70,80):
    print("You failed (D)")
else:
    print("You got a F- expelled")