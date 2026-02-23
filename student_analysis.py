import pandas as pd

# Load data
data = pd.read_csv("student_data.csv")

print("----- STUDENT PERFORMANCE ANALYSIS -----\n")

# Calculate average
data["Average"] = data[["Maths", "Science", "English"]].mean(axis=1)

# Performance Category
def performance(x):
    if x < 40:
        return "At Risk"
    elif x < 75:
        return "Average"
    else:
        return "Excellent"

data["Performance"] = data["Average"].apply(performance)

print(data)

# Count categories
print("\nPerformance Summary:")
print(data["Performance"].value_counts())
