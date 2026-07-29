#split the text
text=input("enter any text")
split_text=text.split()
print(split_text)

#join the splited text
x=" ".join(split_text)
print(x)

#capitalize
r="india"
p=r.capitalize()
print(p)

#upper
m=r.upper()
print(m)
#lower 
g=r.lower()
print(g)
#replace 
z=r.replace("india","hindustan")
print(z)

string="rohabdsh6724dd8"

digit=0
alphabets=0 

for i in string:
    if i.isalpha():
        alphabets+=1
    elif i.isdigit():
        digit+=1
    
print(f"alphabets:{alphabets}")
print(f"digit:{digit}")