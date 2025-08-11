bill = float(input("Enter the bill amount:"))
tip = int(input ("Enter the tip has to give in percentage:"))
sharing = int(input("enter the no of people included in sharing:"))
tip_amount = (tip/100) * bill
total_bill = bill + tip_amount
price_for_each= total_bill/sharing
print("tip_amount:",tip_amount)
print("total_bill:",total_bill)
print("price_for_each:",price_for_each)