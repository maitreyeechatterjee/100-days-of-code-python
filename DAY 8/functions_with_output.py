def greet_and_tip(name, bill_amount, tip_percent=10):
    tip = bill_amount * tip_percent / 100
    total = round(bill_amount + tip, 2)
    return f"Hi {name}, your total with tip is {total}"


result_1 = greet_and_tip("Riya", 500)
result_2 = greet_and_tip("Aarav", 1200, 15)

print(result_1)  
print(result_2) 