#izrazi.txt
#4-1
#9-3

with open("izrazi.txt",'r') as f1:
    lines = f1.readlines()

with open("izlaz.txt",'w') as f2:
    for i in lines:
        i = i[0:-1] + '=' + str(eval(i[0:-1]))
        f2.write(i + '\n')

#izlaz.txt  
#4-1=3
#9-3=6
