import hashlib

input = "yzbqklnj"
num = 0
while True:
    s = input+f"{num:06d}"    
    if(hashlib.md5(s.encode('utf-8')).hexdigest()[0:5]=="00000"):
        break
    num +=1 
print(num)