#Scatter Plot
import matplotlib.pyplot as mlt
study_hours=[1,2,3,4,5,6,7,8]
exam_score=[50,55,60,65,70,75,80,85]
mlt.scatter(study_hours,exam_score,color='blue',marker='*',label='score performance')
mlt.grid(color='black',linestyle=':',linewidth=1)
mlt.xlabel("Study Hours")
mlt.ylabel("Exam Score")
mlt.title("Relationship Between Exam Score and Study Hours")
mlt.legend()
mlt.show()
#Scatter between two data
import matplotlib.pyplot as mlt
mlt.scatter([1,2,3,4,5,6,7,8],[50,55,60,65,70,75,80,85],color='blue',marker='*',label='Class A')
mlt.scatter([1,2,3,4,5,6,7,8],[20,25,30,35,40,55,60,70],color='orange',marker='o',label='Class B')
mlt.grid(color='black',linestyle=':',linewidth=1)
mlt.xlabel("Study Hours")
mlt.ylabel("Exam Score")
mlt.title("Comperison Between Score of Two Section")
mlt.legend()
mlt.show()