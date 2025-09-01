row = 5
for i in range(1,row+1):
    line = ""
    for j in range (1, i+1):
        if  j % 2 == 0:
            line+="* "
        else:
            line +=str(j) + " "
    print (line)
