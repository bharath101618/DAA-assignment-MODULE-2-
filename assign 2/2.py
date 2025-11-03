def combination(list,r):

    if r==0:   #if r is 0 then we dont need to choose anything.it returns empty list
        return [[]]
    if r>len(list): #if we try to choose more items than available in the list it is impossible. returns empty list
        return []
    if len(list)==0: #If the list is empty and r is not 0, then there’s nothing to choose → return empty [].
        return []
    
    result = [] # to store all final combinations

    first=list[0]  #first number in list
    remaining=list[1:] # remaining

    infirst=combination(remaining,r-1) #we need to take remaining list but we need less than one item because we took the first element already
    for c in infirst: # then we add the first element to the combinaation
        result.append([first]+c)

    exfirst=combination(remaining,r) #Here we skip the first element and just find combinations from the remaining ones.
    for c in exfirst:
        result.append(c)

    return result #return all the results

data=[1,2,3]
r=2
combs=combination(data,r)
for c in combs:
    print(c)