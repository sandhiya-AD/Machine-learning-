from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
#height#weight#age#glucose#blood pressure
X = [[150,45,20,90,70],      #0         
     [153,53,22,92,75],     #0
     [158,41,35,180,79],    #0
     [165,84,82,110,90],    #1
     [178,67,40,111,89],    #0
     [162,77,21,89,89],     #0
     [189,69,72,78,91],     #1
     [153,53,52,92,75],     #1
     [158,41,35,180,79],    #0
     [165,84,30,110,90],    #0
     [178,67,60,111,89],    #1
     [162,77,21,89,89],     #0
     [189,69,52,78,91],     #1
     [153,53,22,92,75],     #0
     [158,41,35,180,79],    #0
     [165,84,30,110,90],    #0
     [178,67,50,111,89],    #1
     [162,77,21,89,89],     #0      
     [189,69,52,78,91],     #1
     [153,53,22,92,75],     #0
     [158,41,35,180,79],    #0
     [165,84,89,110,90],   #1 
     ]
Y = [0,0,0,1,0,0,1,1,0,0,1,0,1,0,0,0,1,0,1,0,0,1]
model=LogisticRegression()
model.fit(X,Y)
X_train,X_test,Y_train,Y_test=train_test_split(X,Y,test_size=0.2)
model=LogisticRegression()
model.fit(X_train,Y_train)
accuracy = model.score(X_test,Y_test)
print("Accuracy:",accuracy)
print("PATIENT DETAILS")
height=int(input("Enter height:"))
weight=int(input("Enter weight:"))
age=int(input("Enter age:"))
glucose=int(input("Enter glucose level:"))
blood_pressure=int(input("Enter blood pressure:"))
result = model.predict([[height,weight,age,glucose,blood_pressure]])
if result[0] == 1:
  print("Possible disease detected")
else:
  print("No disease predicted")