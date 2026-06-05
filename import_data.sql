-- Historical Expense Data - Run in SQL Developer/SQL*Plus
-- Copy and paste all of these INSERT statements, then COMMIT;

INSERT INTO expenses (expense_date, category, amount, note) VALUES (TO_DATE('2026-03-04', 'YYYY-MM-DD'), 'Drink', 0.5, 'Water');
INSERT INTO expenses (expense_date, category, amount, note) VALUES (TO_DATE('2026-03-04', 'YYYY-MM-DD'), 'Drink', 0.75, 'Coffee');

INSERT INTO expenses (expense_date, category, amount, note) VALUES (TO_DATE('2026-03-06', 'YYYY-MM-DD'), 'Food', 1.5, 'Bread');

INSERT INTO expenses (expense_date, category, amount, note) VALUES (TO_DATE('2026-03-08', 'YYYY-MM-DD'), 'Sport', 1.6, 'Football');
INSERT INTO expenses (expense_date, category, amount, note) VALUES (TO_DATE('2026-03-08', 'YYYY-MM-DD'), 'Drink', 1.0, 'Green Tea');

INSERT INTO expenses (expense_date, category, amount, note) VALUES (TO_DATE('2026-03-09', 'YYYY-MM-DD'), 'Food', 1.0, 'Coffee + Candy');

INSERT INTO expenses (expense_date, category, amount, note) VALUES (TO_DATE('2026-03-11', 'YYYY-MM-DD'), 'Drink', 0.75, 'Coffee');
INSERT INTO expenses (expense_date, category, amount, note) VALUES (TO_DATE('2026-03-11', 'YYYY-MM-DD'), 'Transport', 2.0, 'Fuel');

INSERT INTO expenses (expense_date, category, amount, note) VALUES (TO_DATE('2026-03-12', 'YYYY-MM-DD'), 'Food', 1.25, 'Bread');

INSERT INTO expenses (expense_date, category, amount, note) VALUES (TO_DATE('2026-03-14', 'YYYY-MM-DD'), 'Sport', 1.25, 'Football');
INSERT INTO expenses (expense_date, category, amount, note) VALUES (TO_DATE('2026-03-14', 'YYYY-MM-DD'), 'Food', 3.5, 'Shicun');

INSERT INTO expenses (expense_date, category, amount, note) VALUES (TO_DATE('2026-03-15', 'YYYY-MM-DD'), 'Shopping', 3.0, 'Buy Game');
INSERT INTO expenses (expense_date, category, amount, note) VALUES (TO_DATE('2026-03-15', 'YYYY-MM-DD'), 'Food', 1.0, 'Ice-cream');
INSERT INTO expenses (expense_date, category, amount, note) VALUES (TO_DATE('2026-03-15', 'YYYY-MM-DD'), 'Drink', 1.0, 'Drink');

INSERT INTO expenses (expense_date, category, amount, note) VALUES (TO_DATE('2026-03-16', 'YYYY-MM-DD'), 'Drink', 0.35, 'Coffee');

INSERT INTO expenses (expense_date, category, amount, note) VALUES (TO_DATE('2026-03-17', 'YYYY-MM-DD'), 'Food', 10.0, 'Jong Dai');

INSERT INTO expenses (expense_date, category, amount, note) VALUES (TO_DATE('2026-03-18', 'YYYY-MM-DD'), 'Food', 1.25, 'Coffee Sandwich');

INSERT INTO expenses (expense_date, category, amount, note) VALUES (TO_DATE('2026-03-19', 'YYYY-MM-DD'), 'Food', 2.5, 'Soup');

INSERT INTO expenses (expense_date, category, amount, note) VALUES (TO_DATE('2026-03-21', 'YYYY-MM-DD'), 'Sport', 2.5, 'Football');

INSERT INTO expenses (expense_date, category, amount, note) VALUES (TO_DATE('2026-03-22', 'YYYY-MM-DD'), 'Shopping', 5.0, 'Watch Charger');
INSERT INTO expenses (expense_date, category, amount, note) VALUES (TO_DATE('2026-03-22', 'YYYY-MM-DD'), 'Drink', 3.0, 'Matcha');

INSERT INTO expenses (expense_date, category, amount, note) VALUES (TO_DATE('2026-03-23', 'YYYY-MM-DD'), 'Food', 1.25, 'Food + Coffee');

INSERT INTO expenses (expense_date, category, amount, note) VALUES (TO_DATE('2026-03-24', 'YYYY-MM-DD'), 'Food', 2.0, 'Pho');

INSERT INTO expenses (expense_date, category, amount, note) VALUES (TO_DATE('2026-03-25', 'YYYY-MM-DD'), 'Food', 2.0, 'Coffee + Burger');

-- After pasting all inserts, run:
COMMIT;

-- Verify data loaded:
SELECT COUNT(*) FROM expenses;
SELECT * FROM expenses ORDER BY expense_date DESC;
