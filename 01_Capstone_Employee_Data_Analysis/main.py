import pandas as pd

def main():
    employees = pd.read_csv("employee_data.csv")

    print("\n--- Employee Dataset ---")
    print(employees)

    average_salary = employees["Salary"].mean()
    print(f"\nAverage Salary: {average_salary:.2f}")

    department_count = employees["Department"].value_counts()
    print("\nEmployee Count by Department:")
    print(department_count)

    try:
        threshold = float(input("\nEnter salary threshold: "))
    except ValueError:
        print("Please enter a valid number.")
        return

    high_salary_employees = employees[employees["Salary"] > threshold]

    print("\nEmployees earning above the threshold:")
    print(high_salary_employees)

    high_salary_employees.to_csv("high_salary_employees.csv", index=False)
    print("\nFiltered results saved to high_salary_employees.csv")

if __name__ == "__main__":
    main()
