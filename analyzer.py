import pandas as pd

# Load salary data
df = pd.read_csv("salaries.csv")

# Clean column names
df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

print("Salary Data:")
print(df)

# Salary stats
avg_salary = df["salary"].mean()
highest_salary = df["salary"].max()
lowest_salary = df["salary"].min()
median_salary = df["salary"].median()

# Sort by salary
top_jobs = df.sort_values(by="salary", ascending=False)

# Filter jobs above 90k
high_salary_jobs = df[df["salary"] > 90000]

# Count job titles
job_counts = df["job"].value_counts()

# Average salary by job title
salary_by_job = df.groupby("job")["salary"].mean().sort_values(ascending=False)

# Save high salary jobs to CSV
high_salary_jobs.to_csv("high_salary_jobs.csv", index=False)

# Print results
print("\nAverage Salary:", avg_salary)
print("Highest Salary:", highest_salary)
print("Lowest Salary:", lowest_salary)
print("Median Salary:", median_salary)

print("\nTop Paying Jobs:")
print(top_jobs)

print("\nJobs Above 90k:")
print(high_salary_jobs)

print("\nJob Counts:")
print(job_counts)

print("\nAverage Salary by Job Title:")
print(salary_by_job)

# Save summary to text file
with open("results.txt", "w") as file:
    file.write("SALARY ANALYSIS RESULTS\n")
    file.write("=" * 30 + "\n\n")

    file.write(f"Average Salary: ${avg_salary:,.2f}\n")
    file.write(f"Highest Salary: ${highest_salary:,.2f}\n")
    file.write(f"Lowest Salary: ${lowest_salary:,.2f}\n")
    file.write(f"Median Salary: ${median_salary:,.2f}\n\n")

    file.write("Top Paying Jobs:\n")
    file.write(top_jobs.to_string(index=False))
    file.write("\n\n")

    file.write("Jobs Above 90k:\n")
    file.write(high_salary_jobs.to_string(index=False))
    file.write("\n\n")

    file.write("Job Counts:\n")
    file.write(job_counts.to_string())
    file.write("\n\n")

    file.write("Average Salary by Job Title:\n")
    file.write(salary_by_job.to_string())

print("\nDone! Results saved to results.txt")
print("High salary jobs saved to high_salary_jobs.csv")