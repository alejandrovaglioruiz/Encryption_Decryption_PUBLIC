temp = input("Introduce the encrypted message: ")
vars = temp.split(",")  # Split by commas instead of spaces
encryptedmessage = [int(bit.strip()) for bit in vars]
finalresult = []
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
for x in range (len(encryptedmessage)):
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
    if encryptedmessage[x] == 0:
        if (a == 0 and c == 0) or (a == 1 and c == 1):
            encryptedmessage[x] = 0
        else:
            encryptedmessage[x] = 1
    else:
        if (b == 0 and d == 0) or (b == 1 and d == 1):
            encryptedmessage[x] = 1
        else:
            encryptedmessage[x] = 0
print(encryptedmessage)
ascii_text = ""
for x in range(len(encryptedmessage) // 8):
    z = x * 8
    binary_string = ''.join(str(bit) for bit in encryptedmessage[z:z+8])
    ascii_text += chr(int(binary_string, 2))
print("""
      """)
print("Your decrypted message is: " + ascii_text)
print("""
      """)