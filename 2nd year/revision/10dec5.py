deposit=input('Enter your deposit:')
deposit=float(deposit)
interest=input('Enter your interest rate:')
interest=float(interest)
monthdeposit=input('Enter your monthly deposit:')
monthdeposit=float(monthdeposit)
interest=interest/100
balance=deposit
for x in range(1,25):
    balance=((monthdeposit+balance)+(balance*interest))
    print('Balance for month',x,'is:',balance)
gain=balance-deposit
print('The gain obtained with interest is:',gain)
