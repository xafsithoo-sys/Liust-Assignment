#create an empty list
my_list =[]
#append elements to the list
my_list .append(10)
my_list.append(20)
my_list.append(30)
my_list.append(40)
#insert value 15 at the second position
my_list.insert(1,15)
#extend my_list with another list
another_list=['50','60','70']
my_list.extend(another_list)
#remove the last element from the list
my_list.pop(-1)
#sort the list in ascending order
my_list.sort()
#find and print  index of value of 30 in the list
index=my_list.index('30')
print("index is",index)
