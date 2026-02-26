print('Half pyramid opattern of stars(*):')
n = int(input('Enter numbers of rows:'))
#outer loop to handle number of rows
for i in range(n):
    for j in range(i+1):
        print('*',end="")
    print()