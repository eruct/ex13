for y in range(15, -15, -1):
    row = ''
    for x in range(-30, 30):
        if ((x*0.04)**2 + (y*0.1)**2 - 1)**3 - (x*0.04)**2 * (y*0.1)**3 <= 0:
            row += 'H'
        else:
            row += ' '
    print(row)