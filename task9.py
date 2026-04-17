amount=int(input("enter the amount:"))
member=input("do you have the membership:")
if amount>=1000:
 if member=="yes":
     print("discount applied")
 else:
     print("not applied")
else:
    print("not required")

