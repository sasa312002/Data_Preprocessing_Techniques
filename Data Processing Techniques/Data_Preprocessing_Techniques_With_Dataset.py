students = pd.read_csv("/content/drive/MyDrive/StudentsPerformance.csv")

extra_info = pd.DataFrame({
    "StudentID": range(1, len(students)+1),
    "School": ["School A" if i % 2 == 0 else "School B" for i in range(1, len(students)+1)],
    "AttendanceRate": [round(80 + (i % 20), 2) for i in range(1, len(students)+1)]
})

students["StudentID"] = range(1, len(students)+1)


merged_df = pd.merge(students, extra_info, on="StudentID")

print("After Data Integration:\n", merged_df.head())

