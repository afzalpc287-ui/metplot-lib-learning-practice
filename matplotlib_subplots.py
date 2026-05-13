#Subplot
import matplotlib.pyplot as mlt
x=[1,2,3,4,5]
y=[10,20,25,30,35]
mlt.subplot(1,2,1)
mlt.plot(x,y,color='blue',marker='*')
mlt.title('Line Chart')
mlt.grid(color='black',linestyle=':')
mlt.subplot(1,2,2)
mlt.bar(x,y)
mlt.title('Bar Chart')
mlt.suptitle('Comparison Line and Bar Chart')
mlt.tight_layout()
mlt.show()
#2ND type of code for same performance
import matplotlib.pyplot as mlt
fig, ax=mlt.subplots(1,2,figsize=(10,5))
x=[1,2,3,4,5]
y=[10,20,25,30,35]
ax[0].plot(x,y,marker='o')
ax[0].set_title('Line Chart')
ax[0].grid(color='black',linestyle=':',linewidth=1)
ax[1].bar(x,y)
ax[1].set_title('Bar Chart')
fig.suptitle('Comparison Line and Bar Chart')
mlt.tight_layout()
mlt.show()
