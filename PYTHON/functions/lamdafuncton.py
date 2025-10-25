  # lambda : they are anonymous functions, and they are also 
  # called as one liner functions




#addition = lambda x,y: x+y

#print(addition(10,20))


#myName = lambda name : f"My Name is {name}"

#print(myName("manoj"))



#squareNumber = lambda a : a**2

#print(squareNumber(10))

#def squaredNumber(a):
#    return a**2

#result = squaredNumber(10)
#`print(result) 

# map : have an access towards the each and every value present in the list, and transform that list values

# filter : it takes / filters out the Values based on the Condition

numbers = [1,2,3,4,5,6,7,8,9,10,1]

squaredNumbers = list(map(lambda num:num**2,numbers))

print(squaredNumbers)

evenNumbers = list(filter(lambda num : num % 2==1,numbers))

#print(evenNumbers)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         