CREATE DATABASE IF NOT EXISTS login_db;

USE login_db;

DROP TABLE IF EXISTS user_details;

CREATE TABLE user_details (

    id INT AUTO_INCREMENT PRIMARY KEY,

    name VARCHAR(100),

    user_id VARCHAR(100) UNIQUE,

    email VARCHAR(100) UNIQUE,

    password VARCHAR(100)

);

DESCRIBE user_details;
show databases;