-- Crear base de datos
CREATE DATABASE IF NOT EXISTS sindicato_db;
USE sindicato_db;

-- 1. Afiliados
CREATE TABLE afiliados (
    cedula VARCHAR(20) PRIMARY KEY,
    nombres VARCHAR(100) NOT NULL,
    apellidos VARCHAR(100) NOT NULL,
    direccion VARCHAR(200),
    telefono VARCHAR(30),
    email VARCHAR(100),
    nacionalidad VARCHAR(50)
);

-- 2. Comprobantes de Ingreso
CREATE TABLE comprobantes_ingreso (
    numero VARCHAR(20) PRIMARY KEY,
    cedula_afiliado VARCHAR(20),
    nombre_afiliado VARCHAR(200),
    fecha DATE NOT NULL,
    concepto VARCHAR(200),
    valor DECIMAL(12,2),
    valor_letras VARCHAR(200),
    estado ENUM('VIGENTE','ANULADO') DEFAULT 'VIGENTE',
    FOREIGN KEY (cedula_afiliado) REFERENCES afiliados(cedula)
);

-- 3. Comprobantes de Egreso
CREATE TABLE comprobantes_egreso (
    numero VARCHAR(20) PRIMARY KEY,
    cedula_afiliado VARCHAR(20),
    nombre_afiliado VARCHAR(200),
    fecha DATE NOT NULL,
    concepto VARCHAR(200),
    valor DECIMAL(12,2),
    valor_letras VARCHAR(200),
    estado ENUM('VIGENTE','ANULADO') DEFAULT 'VIGENTE',
    FOREIGN KEY (cedula_afiliado) REFERENCES afiliados(cedula)
);

-- 4. Préstamos
CREATE TABLE prestamos (
    id INT AUTO_INCREMENT PRIMARY KEY,
    cedula_afiliado VARCHAR(20),
    nombre_afiliado VARCHAR(200),
    fecha DATE NOT NULL,
    monto DECIMAL(12,2),
    tasa DECIMAL(5,2),
    plazo INT,
    estado VARCHAR(30),
    FOREIGN KEY (cedula_afiliado) REFERENCES afiliados(cedula)
);

-- 5. Datos del sindicato
CREATE TABLE datos_sindicato (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre_sindicato VARCHAR(200),
    ruc VARCHAR(20),
    direccion VARCHAR(200),
    telefono VARCHAR(30),
    email VARCHAR(100)
);