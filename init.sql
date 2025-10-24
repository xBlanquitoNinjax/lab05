CREATE DATABASE IF NOT EXISTS universidad;
USE universidad;

CREATE TABLE profesor (
    profesor_id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(50) NOT NULL,
    apellido VARCHAR(50) NOT NULL,
    dni VARCHAR(20) UNIQUE NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    telefono VARCHAR(20),
    especialidad VARCHAR(100),
    titulo_academico VARCHAR(100),
    fecha_registro TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    activo BOOLEAN DEFAULT TRUE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

INSERT INTO profesor (nombre, apellido, dni, email, telefono, especialidad, titulo_academico) VALUES
('Alberto', 'Gutiérrez Ramos', '11111111', 'alberto.gutierrez@universidad.edu', '999111222', 'Ingeniería de Software', 'Doctor en Ciencias de la Computación'),
('Carmen', 'Ruiz Paredes', '22222222', 'carmen.ruiz@universidad.edu', '999222333', 'Base de Datos', 'Magister en Informática'),
('Fernando', 'Morales Campos', '33333333', 'fernando.morales@universidad.edu', '999333444', 'Redes y Comunicaciones', 'Doctor en Telecomunicaciones'),
('Patricia', 'Silva Montoya', '44444444', 'patricia.silva@universidad.edu', '999444555', 'Inteligencia Artificial', 'Doctor en Ciencias de la Computación'),
('Ricardo', 'Navarro Ortiz', '55555555', 'ricardo.navarro@universidad.edu', '999555666', 'Administración de Empresas', 'MBA - Magister en Administración');