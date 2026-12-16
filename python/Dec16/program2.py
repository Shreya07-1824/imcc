import numpy as np
import matplotlib.pyplot as plt

#student Names
students=np.array(["Charu","Bharat","Swara","Ashish","Rohan"])

#marks
marks=np.array([[78,85,94,82],[89,35,96,79],[63,65,28,69],[56,38,71,63],[86,69,76,89]])

subjects=["Python","DSA","ADBMS","NT"]
print(marks)
print(subjects)

#calculate subject wise average
sub_avg=marks.mean(axis=0)
print(sub_avg)

#calculate student wise average
std_avg=marks.mean(axis=1)
print(std_avg)

#line graph-subject wise average
# plt.plot(subjects, sub_avg, color="purple", marker="*", linestyle="-", linewidth=2, markersize=8)
# plt.title("Subject-wise Average Marks")
# plt.xlabel("Subjects")
# plt.ylabel("Average Marks")
# plt.grid(True)  # Optional: adds a clean background grid
# plt.show()

# #bar chart
# plt.bar(students, std_avg, color=["purple","blue","pink","maroon"])
# plt.title("Student-wise Average Marks")
# plt.xlabel("Students")
# plt.ylabel("Average Marks")
# plt.ylim(0,100)
# plt.grid(axis="y")  # Optional: adds a clean background grid
# plt.show()

#multiple line plotes
plt.plot(subjects,marks[0],marker="o",label="Charu")
plt.plot(subjects,marks[1],marker="s",label="Bharat")
plt.plot(subjects,marks[2],marker="^",label="Swara")
plt.plot(subjects,marks[3],marker="d",label="Ashish")
plt.plot(subjects,marks[4],marker="*",label="Rohan")

plt.title("subject wise student performance")
plt.xlabel("subjects")
plt.ylabel("marks")

plt.legend()
plt.grid(True)
plt.ylim(0,100)
plt.show()