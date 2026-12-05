my_dict = {
    "name": "aman",
    "age" : 25,
    "city" : "jaipur"
}
print(my_dict["name"])
print(my_dict["age"])
print(my_dict["city"])

#delete
del my_dict["age"]
print(my_dict)

# update
my_dict["age"] =31
print(my_dict)

#add
my_dict["country"] = "India"
print(my_dict)
# get
print(my_dict.get("name"))

#object
print(my_dict)

#length
print(len(my_dict))

#return all the values of the dictionary
print(my_dict.values())

#all the keys of the dictionary
print(my_dict.keys())

#all the items of the dictionary
print(my_dict.items())
