-- Create the users table for login
CREATE TABLE `users` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `username` varchar(50) NOT NULL,
  `password` varchar(255) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `username` (`username`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- Insert a default user for testing
-- Insert default users for testing
-- The password for both users is 'password' hashed with password_hash() in PHP
INSERT INTO `users` (`username`, `password`) VALUES
('admin', '$2y$10$E/GR3qG21a1so7AG4TVLKeh5j0ey.07s73a21ANu12u2b2iPmr/1W'),
('testuser', '$2y$10$E/GR3qG21a1so7AG4TVLKeh5j0ey.07s73a21ANu12u2b2iPmr/1W');

-- Create the students table for registration
CREATE TABLE `students` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `first_name` varchar(100) NOT NULL,
  `last_name` varchar(100) NOT NULL,
  `email` varchar(100) NOT NULL,
  `phone_number` varchar(20) DEFAULT NULL,
  `course` varchar(100) NOT NULL,
  `registration_date` timestamp NOT NULL DEFAULT current_timestamp(),
  PRIMARY KEY (`id`),
  UNIQUE KEY `email` (`email`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;