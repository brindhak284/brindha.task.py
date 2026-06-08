#  1

list=[10,20,30,40,50]
if 20 in list: 
    print("persent")
else:
    print("not persent")


# 2

list=[10,20,30,40,50]
if 100 in list: 
    print("persent")
else:
    print("not persent")
    

#  3

char='p','y','t','h','o','n'
if 'p' in char:
    print("persent")
else:
    print("not persent")
    

# 4

char='p','y','t','h','o','n'
if 'z' in char:
    print("persent")
else:
    print("not persent")


#  5

fruit='apple','banana','orange'
if 'apple' in fruit:
    print("apple is exists")
else:
    print("not exists")
    

# 6

for i in range(1,11):
    print(i)
    
#  7

for i in range(5,16):
    print(i)

# 8

for i in range(2,21,2):
    print(i)
    
# 9

for i in range(1,21,2):
    print(i)
  
# 10

for i in range(10,101,10):
    print(i)
    
# 11

for i in range(5,101,5):
    print(i)
    
# 12

user=int(input("enter the value :"))
for i in range(user, (user*10) +1,user):
    print(i)

#  13

sum=0
for i in range(1,11):
    sum=sum+i
    print("sum :",sum)

#  14

sum=0
for i in range(2,21,2):
   sum=sum+i
   print("sum :",sum)

#  15

for i in range(1,10):
    print(i*i)


#  16

for i in range(10,0,-1):
    print(i)
    

#  17

for i in range(20,0,-1):
    print(i)
    

#  18

for i in range(20,1,-2):
    print(i)

# 19

for i in range(19,1,-2):
    print(i)
    
# 20

count=1
for i in range(10,0,-1):
    count=count+1
    print(count)

    
#  21

for i in range(50,0,-5):
    print(i)

# 22

n=int(input("enter the value :"))
for i in range(n,0,-1):
    print(i)

    
# 23

for i in range(50,1,-5):
    print(i)


# 24

char="python"
for i in char:
    print(i,end=" ")

    
# 25

name="saravanan"
for i in name:
    print(i,end=" ")
    
# 26

n=input("enter the string :")
count=0
for i in n:
    count+=1
print("characters :",count)


#  27

n=input("enter the string :")
vowels=0
for i in n:
    vowels+=1
print("vowels :",vowels)


#  28

for i in range(5):
    for j in range(5):
        print(5,end=" ")
    print()
    

#  29

for i in range (0,5):
    for j in range(i+1):
        print(j,end=" ")
    print()


# 30

for i in range (0,5):
    for j in range(i,5):
        print(j,end=" ")
    print()







































