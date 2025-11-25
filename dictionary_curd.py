#dictionary
#CURD

#------>> Creat <<-------
dict1={"name":"sunny","email":"ra@gmail","contact":"9926411031"}
print(dict1)
print(type(dict1))
print( )
#------->> Read <<--------
#     1. read only key
for i in dict1:
	print(i)
	print(dict1[i])
	print( )
print("=====================")
print( )

#    2. read only values
for j in dict1.values():
	print(j)
print("=====================")
print( )

#    3.reading key values
for i,j in dict1.items():
	print(i)
	print(j)
print("=====================")
print( )
#-------->>update<<--------
#     1.add new item
dict1["city"]="bhopal"
print(dict1)
print("=====================")
print( )

#    2.change value
'''dict1["name"]=input("enter new name :")
print(dict1)
print("=====================")
print( )'''


'''   >>wrong<<
dict1.remove("name")
print(dict1)'''

#--->> Right <<-----
#     1. del
'''del dict1["name"]
print(dict1)'''

#     2. pop
dict1.pop("name")
print(dict1)