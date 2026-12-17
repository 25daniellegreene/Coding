distance=input('Enter the distance you want to cover in KM:')
distance=float(distance)
if distance<200:
    price=(distance*0.5)
    print('Cost is',price)
elif distance>=200:
    price=(distance*0.45)
    print('Cost is',price)
    
