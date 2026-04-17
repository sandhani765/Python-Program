year=int(input("enter the year:"))
if year%4==0:
  if year%400==0:
     print("leap year")
  elif year%100!=0:
     print("it is leap")
  else:
      print("it not leap year")
else:
    print("not leap year")
