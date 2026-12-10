totalnum=0
add=0
num=input('Enter an integer:')
num=int(num)
while num!=0:
    totalnum=totalnum+1
    add=add+num
    num=input('Enter an integerr:')
    num=int(num)
print('Total numbers entered:',totalnum)
print('Sum of the numbers:',add)
print('Mean:',add/totalnum)
