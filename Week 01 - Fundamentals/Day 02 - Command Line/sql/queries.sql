
-- Day 02: Insert Expenses

INSERT INTO expenses
    (id, expense_name, category, amount, expense_date)
VALUES
    (1, 'Lunch', 'Food', 850, '2026-12-01'),
    (2, 'Bus', 'Transport', 200, '2026-12-01'),
    (3, 'Coffee', 'Food', 350, '2026-12-01'),
    (4, 'Internet', 'Bills', 1500, '2026-12-01'),
    (5, 'Shopping', 'Personal', 2000, '2026-12-01');


-- Basic SELECT Queries

SELECT * FROM expenses WHERE category = 'Food';

SELECT * FROM expenses WHERE amount > 500;

SELECT * FROM expenses ORDER BY amount DESC;

SELECT * FROM expenses LIMIT 3;


-- UPDATE Operations

UPDATE expenses
SET amount = 950
WHERE id = 1;

UPDATE expenses
SET category = 'Shopping'
WHERE id = 5;


-- DELETE Operation

DELETE FROM expenses WHERE id = 3;


-- Advanced Filtering

SELECT * FROM expenses
WHERE category IN ('Food', 'Bills');

SELECT * FROM expenses
WHERE amount BETWEEN 500 AND 2000;

SELECT * FROM expenses
WHERE expense_name LIKE '%0%';


-- Sorting

SELECT * FROM expenses ORDER BY id;
