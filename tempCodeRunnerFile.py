p = []
a = input("Enter your Number :")
b = input("Enter your Number :")
c = input("Enter your Number :")

p.append(a)
p.append(b)
p.append(c)
print(p)

copy_list = p.copy()
copy_list.reverse()

if copy_list == p :
    print("Palindrome")
else:
    print("Not Palindrome")




