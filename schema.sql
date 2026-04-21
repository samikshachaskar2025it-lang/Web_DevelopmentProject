CREATE DATABASE ai_resume_builder;
CREATE TABLE users (
    user_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100),
    email VARCHAR(100) UNIQUE,
    password VARCHAR(255)
);
SHOW DATABASES;
USE ai_resume_builder;

CREATE TABLE resumes (
    resume_id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT,
    skills TEXT,
    education TEXT,
    projects TEXT,
    experience TEXT
);
select * from users;
ALTER TABLE resumes ADD COLUMN id INT AUTO_INCREMENT PRIMARY KEY;
DESC resumes;
CREATE TABLE IF NOT EXISTS course_feedback (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT,
    course_name VARCHAR(255),
    rating INT,
    experience TEXT,
    suggestions TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id)
);
CREATE TABLE IF NOT EXISTS student_progress (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT,
    course_id VARCHAR(50),
    module_index INT,
    completed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id)
);
SELECT * FROM users;
use ai_resume_builder;
SELECT * FROM users;
ALTER TABLE users
ADD phone VARCHAR(20),
ADD education VARCHAR(255),
ADD career_goal VARCHAR(255);
desc users;
ALTER TABLE users
ADD phone VARCHAR(20),
ADD education VARCHAR(255),
ADD career_goal VARCHAR(255);
ALTER TABLE users ADD COLUMN phone VARCHAR(20);
DROP TABLE users;
use ai_resume_builder;
ALTER TABLE users
ADD phone VARCHAR(20),
ADD education VARCHAR(255),
ADD career_goal VARCHAR(255);
DROP TABLE users;
CREATE DATABASE IF NOT EXISTS ai_resume_builder;
select 1;
USE ai_resume_builder;
DROP TABLE users;
CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100),
    email VARCHAR(100) UNIQUE,
    password VARCHAR(100),
    phone VARCHAR(20),
    education VARCHAR(255),
    career_goal VARCHAR(255)
);
select * from users;

CREATE TABLE course_progress (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    course_name VARCHAR(255) NOT NULL,
    module_completed INT DEFAULT 0,
    quiz_score INT DEFAULT 0,
    UNIQUE(user_id, course_name) -- optional but prevents duplicate entries per course
);
SELECT * FROM course_progress;

       select * from course_progress;
       truncate course_progress;
       select * from course_progress;
       INSERT INTO course_progress (user_id, course_name, module_completed, quiz_score)
VALUES (1, 'Flask Web Dev', 1, 1);
CREATE TABLE mentors (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    email VARCHAR(255) NOT NULL UNIQUE,
    skills VARCHAR(500),
    experience_years INT,
    bio TEXT,
    rating DECIMAL(3,1),
    price_per_session DECIMAL(10,2),
    profile_photo VARCHAR(255)
);
SHOW TABLES;
drop table progress;
SHOW TABLES;
select * from mentors;
SHOW PROCESSLIST;
ALTER TABLE mentors ADD UNIQUE (email);
use ai_resume_builder;
ALTER TABLE mentors ADD UNIQUE (email);
select * from mentors;
SET GLOBAL innodb_lock_wait_timeout = 120;