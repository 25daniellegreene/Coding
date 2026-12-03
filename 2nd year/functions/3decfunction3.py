def phone_func(number,option):
    newnum=''
    for x in number:
        if x=='-':
            if option=='1':
                newnum=newnum+'-'
            elif option=='2':
                newnum=newnum+' '
            elif option=='3':
                newnum=newnum+'.'
        else:
            newnum=newnum+x
    return newnum
phone=input('Enter your phone number:')
options=input('Pick option 1,2 or 3:')
value=phone_func(phone,options)
print(value)
                
