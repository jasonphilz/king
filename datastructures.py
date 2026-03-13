# list datastructures
# ordered
# indexed
# changeable



names=["Erick","Jane","Mary","Victor","Ishmael","Jasy"]
names.append("Samuel")
names.insert(1,"Joy")
print(names)
print(f"My name is {names[0]}")
names[2]="Ishmael"
print(f"My name is {names[1]}")
print(f"My name is {names[2]}")

# tuples datastructure
# ordered
# indexed
# unchangeable

country=("Kenya","Somalia","Burundi","Uganda","Tanzania")
# country[3]="Ethiopia"

print(country)
print(f"I was born in {country[2]}")

# set datastructure
# unordered
# no index

cars={"Mazda","Mercedes","Bugatti","Rolls Royce","Volvo","BMW"}
print(cars)

# dictionary datastructure
# key value pair
# mutable
staff={"name":"Erick","Age":30,"Salary":"Ksh.250,000/="}
print(f"Employee name is {staff['name']}")
print(f"Employee age is {staff['Age']}")
print(f"Employee's salary is {staff['Salary']}")


