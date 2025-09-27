num=0
if num >0:
    print ("positive integer")
if num<0:
    print ("negative integer")   
costprice=int(input("Enter the chocolate price"))
sellingprice=int(input("Enter the selling price of the chocolate"))
final=sellingprice-costprice
if final>0:
    print ("You got profit")
if final<0:
    print ("You got loss")
if final==0:
    print ("neither")

i=int(input("Enter the number"))
if i<15:
    print ("i is less than 15")
if i>15:
    print ("i is greater than 15")