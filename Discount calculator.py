#dicount calculator
amount=int(input("enter amoount:"))
if amount>5000:
    discount= amount*20/100
elif amount>3000:
    discount=amount*10/100
elif amount>=1000:
    discount = amount*5/100
else:
    discount = 0
print("final discount:",discount)
print("final amount:",amount-discount)