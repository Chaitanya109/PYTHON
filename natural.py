n = int(input("Give n value: "))
i = 1

while i <= n:
    if not (i % 2 == 0):   # skip even numbers
        i += 1
        continue
    print(i)         # print only odd numbers
    i += 1
