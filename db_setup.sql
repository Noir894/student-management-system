-- ============================================
-- Student Management System - Database Setup
-- ============================================
-- Is script ko MySQL mein run karo pehle
-- (mysql -u root -p < db_setup.sql)

CREATE DATABASE IF NOT EXISTS student_management;

USE student_management;

CREATE TABLE IF NOT EXISTS students (
    id INT AUTO_INCREMENT PRIMARY KEY,
    roll_no VARCHAR(20) NOT NULL UNIQUE,
    name VARCHAR(100) NOT NULL,
    course VARCHAR(100) NOT NULL,
    semester INT NOT NULL,
    email VARCHAR(100),
    phone VARCHAR(15),
    address VARCHAR(255),
    dob DATE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Sample data (optional, testing ke liye)
INSERT INTO students (roll_no, name, course, semester, email, phone, address, dob)
VALUES
('CS101', 'Aman Sharma', 'B.Tech CSE', 3, 'aman.sharma@example.com', '9876543210', 'Kanpur, UP', '2003-05-14'),
('CS102', 'Priya Verma', 'B.Tech CSE', 3, 'priya.verma@example.com', '9876500000', 'Lucknow, UP', '2003-08-22');
