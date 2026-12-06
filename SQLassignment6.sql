-- Create database
CREATE DATABASE library_db;

USE library_db;


-- Create books table
CREATE TABLE books (
    id INT PRIMARY KEY AUTO_INCREMENT,
    title VARCHAR(100) NOT NULL,
    copies INT NOT NULL DEFAULT 1,
    CHECK (copies >= 0)
);


-- Create members table
CREATE TABLE members (
    id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE
);


-- Create loans table
CREATE TABLE loans (
    id INT PRIMARY KEY AUTO_INCREMENT,
    member_id INT NOT NULL,
    book_id INT NOT NULL,

    FOREIGN KEY (member_id) REFERENCES members(id),
    FOREIGN KEY (book_id) REFERENCES books(id)
);


-- Insert books
INSERT INTO books (title)
VALUES
('Wings of Fire'),
('Godan'),
('Malgudi Days');


-- Insert members
INSERT INTO members (name, email)
VALUES
('Anita', 'anita@example.com'),
('Bilal', 'bilal@example.com'),
('Chitra', 'chitra@example.com');


-- Insert loans
-- Anita has books 1 and 2
-- Bilal has books 1, 3 and 2

INSERT INTO loans (member_id, book_id)
VALUES
(1, 1),
(1, 2),
(2, 1),
(2, 3),
(2, 2);


-- Report 1: Every member with number of books on loan
SELECT
    members.name,
    COUNT(loans.book_id) AS num_books
FROM members
LEFT JOIN loans
ON members.id = loans.member_id
GROUP BY members.id, members.name
ORDER BY members.name;


-- Report 2: Members with 2 or more books
SELECT
    members.name,
    COUNT(loans.book_id) AS num_books
FROM members
INNER JOIN loans
ON members.id = loans.member_id
GROUP BY members.id, members.name
HAVING COUNT(loans.book_id) >= 2;


-- Try a loan for member 99
INSERT INTO loans (member_id, book_id)
VALUES (99, 1);
