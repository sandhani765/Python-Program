age=int(input("enter the your age:"))
member=input("you have membership:")
if age>=22:
    if member=="yes":
        print("you eligible the offers")
    elif member=="no":
        print("u dont eligible the offers")
    else:
        print("not eligible the offers")
else:
    print("not eligible the offers")
    
        
