1 #Creating Dictionary
student={
"Roll":101,
"Name":"Rahul",
"Branch":"MCA",
"CGPA":8.9
}
print(student)

2 #Accessing Dictionary Elements
student={
"Roll":101,
"Name":"Rahul",
"CGPA":8.8
}
print(student["Name"])
print(student["CGPA"])

3 #Adding New Elements
student={
"Roll":101,
"Name":"Rahul"
}
student["Branch"]="MCA"
student["CGPA"]=8.7
print(student)

4 #Updating Dictionary
student={
"Name":"Rahul",
"CGPA":8.4
}
student["CGPA"]=9.1
print(student)

5 #Delete an Element
student={
"Roll":101,
"Name":"Rahul",
"CGPA":8.9
}
del student["CGPA"]
print(student)

6 #Dictionary Traversal
student={
"Roll":101,
"Name":"Rahul",
"CGPA":8.8
}
for key,value in student.items():
    print(key,"=",value)

7 #Contact Management System
contacts={}
while True:
    print("\nCONTACT MANAGEMENT SYSTEM")
    print("1.Add Contact")
    print("2.Search Contact")
    print("3.Update Contact")
    print("4.Delete Contact")
    print("5.Display Contacts")
    print("6.Exit")
    choice=int(input("Enter Choice : "))
    if choice==1:
        name=input("Enter Name : ")
        phone=input("Enter Phone : ")
        contacts[name]=phone
        print("Contact Added Successfully")
    elif choice==2:
        name=input("Enter Name : ")
        if name in contacts:
            print("Phone :",contacts[name])
        else:
            print("Contact Not Found")
    elif choice==3:
        name=input("Enter Name : ")
        if name in contacts:
            phone=input("Enter New Phone : ")
            contacts[name]=phone
            print("Updated Successfully")
        else:
            print("Contact Not Found")
    elif choice==4:
        name=input("Enter Name : ")
        if name in contacts:
            del contacts[name]
            print("Deleted Successfully")
        else:
            print("Contact Not Found")
    elif choice==5:
        print("\nCONTACT LIST")
        for name,phone in contacts.items():
            print(name,"\t",phone)
    elif choice==6:
        print("Thank You")
        break
    else:
        print("Invalid Choice")

8 #Employee Database
employee={
101:["Rahul",45000],
102:["Kiran",55000],
103:["Anil",60000]
}
for id,data in employee.items():
    print(id,data)

9 #Student Marks Database
students={
"Rahul":89,
"Ravi":92,
"Anil":78,
"Keerthi":94
}
highest=max(students,key=students.get)
print("Topper =",highest)
print("Marks =",students[highest])
            
10 #Inventory Management
inventory={
"Laptop":25,
"Mouse":80,
"Keyboard":50
}
item=input("Enter Item : ")
if item in inventory:
    print("Stock =",inventory[item])
else:
    print("Item Not Available")

11 #Nested Dictionary
students={
101:{
"Name":"Rahul",
"CGPA":8.9
},
102:{
    "Name":"Ravi",
"CGPA":8.5
}
}
print(students[101]["Name"])
print(students[102]["CGPA"])

12 #Dictionary Comprehension
numbers={x:x*x for x in range(1,11)}
print(numbers)
    
    
