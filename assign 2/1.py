def permutation(lst):

    if len(lst) == 0:  #if the list has no elements it gives an empty list
        return []
    if len(lst) == 1: # if the list has only one elements it returns te elemnt
        return [lst]
    
    result = []  #creating an empty list to store all permutations that we are going to find

    for i in range(len(lst)): #loop to go to each index i of the list
        current = lst[i]    #current will be the element at current position i which will be placed first in the permutation
   
        remaining = lst[:i] + lst[i+1:] # remianig is a new list containing all elements except i

        for p in permutation(remaining): 
            result.append([current] + p)
    
    return result

data=['a','b','c']
perms= permutation(data)
for p in perms:
    print(p)
