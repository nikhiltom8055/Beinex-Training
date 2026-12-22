--Create DB

CREATE DATABASE company_db;

--Create table
CREATE TABLE employees (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100),
    age INTEGER,
    department VARCHAR(50),
    salary DECIMAL(10,2)
);

-- verify table contents
SELECT * FROM employees;