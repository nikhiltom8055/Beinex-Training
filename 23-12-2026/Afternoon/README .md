# Employees Database – Afternoon Practical Assignment

## Objective
Use the Employees sample database in PostgreSQL to practise joins, aggregate functions, grouping, filtering, window functions and subqueries.

## Database structure
The queries use the `employees` schema:
- `employee`: employee details.
- `department`: department IDs and names.
- `department_employee`: employee-to-department assignments and effective dates.
- `salary`: salary history and effective dates.
- `department_manager`: manager assignment history.
- `title`: job-title history.

Main relationships:
- `employee.id = department_employee.employee_id`
- `department.id = department_employee.department_id`
- `employee.id = salary.employee_id`

## Running the queries in DBeaver
1. Connect to the **employees** database
2. Open a SQL Editor tab for that connection.
3. Open `employees_afternoon_queries.sql`.
4. Select one complete query and press **Ctrl + Enter**.
5. Check the result grid and execution status.
6. Take a screenshot showing both the query and its result.
7. Verified output screenshots are saved in the `Outputs/` folder and embedded below.

## Query explanations

### 1. Employee details with department names
Joins the employee, department_employee and department tables. The date filter keeps department assignments valid today.
**Purpose:** Display each employee with their current department.
Screenshot: `Outputs/Screenshot 2026-12-23 134449.png`

![Employee details with department names](Outputs/Screenshot%202026-12-23%20134449.png)

### 2. Average salary for each department
Joins current department assignments with current salary records. `AVG()` calculates the average and `GROUP BY` produces one result per department.
**Purpose:** Compare current average salaries by department.
Screenshot: `Outputs/Screenshot 2026-12-23 134512.png`

![Average salary for each department](Outputs/Screenshot%202026-12-23%20134512.png)

### 3. Highest-paid employee in each department
The CTE selects current salary and department records. `ROW_NUMBER()` ranks employees from highest salary to lowest within each department. The outer query keeps rank 1.
**Purpose:** Find the highest-paid current employee in each department. If salaries tie, this version returns one employee.
Screenshot: `Outputs/Screenshot 2026-12-23 140005.png`

![Highest-paid employee in each department](Outputs/Screenshot%202026-12-23%20140005.png)

### 4. Number of employees in each department
`COUNT()` counts employees with current department assignments.
**Purpose:** Show the current employee count for each department.
Screenshot: `Outputs/Screenshot 2026-12-23 134715.png`

![Number of employees in each department](Outputs/Screenshot%202026-12-23%20134715.png)

### 5. Departments with more than five employees
Groups current department assignments and uses `HAVING` to keep departments with more than five employees.
**Purpose:** Identify departments whose current headcount exceeds five.
Screenshot: `Outputs/Screenshot 2026-12-23 134731.png`

![Departments with more than five employees](Outputs/Screenshot%202026-12-23%20134731.png)

### 6. Employees earning above average salary
The subquery calculates the overall average current salary; the outer query returns employees earning more than that average.
**Purpose:** Find employees whose current salary is above the overall current average.
Screenshot: `Outputs/Screenshot 2026-12-23 134748.png`

![Employees earning above average salary](Outputs/Screenshot%202026-12-23%20134748.png)

## Important date note
The dataset contains historical records. `CURRENT_DATE BETWEEN from_date AND to_date` selects records valid today. Some versions of this sample database may not contain records extending to today's date. If queries return no rows, inspect the date ranges and confirm with your trainer how the assignment expects "latest applicable" records to be interpreted. Do not silently remove the date filters.

## Repository structure
```text
Afternoon/
├── employees_afternoon_queries.sql
├── learning_notes.docx
├── README.md
└── Outputs/
    ├── Screenshot 2026-12-23 134449.png  # 1. Employee details with department names
    ├── Screenshot 2026-12-23 134512.png  # 2. Average salary by department
    ├── Screenshot 2026-12-23 134715.png  # 4. Employee count by department
    ├── Screenshot 2026-12-23 134731.png  # 5. Departments with > 5 employees
    ├── Screenshot 2026-12-23 134748.png  # 6. Employees earning above average salary
    └── Screenshot 2026-12-23 140005.png  # 3. Highest-paid employee per department
```

