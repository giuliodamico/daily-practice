-- Title: Second highest salary
-- Date: 2026-12-18
-- Category: sql
-- Source: https://leetcode.com/problems/second-highest-salary/
-- Difficulty: Medium
--
-- Problem: Return the second highest distinct salary, or NULL if it does not exist.
--
-- Approach: MAX over salaries below the overall MAX. The aggregate returns NULL
-- when no row passes the filter, which covers the edge case.

SELECT MAX(salary) AS SecondHighestSalary
FROM Employee
WHERE salary < (SELECT MAX(salary) FROM Employee);