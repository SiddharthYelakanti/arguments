def calculate(total_bill, tip_perc):
    res = tip_perc  / 100 * total_bill
    print("The amount to be paid to the waiter is:2500", res)

total_bill = float(input("Enter the total bill: "))
tip_perc = float(input("Enter the tip percentage: "))
calculate(total_bill, tip_perc)    