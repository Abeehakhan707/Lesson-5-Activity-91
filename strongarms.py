number=int(input("enter the number"))
digits= len(str(number))
sum=0
temp=number
while temp > 0: 
  digit= temp % 10 
  sum += digit ** digits
  temp //= 10
if sum == number:
    print("the number is an armstrong number")
else:
    print("the number is not amstrong number")        