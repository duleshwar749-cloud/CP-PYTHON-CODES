rows = 4
num = 1
for i in range (1 ,rows+1):
    line  = ""
    for j in range (i):
        line +=str  (num ) + " "
        num += 1
    print (line)