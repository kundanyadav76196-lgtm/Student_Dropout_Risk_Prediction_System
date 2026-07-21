CREATE DATABASE IF NOT EXISTS student_dropout;
USE student_dropout;

-- Users Table
CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) NOT NULL,
    password VARCHAR(100) NOT NULL,
    role VARCHAR(30) NOT NULL
);

INSERT INTO users (username, password, role)
VALUES
('admin','admin123','Admin'),
('teacher','teacher123','Teacher'),
('counselor','counsel123','Counselor');

-- Students Table
CREATE TABLE students (
    id INT AUTO_INCREMENT PRIMARY KEY,
    roll_no VARCHAR(20) UNIQUE,
    name VARCHAR(100),
    branch VARCHAR(50),
    semester INT,
    gender VARCHAR(10),
    email VARCHAR(100),
    phone VARCHAR(15)
);

-- Attendance Table
CREATE TABLE attendance (
    id INT AUTO_INCREMENT PRIMARY KEY,
    roll_no VARCHAR(20),
    attendance_percent FLOAT
);

-- Marks Table
CREATE TABLE marks (
    id INT AUTO_INCREMENT PRIMARY KEY,
    roll_no VARCHAR(20),
    subject VARCHAR(100),
    marks INT
);

-- Assignment Table
CREATE TABLE assignments (
    id INT AUTO_INCREMENT PRIMARY KEY,
    roll_no VARCHAR(20),
    status VARCHAR(20)
);

-- Fee Table
CREATE TABLE fees (
    id INT AUTO_INCREMENT PRIMARY KEY,
    roll_no VARCHAR(20),
    status VARCHAR(20)
);

-- Counseling Table
CREATE TABLE counseling (
    id INT AUTO_INCREMENT PRIMARY KEY,
    roll_no VARCHAR(20),
    counselor_name VARCHAR(100),
    remarks TEXT
);

-- Risk Table
CREATE TABLE risk_prediction (
    id INT AUTO_INCREMENT PRIMARY KEY,
    roll_no VARCHAR(20),
    attendance FLOAT,
    marks INT,
    assignment_status VARCHAR(20),
    fee_status VARCHAR(20),
    risk_score INT,
    risk_level VARCHAR(20)
);