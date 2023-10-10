with open ('staff.csv', 'r') as f:
    for s in f:
        a = s.strip('\n').split(';')
        print(a)
        

