
-- ==========================================
-- SQL BASICS PRACTICE
-- Database: company_db
-- Table: sql_practice_employees
-- ==========================================


-- 1. CREATE TABLE
-- Creates a table with employee details.
-- SERIAL automatically generates ID values.
-- PRIMARY KEY uniquely identifies each employee.

CREATE TABLE sql_practice_employees (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100),
    age INTEGER,
    department VARCHAR(50),
    salary DECIMAL(10,2)
);


-- 2. INSERT
-- Inserts multiple employee records into the table.

INSERT INTO sql_practice_employees
(name, age, department, salary)
VALUES
('Nikhil', 23, 'IT', 25000.00),
('Arun', 24, 'HR', 30000.00),
('Rahul', 25, 'Finance', 35000.00),
('Anu', 22, 'Marketing', 28000.00),
('Meera', 26, 'IT', 40000.00),
('John', 24, 'HR', 32000.00);


-- 3. SELECT
-- Displays all records and columns from the table.

SELECT * FROM sql_practice_employees;


-- 4. SELECT SPECIFIC COLUMNS
-- Displays only employee names and salaries.

SELECT name, salary
FROM sql_practice_employees;


-- 5. WHERE
-- Filters employees whose salary is greater than 30000.

SELECT *
FROM sql_practice_employees
WHERE salary > 30000;


-- 6. WHERE WITH AND
-- Displays employees older than 22
-- AND earning more than 25000.

SELECT *
FROM sql_practice_employees
WHERE age > 22 AND salary > 25000;


-- 7. ORDER BY ASC
-- Sorts employees by salary from lowest to highest.

SELECT *
FROM sql_practice_employees
ORDER BY salary ASC;


-- 8. ORDER BY DESC
-- Sorts employees by salary from highest to lowest.

SELECT *
FROM sql_practice_employees
ORDER BY salary DESC;


-- 9. DISTINCT
-- Displays unique department names without duplicates.

SELECT DISTINCT department
FROM sql_practice_employees;


-- 10. LIMIT
-- Displays only the first three employee records.

SELECT *
FROM sql_practice_employees
LIMIT 3;


-- 11. UPDATE
-- Changes Nikhil's salary to 28000.
-- WHERE ensures only Nikhil's record is updated.

UPDATE sql_practice_employees
SET salary = 28000.00
WHERE name = 'Nikhil';


-- 12. DELETE
-- Deletes John's record from the table.
-- WHERE ensures only John's record is deleted.

DELETE FROM sql_practice_employees
WHERE name = 'John';


-- 13. FINAL SELECT
-- Displays the updated table after UPDATE and DELETE.

SELECT * FROM sql_practice_employees;


-- 14. ADD COLUMN
-- Adds an email column to the existing table.

ALTER TABLE sql_practice_employees
ADD COLUMN email VARCHAR(150);


-- 15. UPDATE NEW COLUMN
-- Adds email addresses to employee records.

UPDATE sql_practice_employees
SET email = 'nikhil@example.com'
WHERE name = 'Nikhil';

UPDATE sql_practice_employees
SET email = 'arun@example.com'
WHERE name = 'Arun';


-- 16. FINAL VIEW
-- Displays all employee details, including email.

SELECT * FROM sql_practice_employees;

