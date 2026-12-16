principal = int(input("Enter the loan principal:\n"))
payment = int(input("Enter the monthly payment:\n"))

months = (principal + payment - 1) // payment

if months == 1:
    print("It will take 1 month to repay the loan")
else:
    print(f"It will take {months} months to repay the loan")
