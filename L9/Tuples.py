Numbers=[0,1] #List uses []
print(type(Numbers))

Letters=("A","B") #Tuple uses ()
print(type(Letters))

Num2=(2,3)
print(type(Num2))

Profile=("Satwik","11","Maths","WCGS") 

n=0

while n<4:
    print(Profile[n])
    n=n+1

for i in range(4):
    print(Profile[i])

for i in Profile:
    print(i)

Name,Class,Subject,School=Profile

print(Class)

Tuple=("ABC",[1,2,3,4,5],("Z","X","C"))

print(Tuple[1])

print(Tuple[1][2])

Tuple[1][2]=30

print(Tuple[1])

Sliced=Profile[1:3]
print(Sliced)