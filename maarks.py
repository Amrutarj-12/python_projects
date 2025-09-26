import pandas as pd
import matplotlib.pyplot as plt

# ---------------------------
# Step 1: Create Sample Dataset
# ---------------------------
data = {
    "Student": ["Amruta", "Ravi", "Sneha", "Kiran", "Manoj"],
    "Maths": [85, 78, 92, 65, 88],
    "Science": [90, 82, 85, 70, 95],
    "English": [88, 76, 80, 72, 85],
    "Computer": [95, 89, 94, 75, 90]
}

df = pd.DataFrame(data)
print("📊 Student Marks Data:")
print(df)

# ---------------------------
# Step 2: Subject-wise Averages
# ---------------------------
print("\n📌 Subject-wise Average Marks:")
print(df.mean(numeric_only=True))

# ---------------------------
# Step 3: Find Toppers
# ---------------------------
df["Total"] = df[["Maths", "Science", "English", "Computer"]].sum(axis=1)
df["Percentage"] = df["Total"] / 4

topper = df.loc[df["Percentage"].idxmax()]
print("\n🏆 Class Topper:")
print(topper[["Student", "Percentage"]])

# ---------------------------
# Step 4: Visualization
# ---------------------------

# Subject-wise Average Marks (Bar Chart)
df.mean(numeric_only=True).plot(kind="bar", title="Subject-wise Average Marks", color="skyblue")
plt.ylabel("Average Marks")
plt.show()

# Student-wise Performance (Line Graph)
df.set_index("Student")[["Maths", "Science", "English", "Computer"]].T.plot(kind="line", marker="o")
plt.title("Student-wise Performance Trends")
plt.ylabel("Marks")
plt.xlabel("Subjects")
plt.legend(title="Students")
plt.show()

# Topper Highlight (Pie Chart of Marks Distribution)
plt.pie(topper[["Maths", "Science", "English", "Computer"]],
        labels=["Maths", "Science", "English", "Computer"],
        autopct="%1.1f%%", startangle=140)
plt.title(f"{topper['Student']}'s Marks Distribution")
plt.show()