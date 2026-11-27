print("Welcome To Tip Calculator !!")

bill = float(input('Enter Your Bill Amount : $ '))
tip = int(input('What % tip Like to Give 12,18, or 20 ' ))
pepole = int(input('How Many People Like to Split Bill'))

tip_percentage = tip / 100
total_tip_amount = tip_percentage * bill
total_bill = bill + total_tip_amount

splited_bill = total_bill/pepole

final_amount = round(splited_bill,2)
print(f'Each person shuold pay:  ${final_amount}')