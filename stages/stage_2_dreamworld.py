principal = int(input("Enter the loan principal:\n"))

choice = input(
    "What do you want to calculate?\n"
    'type "m" for number of monthly payments,\n'
    'type "p" for the monthly payment:\n'
)

if choice == "m":
    payment = int(input("Enter the monthly payment:\n"))
    months = (principal + payment - 1) // payment

    if months == 1:
        print("It will take 1 month to repay the loan")
    else:
        print(f"It will take {months} months to repay the loan")
else:
    months = int(input("Enter the number of months:\n"))
    payment = (principal + months - 1) // months
    last_payment = principal - (months - 1) * payment

    if last_payment == payment:
        print(f"Your monthly payment = {payment}")
    else:
        print(
            f"Your monthly payment = {payment} "
            f"and the last payment = {last_payment}."
        )
