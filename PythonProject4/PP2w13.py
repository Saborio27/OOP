import numpy as np
import matplotlib.pyplot as plt


x = np.array(["c1", "c2", "c3", "c4", "c5"])
y = np.array ([80, 100, 62, 76, 92])

plt.xlabel ("Courses")
plt.ylabel ("Grades")
plt.plot (x, y)
plt.show()

plt.scatter (x, y)
plt.show()

mylabels = ["Bible", "OOP", "Calculus", "English" , "Gateway"]

