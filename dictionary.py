#dictionary

'''person={"name":"aman","city":"bhopal","age":"28"}
print(person)
print("city:", person["city"])
print("====1=======")

#add data
data={"name":"rajvi"}
data["marks"]=95
print(data)
print("========2=====")

#update data
data["marks"]=85
print(data)
print("========3=====")

#delete 
person.pop("age")
print(person)
print("========4=====")


#----->> add two list <<-------
a=["name","age"]
b=["rajvi","18"]
c=dict(zip(a,b))
print(c)

#----->>add two dictionary <<--------
ab={"a":"2","b":"5"}
cd={"b":"4","c":"6"}
ab.update(cd)'''




#----->> H.W <<------
students=[{"name":"rajvi","marks":{"english":83,"science":78}},{"name":"Aadarsh","marks":{"english":97,"science":62}}]
total=students[0]["marks"]["english"]+students[0]["marks"]["science"]
print("total of rajvi marks :" , total)
print()
total_1=students[1]["marks"]["english"]+students[1]["marks"]["science"]
print("total of Aadarsh marks:" , total_1)
print()
per=(total*100)/200
print("rajvi percentage :" ,per)
print()
per_1=(total_1*100)/200
print("Aadarsh percentage :" ,per)
