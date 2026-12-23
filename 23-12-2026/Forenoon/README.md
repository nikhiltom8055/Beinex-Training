# SQL Intermediate – Forenoon Practice

## Overview
Practice work covering table creation with primary and foreign keys, aggregate functions, `GROUP BY`, `HAVING`, SQL joins (`INNER`, `LEFT`, `RIGHT`, `FULL OUTER`), and subqueries using PostgreSQL.

## Files
- `sql_practice.sql` – table setup, sample data, and executable practice queries.
- `learning notes.docx` – explanations and purpose of each concept.
- `Outputs/` – verified DBeaver query execution and output screenshots.

## Environment
- PostgreSQL
- Database: `company_db`
- SQL client: DBeaver

## Query explanations and screenshots

Each query from `sql_practice.sql` was executed in DBeaver against `company_db`, verified, and linked below from `Outputs/`.

| # | Topic | Purpose | Verified Output | Screenshot file |
|---|---|---|---|---|
| 1 | Create tables (Primary & Foreign Keys) | Create `departments` and `employees` with `PRIMARY KEY` and `FOREIGN KEY` constraints. | Updated Rows: `0` | `Outputs/Screenshot 2026-12-23 093757.png` |
| 2 | Insert sample data | Insert 4 departments and 5 employees into the tables. | Updated Rows: `9` | `Outputs/Screenshot 2026-12-23 093824.png` |
| 3a | View table data – `employees` | Display all rows from `employees`. | 5 rows (`101`–`105`) | `Outputs/Screenshot 2026-12-23 093842.png` |
| 3b | View table data – `departments` | Display all rows from `departments`. | 4 rows (`1`–`4`) | `Outputs/Screenshot 2026-12-23 093847.png` |
| 4a | Aggregate – `COUNT(*)` | Count total employees. | `5` | `Outputs/Screenshot 2026-12-23 093921.png` |
| 4b | Aggregate – `SUM(salary)` | Calculate total salary expense. | `158000` | `Outputs/Screenshot 2026-12-23 093927.png` |
| 4c | Aggregate – `AVG(salary)` | Calculate average employee salary. | `31600.00` | `Outputs/Screenshot 2026-12-23 093936.png` |
| 4d | Aggregate – `MIN(salary)` | Find the lowest employee salary. | `25000` | `Outputs/Screenshot 2026-12-23 093947.png` |
| 4e | Aggregate – `MAX(salary)` | Find the highest employee salary. | `40000` | `Outputs/Screenshot 2026-12-23 093956.png` |
| 5 | `GROUP BY` | Count employees per `department_id`. | `3: 1`, `2: 2`, `1: 2` | `Outputs/Screenshot 2026-12-23 094016.png` |
| 6 | `HAVING` | Filter departments with more than one employee (`COUNT(*) > 1`). | `2: 2`, `1: 2` | `Outputs/Screenshot 2026-12-23 094040.png` |
| 7 | `INNER JOIN` | Show employees matched with their department names. | 5 rows | `Outputs/Screenshot 2026-12-23 094118.png` |
| 8 | `LEFT JOIN` | Show all employees and matching department names. | 5 rows | `Outputs/Screenshot 2026-12-23 094132.png` |
| 9 | `RIGHT JOIN` | Show all departments, including `Marketing` with no employees. | 6 rows | `Outputs/Screenshot 2026-12-23 094146.png` |
| 10 | `FULL OUTER JOIN` | Show all rows from both tables, matching where possible. | 6 rows | `Outputs/Screenshot 2026-12-23 094206.png` |
| 11 | Subquery – above average salary | Find employees earning above `AVG(salary)`. | `Rahul` (`35000`), `Meera` (`40000`) | `Outputs/Screenshot 2026-12-23 094223.png` |
| 12 | Subquery – highest salary | Find the employee(s) earning `MAX(salary)`. | `Meera` (`40000`) | `Outputs/Screenshot 2026-12-23 094235.png` |

---

### 1. Create Tables (Primary & Foreign Keys)
![Create tables](Outputs/Screenshot%202026-12-23%20093757.png)

### 2. Insert Sample Data
![Insert sample data](Outputs/Screenshot%202026-12-23%20093824.png)

### 3. View Table Data
**`employees` table:**
![View employees table](Outputs/Screenshot%202026-12-23%20093842.png)

**`departments` table:**
![View departments table](Outputs/Screenshot%202026-12-23%20093847.png)

### 4. Aggregate Functions
**Count employees (`COUNT(*)`):**
![COUNT aggregate](Outputs/Screenshot%202026-12-23%20093921.png)

**Total salary (`SUM`):**
![SUM aggregate](Outputs/Screenshot%202026-12-23%20093927.png)

**Average salary (`AVG`):**
![AVG aggregate](Outputs/Screenshot%202026-12-23%20093936.png)

**Minimum salary (`MIN`):**
![MIN aggregate](Outputs/Screenshot%202026-12-23%20093947.png)

**Maximum salary (`MAX`):**
![MAX aggregate](Outputs/Screenshot%202026-12-23%20093956.png)

### 5. `GROUP BY`
![GROUP BY department_id](Outputs/Screenshot%202026-12-23%20094016.png)

### 6. `HAVING`
![HAVING COUNT greater than 1](Outputs/Screenshot%202026-12-23%20094040.png)

### 7. `INNER JOIN`
![INNER JOIN](Outputs/Screenshot%202026-12-23%20094118.png)

### 8. `LEFT JOIN`
![LEFT JOIN](Outputs/Screenshot%202026-12-23%20094132.png)

### 9. `RIGHT JOIN`
![RIGHT JOIN](Outputs/Screenshot%202026-12-23%20094146.png)

### 10. `FULL OUTER JOIN`
![FULL OUTER JOIN](Outputs/Screenshot%202026-12-23%20094206.png)

### 11. Subquery – Above Average Salary
![Subquery above average salary](Outputs/Screenshot%202026-12-23%20094223.png)

### 12. Subquery – Highest Salary
![Subquery highest salary](Outputs/Screenshot%202026-12-23%20094235.png)

## How to run
1. Connect DBeaver to `company_db`.
2. Open and execute `sql_intermediate_simple_practice.sql` from top to bottom.
3. Review the query results and compare with the verified outputs in `Outputs/`.
4. Commit and push the SQL script, learning notes, README, and `Outputs/` screenshots to GitHub.

## Learning outcome
Practiced SQL aggregate functions, grouping, filtering groups, relational keys (`PRIMARY KEY` and `FOREIGN KEY`), four join types (`INNER`, `LEFT`, `RIGHT`, `FULL OUTER`), and subqueries.
