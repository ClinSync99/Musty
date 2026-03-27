num = 0
tot = 0.0
wx= None
wy = None
while True:
    sval = input('Enter a number: ')
    if sval == 'done':
         break
    try:
        fval = float(sval)
    except:
        print('Invalid input')
        continue
    num = fval + 2
    tot = tot + num
     # Update the minimum and maximum
    if wx is None or num < wx:
        wx = num
    if wy is None or num > wy:

        wy = num
print('All done')
print(wx, wy)