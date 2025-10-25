#data structure = are used to store amd manage multiple data 

# list , # tuple , # sets, # dictionery 

# 1 LIST : it is a order , mutable elements of diff types 
# collection of non-homogeneous elemets 

#ordered : index based (position srts frm 0)
#mutable : values can be changed
#define : []

#mylist = ["manoj","acube","fiza",1,2,3,9.6,6.7,True,False ] 

#len (size) : defines the num of elemnts in array 
 
#print(mylist)
#print(len(mylist)) 
 
#accesing list elemnts : elements access through index value 

#print(mylist[5])
#print(mylist[7])
#print(mylist[10]) # 10 out of range 

# accesing and changing the value 

#print(mylist) 

#mylist[5] = "1000"
#mylist[0] = "praveen"

#print(mylist) 
#mylist = [2,1,0,100,45,89,34,65,12,10]

#methods = what are all the operations that we can perform with list 
 
# 1 append = use to add the values in the end 
#mylist.append("praveen")
#print(mylist) 

# 2 sort = use to arrange the values in ascending order 
#mylist.sort()
#print(mylist)
# for descending order 
#mylist.sort(reverse=True) 
#print(mylist)

# 3 index 
#mylist.index
#print(mylist[0:5]) 

# 4 extend 
#mylist.extend ("wfff")
#print(mylist) 

# 5 pop() = delets index number 
#mylist.pop(6)
#print(mylist) 

# 6 insert = insert the value use  index number 
#mylist.insert(1,"pravi") 
#print(mylist)

# 7 clear () 
#mylist.clear()
#print(mylist) 

# 8 copy ()
#mylist.copy()
#print(mylist) 

         #2 Tuple : they are ordered and immutables ,tuples are similiar
#...to list ,but once they are created vannot be changed 
#define : (parenthesis)

# there are only two methods 

#example 

#mytuple = ("manoj","acube",3.14,100,200,300,True,False,)

# we can access the elemnts through index value 

#print(mytuple[5])

# to find which type 

#print(type(mytuple))

# only two types ;

#print(mytuple.count("manoj")) = to count the number of accuranceof elemnt

#print(mytuple.index("acube")) = to find index position of element 

        #3 sets : sets are the collection of unordered elemnts,mutables,
#they does not alloe duplicate values 

myset = {10,20,30,40,10,20,30,40,50,100,200}
yourset = {100,200,300,400,10,20,30,40}

# 1 unionset 
# unionset = myset.union(yourset) 
#print(unionset)

# 2 intersection  
#intersection = myset.intersection(yourset)
#print(intersection) 

# 3 remove 
#myset.remove(100) 
#print(myset) 

# 4 discard 
#myset.discard(200) 
#print(myset) 

# 5 Add
#myset.add(600) 
#print(myset) 

# 6 clear 
#myset.clear() 
#print(myset) 

# 7 Difference 
#myset.difference(yourset) 
#print(myset - yourset) 

# 8 POP
#myset.pop()
#print(myset)

#3 dictionary = collection of kry and value pairs,it is mutable
#define : {key:value}

#personinfo = { 
    #'name':'praveen',
    #'age' : '20',
    #'place' : 'mysore',
    #'job' : 'data analyst'
#}

#print(personinfo)
#print(type(personinfo)) 

#print(personinfo.keys()) = #to find out keys 
#print(personinfo.values()) = #to find out values 
#print(personinfo.items()) = #to find total items 
#print(personinfo.pop('name')) #find values 
