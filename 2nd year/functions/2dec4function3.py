def function(var1):
    newword=''
    space=False
    for x in var1:
        if x==' ':
            newword=newword+x.upper()
            space=True
        elif space:
            newword=newword+x.upper()
            space=False
        else:
            newword=newword+x
    return newword
word=input('Enter your string:')
value=function(word)
print(value)
            
