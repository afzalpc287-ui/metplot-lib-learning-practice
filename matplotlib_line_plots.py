#Normal chart
import matplotlib.pyplot as plt
x=[1,2,3,4]
y=[10,20,15,25]
plt.plot(x,y)
plt.show()
#second example
import matplotlib.pyplot as plt
x=['MON','TUE','WED','THU','FRI','SAT','SUN']#x-Axis
y=[10,25,7,40,20,35,60]
plt.plot(x,y)
plt.title('Bakery Sales Data of Cake')
plt.xlabel('Day of Week')
plt.ylabel('Sales By Days')
plt.show()
#All Functions use Chart
import matplotlib.pyplot as mlt
month=[1,2,3,4]
sales=[2000,2400,1600,1500]
mlt.plot(month,sales,color='blue',linestyle='--',linewidth=2,marker='o',label="2025 Sales Data")
mlt.title('Monthly Sales Data Report')
mlt.xlabel('Month')
mlt.ylabel('Sales')
mlt.legend(loc='upper left',fontsize=12)
mlt.grid(color='black',linestyle=':',linewidth=1)
mlt.xlim(1,4)
mlt.ylim(0,3000)
mlt.xticks([1,2,3,4],['M1','M2','M3','M4'])
mlt.show()
