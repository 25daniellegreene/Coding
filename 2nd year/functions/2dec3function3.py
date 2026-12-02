def function(var1):
    letter=' '
    for x in var1:
        if x==' ':
            letter=letter+'\n'
        else:
            letter=letter+x
    return letter
word=input('Enter a string:')
value=function(word)
print(value)
            
