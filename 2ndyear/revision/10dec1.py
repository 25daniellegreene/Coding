speed=input('enter your speed in KM/H:')
speed=int(speed)
if speed>80:
    fine=((speed-80)*5)
    print('User has been fined')
    print('Fine:',fine,'euro')
