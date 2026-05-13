#Bar Chart
import matplotlib.pyplot as mlt
product=['Sweet','Namkeen','Chocolate','Burger']
sales=[1000,1500,800,1200]
mlt.bar(product,sales,color='orange',label="2025 Sales")
mlt.xlabel('Product')
mlt.ylabel('Sales')
mlt.title('Product Sales Data')
mlt.legend()
mlt.show()
#Pei Chart
import matplotlib.pyplot as mlt
state=['North','East','West',"South"]
profit=[1000,2000,2500,3500]
mlt.pie(profit,labels=state,colors=['gold','skyblue','lightgreen','coral'],autopct='%1.1f%%')
mlt.title("Profit in 2025 by States")
mlt.show()
#Histogram Chart
import matplotlib.pyplot as mlt
score=[100,76,89,37,20,90,80,50,30,50,10,50,20,40,60,70,75,78,94,68,86,97,78]
mlt.hist(score,bins=5,color='purple',edgecolor="black")
mlt.xlabel('Score Range')
mlt.ylabel('Number of Student')
mlt.show()