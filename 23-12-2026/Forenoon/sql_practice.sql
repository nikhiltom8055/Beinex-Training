-- ============================================
-- SIMPLE SQL INTERMEDIATE PRACTICE
-- Database: company_db
-- Tool: DBeaver / PostgreSQL
-- Topics: Aggregate Functions, GROUP BY, HAVING,
--         Primary Key, Foreign Key, JOINs, Subqueries
-- ============================================

-- 1. CREATE TABLES

CREATE TABLE departments (
    department_id INT PRIMARY KEY,
    department_name VARCHAR(50)
);

CREATE TABLE employees (
    employee_id INT PRIMARY KEY,
    employee_name VARCHAR(50),
    salary INT,
    department_id INT,
    FOREIGN KEY (department_id)
        REFERENCES departments(department_id)
);

-- 2. INSERT SAMPLE DATA

INSERT INTO departments VALUES
(1, 'IT'),
(2, 'HR'),
(3, 'Finance'),
(4, 'Marketing');

INSERT INTO employees VALUES
(101, 'Nikhil', 25000, 1),
(102, 'Arun', 30000, 2),
(103, 'Rahul', 35000, 1),
(104, 'Anu', 28000, 3),
(105, 'Meera', 40000, 2);

-- 3. VIEW TABLE DATA

SELECT * FROM departments;
SELECT * FROM employees;

-- 4. AGGREGATE FUNCTIONS

-- Count employees
SELECT COUNT(*) AS total_employees
FROM employees;

-- Calculate total salary
SELECT SUM(salary) AS total_salary
FROM employees;

-- Calculate average salary
SELECT AVG(salary) AS average_salary
FROM employees;

-- Find minimum salary
SELECT MIN(salary) AS minimum_salary
FROM employees;

-- Find maximum salary
SELECT MAX(salary) AS maximum_salary
FROM employees;

-- 5. GROUP BY

-- Count employees in each department
SELECT department_id, COUNT(*) AS employee_count
FROM employees
GROUP BY department_id;

-- 6. HAVING

-- Show departments with more than one employee
SELECT department_id, COUNT(*) AS employee_count
FROM employees
GROUP BY department_id
HAVING COUNT(*) > 1;

-- 7. INNER JOIN

SELECT employees.employee_name, departments.department_name
FROM employees
INNER JOIN departments
ON employees.department_id = departments.department_id;

-- 8. LEFT JOIN

SELECT employees.employee_name, departments.department_name
FROM employees
LEFT JOIN departments
ON employees.department_id = departments.department_id;

-- 9. RIGHT JOIN

SELECT employees.employee_name, departments.department_name
FROM employees
RIGHT JOIN departments
ON employees.department_id = departments.department_id;

-- 10. FULL OUTER JOIN

SELECT employees.employee_name, departments.department_name
FROM employees
FULL OUTER JOIN departments
ON employees.department_id = departments.department_id;

-- 11. SUBQUERY: Employees earning above average salary

SELECT *
FROM employees
WHERE salary > (
    SELECT AVG(salary)
    FROM employees
);

-- 12. SUBQUERY: Employee(s) earning the highest salary

SELECT *
FROM employees
WHERE salary = (
    SELECT MAX(salary)
    FROM employees
);

-- ============================================
-- END OF SIMPLE SQL INTERMEDIATE PRACTICE
-- ============================================
