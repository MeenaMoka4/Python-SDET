contact={"meena",630210}
print(contact)
contact=print(dict(id=101,name="meena"))


###########
student={"name":"Meena",
         "Age": 20,
         "mail":"meena@123",
         "subject":"ECE"
         }
print(student["name"])

#####update
student["Age"]=25
print(student)

#delete
del student["Age"]
print(student)
print(student.keys())
print(student.values())
print(student.get("name"))

#update
student.update({"name":"Gohith"})
print(student)
print(student.pop("name"))

#nested dictionary
test_data={
    101:{"status":202,
         "msg":"success"
         },
    102:{"status":500,
         "msg":"Internal server error"
         }
}
print(test_data[101]["status"])