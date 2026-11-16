#how many people subscribe in single channel  
#Hint: no common element b/w one set to another ser

A = {1,2,3}
B = {2,3,6,7}
C = {8,9,2}

print((A-B-C)|(B-A-C)|(C-A-B))


# user subscribr 2 or more channels

print((A&B)|(B&C)|(C&A))

#Subscribe for all channels

print((A&B&C))

# user are present in overall channel

print((A|B|C))

#subscribe in A channel only

print(A-(B|C))