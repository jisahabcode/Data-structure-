#Dictionary in python

d={} #dec of dict
print(type(d))

mydetail = {"Name":"Jisahab Patel","Age" : 19,"Clg-sem":"2nd sem student"}
print("\n",mydetail)

d1={10:100,20:200,30:300}
del d1[30] #deleting
#print(help(dict))
print("\n",d1)

#Practice on Dict ---
#Q1) WA py script to merge two py dict
"\n"
di1={10:100,20:200,30:300}
di2={40:400,50:500,60:600}
for i in di2:
         di1[i] = di2[i]
print("\n",di1)

#Q2) WAPP to Sum All the value in a dict
d1={50:500,60:600,70:700}
sum=0
for i in d1:
    sum =sum+d1[i]
print(f"The Total Sum of dict is : ",sum)
