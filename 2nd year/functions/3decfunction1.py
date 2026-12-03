def mask_letter(sentence,target):
    newsen=''
    for x in sentence:
        if x==target:
            newsen=newsen+'*'
        else:
            newsen=newsen+x
    return newsen
sen=input('Enter a sentence:')
letter=input('Enter a letter to mask:')
value=mask_letter(sen,letter)
print(value)
