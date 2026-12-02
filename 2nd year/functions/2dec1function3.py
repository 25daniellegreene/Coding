def uppercase_func(var1):
    x=''
    for y in var1:
        if y.isupper():
            x=(x+y)
    return(x)
word=input('Enter a word:')
value=uppercase_func(word)
print(value)
