def get_initials(full_name):
    initials=''
    space=False
    for x in full_name:
        if x==' ':
            space=True
        elif x==full_name[0]:
            initials=initials+x.upper()+'.'
        elif space:
            initials=initials+x.upper()+'.'
            space=False
    return initials
name=input('Enter your full name:')
value=get_initials(name)
print(value)
        
