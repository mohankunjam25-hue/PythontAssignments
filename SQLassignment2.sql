-- (1) Everyone in HR
SELECT *
FROM employees
WHERE department = 'HR';
-- Row count: ______


-- (2) Salary above 45000 in Sales or IT
SELECT *
FROM employees
WHERE salary > 45000
  AND department IN ('Sales', 'IT');
-- Row count: ______


-- (3) Names containing the letter 'e'
SELECT *
FROM employees
WHERE name LIKE '%e%';
-- Row count: ______


-- (4) Salary from 36000 to 52000, sorted high to low
SELECT *
FROM employees
WHERE salary BETWEEN 36000 AND 52000
ORDER BY salary DESC;
-- Row count: ______


-- (5) The 4 lowest salaries
SELECT *
FROM employees
ORDER BY salary ASC
LIMIT 4;
-- Row count: 4 (or fewer if there are fewer than 4 employees)


-- (6) People not in Pune, sorted by city then name
SELECT *
FROM employees
WHERE city <> 'Pune'
ORDER BY city ASC, name ASC;
-- Row count: ______
