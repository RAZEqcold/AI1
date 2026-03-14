l = input()
for i in l.split():
   if i[0] == "o" and len(i)%2 == 1:

       b = i.replace("o","u")
       print(b)