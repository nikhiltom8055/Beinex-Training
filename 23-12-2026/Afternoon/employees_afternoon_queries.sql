

-- 1. Employee details with their current department names
SELECT e.id AS employee_id, e.first_name, e.last_name, d.dept_name
FROM employees.employee e
JOIN employees.department_employee de ON e.id = de.employee_id
JOIN employees.department d ON de.department_id = d.id
WHERE CURRENT_DATE BETWEEN de.from_date AND de.to_date
ORDER BY e.id;

-- 2. Average current salary for each department
SELECT d.dept_name, ROUND(AVG(s.amount), 2) AS average_salary
FROM employees.department_employee de
JOIN employees.department d ON de.department_id = d.id
JOIN employees.salary s ON de.employee_id = s.employee_id
WHERE CURRENT_DATE BETWEEN de.from_date AND de.to_date
  AND CURRENT_DATE BETWEEN s.from_date AND s.to_date
GROUP BY d.dept_name
ORDER BY d.dept_name;

-- 3. Highest-paid current employee in each department
-- Returns one employee per department if multiple employees tie.
WITH current_salaries AS (
    SELECT de.department_id, de.employee_id, s.amount
    FROM employees.department_employee de
    JOIN employees.salary s ON de.employee_id = s.employee_id
    WHERE CURRENT_DATE BETWEEN de.from_date AND de.to_date
      AND CURRENT_DATE BETWEEN s.from_date AND s.to_date
),
ranked_employees AS (
    SELECT department_id, employee_id, amount,
           ROW_NUMBER() OVER (
               PARTITION BY department_id
               ORDER BY amount DESC, employee_id
           ) AS salary_rank
    FROM current_salaries
)
SELECT d.dept_name, e.id AS employee_id, e.first_name, e.last_name,
       r.amount AS highest_salary
FROM ranked_employees r
JOIN employees.employee e ON r.employee_id = e.id
JOIN employees.department d ON r.department_id = d.id
WHERE r.salary_rank = 1
ORDER BY d.dept_name;

-- 4. Number of current employees in each department
SELECT d.dept_name, COUNT(DISTINCT de.employee_id) AS employee_count
FROM employees.department d
JOIN employees.department_employee de ON d.id = de.department_id
WHERE CURRENT_DATE BETWEEN de.from_date AND de.to_date
GROUP BY d.dept_name
ORDER BY d.dept_name;

-- 5. Departments with more than five current employees
SELECT d.dept_name, COUNT(DISTINCT de.employee_id) AS employee_count
FROM employees.department d
JOIN employees.department_employee de ON d.id = de.department_id
WHERE CURRENT_DATE BETWEEN de.from_date AND de.to_date
GROUP BY d.dept_name
HAVING COUNT(DISTINCT de.employee_id) > 5
ORDER BY employee_count DESC;

-- 6. Current employees earning above the overall average current salary
WITH current_salaries AS (
    SELECT de.employee_id, s.amount
    FROM employees.department_employee de
    JOIN employees.salary s ON de.employee_id = s.employee_id
    WHERE CURRENT_DATE BETWEEN de.from_date AND de.to_date
      AND CURRENT_DATE BETWEEN s.from_date AND s.to_date
)
SELECT e.id AS employee_id, e.first_name, e.last_name,
       cs.amount AS current_salary
FROM current_salaries cs
JOIN employees.employee e ON cs.employee_id = e.id
WHERE cs.amount > (SELECT AVG(amount) FROM current_salaries)
ORDER BY cs.amount DESC;
