#Big0:0(n)
"""
def print_items(n):
    for i in range(n):
        print(i)

print_items(10)
"""
#the below is noted by 0(2n) but since constants are dropped it is counted as 0(n)
"""
def print_items(n):
    for i in range(n):
        print(i)

    for j in range(n):
        print(j)

print_items(10)
"""
#the below is noted by 0(n*power(2)). this is more efficient from time 
"""
def print_items(n):
    for i in range(n):
        for j in range(n):
            print(i,j)

print_items(10)

"""
#Drop non dominants
"""
def print_items(n):
    for i in range(n): #o(n2)
        for j in range(n):
            print(i,j)

    for k in range(n): #(o(n))
        print(k)


#total = o(n2 + n) 
#here n is dropped as it is non dominant so it becomes, 0(n2)
print_items(10)

"""

#0(1)
"""
def add_items(n):
    return n+n

"""

#Big0 of lists:
"""
my_list = [11,3,23,7,17]

my_list.append(23)

print(my_list)
"""

