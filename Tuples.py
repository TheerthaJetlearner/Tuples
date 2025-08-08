h = (13,"panda")

#packing
address = ("Fairfield", "Oxford","Purely","Switzerland")
#unpacking
neighbourhood, city, county, country = address
print(city)
print(address)
for i in address:
    print(i,end = " ")
print("\n")
print(country)

j = 12, 13, 2025, "September"
print(j)

d = ((1,2,3,4),(5,6,7,8))
print(d[0][2])
print(d[1][2])

#slicing
mytuple = ('T','h','e','e','r','t','h','a')
print(mytuple[0:5])
