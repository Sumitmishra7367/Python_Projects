import pandas as pd

# Step 1: Load CSV
df = pd.read_csv("student_marks.csv")

# Step 2: Convert marks columns to numbers (in case they are strings)
df[["Math", "Science", "English"]] = df[["Math", "Science", "English"]].astype(int)

# Step 3: Average marks
df["Average"] = df[["Math", "Science", "English"]].mean(axis=1)

# Step 4: Topper
topper = df.loc[df["Average"].idxmax(), "Name"]

# Step 5: Pass/Fail (33 marks passing)
df["Result"] = df[["Math", "Science", "English"]].apply(
    lambda row: "Pass" if all(row >= 33) else "Fail", axis=1
)

# Step 6: Print report
print("\nFinal Report:\n", df)
print("\nTopper:", topper)

# Step 7: Save report
df.to_csv("student_report.csv", index=False)
print("\nReport saved as student_report.csv ✅")
