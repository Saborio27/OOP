
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data01.csv")

# Question 1
print("Question 1:")
median_value = df["median_house_value"].median()
print("Median house value:", median_value)

# Question 2
print("Question 2:")
rooms_count = (df["total_rooms"] < 500).sum()
median_rooms = df["total_rooms"].median()

print("Number of entries with less than 500 rooms:", rooms_count)
print("Median of total rooms:", median_rooms)

df.loc[df["total_rooms"] < 500, "total_rooms"] = median_rooms

print("Remaining entries with less than 500 rooms:",
      (df["total_rooms"] < 500).sum())

# Question 3
print("Question 3:")
young_houses = df[df["housing_median_age"] < 25]
print(young_houses.to_string())
print("Total rows:", len(young_houses))

# Question 4
plt.scatter(df["median_income"], df["median_house_value"])
plt.xlabel("Median Income")
plt.ylabel("Median House Value")
plt.title("Median Income vs Median House Value")
plt.show()
