def case_function(var1):
    newword=''
    for x in var1:
        if option=='option1':
            if x.isupper():
                newword=newword+x
        elif option=='option2':
            if x.islower():
                newword=newword+x
        elif option=='option3':
            if x.isdigit():
                newword=newword+x
    return newword
word=input('Enter a string:')
option=input('Pick option1,option2 or option3:')
value=case_function(word)
print(value)
