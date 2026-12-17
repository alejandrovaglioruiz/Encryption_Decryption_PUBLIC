text = str(input("input the message youd like to encrypt: "))
binarystrip = " ".join(" ".join(format(ord(char), '08b')) for char in text)
temp = binarystrip.split()
binarystripa = [int(bit) for bit in temp]
print(binarystripa)
encryptionkey = {}
temparr = []
var = input("Enter encryption characters: ")
xxx = var.split()
temparr = [int(bit) for bit in xxx]
for y in range (14):
    encryptionkey[y] = []
    for x in range (8):
        mmm = y  * 8
        www = mmm + x
        encryptionkey[y].append(temparr[www])
for x in range (len(binarystripa)):
    w = x % 14
    a = 0
    b = 0
    d = 0
    c = 0
    a = a + encryptionkey[w][0] + encryptionkey[w][1]
    b = b + encryptionkey[w][2] + encryptionkey[w][3]
    c = c + encryptionkey[w][4] + encryptionkey[w][5]
    d = d + encryptionkey[w][6] + encryptionkey[w][7]
    a = a % 2
    b = b % 2
    c = c % 2
    d = d % 2
    if binarystripa[x] == 0:
        if a == 0:
            binarystripa[x] = binarystripa[x] + 1
            binarystripa[x] = binarystripa[x] % 2
        if c == 0:
            binarystripa[x] = binarystripa[x] + 1
            binarystripa[x] = binarystripa[x] % 2
    else:
        if b == 0:
            binarystripa[x] = binarystripa[x] + 1
            binarystripa[x] = binarystripa[x] % 2
        if d == 0:
            binarystripa[x] = binarystripa[x] + 1
            binarystripa[x] = binarystripa[x] % 2
print(binarystripa)