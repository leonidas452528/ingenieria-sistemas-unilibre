CREATE DATABASE IF NOT EXISTS TallerSimulacionDB;
USE PROGRAMACION_DOS;

-- Tabla Ciudad
CREATE TABLE IF NOT EXISTS Ciudad (
    id_ciudad INT PRIMARY KEY,
    nombre_ciudad VARCHAR(100) NOT NULL
);

-- Tabla Producto
CREATE TABLE IF NOT EXISTS Producto (
    id_producto INT PRIMARY KEY,
    nombre_producto VARCHAR(150) NOT NULL
);

-- Tabla Vendedor
CREATE TABLE IF NOT EXISTS Vendedor (
    id_vendedor INT PRIMARY KEY,
    nombre_vendedor VARCHAR(100) NOT NULL
);

-- Tabla Producto
CREATE TABLE IF NOT EXISTS Producto (
    id_producto INT PRIMARY KEY,
    nombre_producto VARCHAR(150) NOT NULL
);

-- Tabla Ventas
CREATE TABLE IF NOT EXISTS Ventas (
    codigo_venta INT PRIMARY KEY,
    id_producto INT NOT NULL,
    id_vendedor INT NOT NULL,
    id_ciudad INT NOT NULL,
    licencias_vendidas INT NOT NULL,
    semanas_soporte INT NOT NULL,
    FOREIGN KEY (id_producto) REFERENCES Producto(id_producto),
    FOREIGN KEY (id_vendedor) REFERENCES Vendedor(id_vendedor),
    FOREIGN KEY (id_ciudad) REFERENCES Ciudad(id_ciudad)
);

-- =====================================================
-- QUERIES SOLICITADOS
-- =====================================================

-- Query 1: Ver todas las ventas con los nombres de producto, vendedor y ciudad (usando JOIN)
SELECT 
    v.codigo_venta AS CodigoVenta,
    p.nombre_producto AS Producto,
    vn.nombre_vendedor AS Vendedor,
    c.nombre_ciudad AS Ciudad,
    v.licencias_vendidas AS Licencias,
    v.semanas_soporte AS Soporte
FROM Ventas v
INNER JOIN Producto p ON v.id_producto = p.id_producto
INNER JOIN Vendedor vn ON v.id_vendedor = vn.id_vendedor
INNER JOIN Ciudad c ON v.id_ciudad = c.id_ciudad;

-- Query 2: Total de licencias vendidas por producto (mostrando el nombre del producto)
SELECT 
    p.nombre_producto AS Producto,
    SUM(v.licencias_vendidas) AS TotalLicencias
FROM Ventas v
INNER JOIN Producto p ON v.id_producto = p.id_producto
GROUP BY p.id_producto, p.nombre_producto;

-- Query 3: Total de licencias vendidas por vendedor (mostrando el nombre del vendedor)
SELECT 
    vn.nombre_vendedor AS Vendedor,
    SUM(v.licencias_vendidas) AS TotalLicencias
FROM Ventas v
INNER JOIN Vendedor vn ON v.id_vendedor = vn.id_vendedor
GROUP BY vn.id_vendedor, vn.nombre_vendedor;

-- Query 4: Total de semanas de soporte por producto
SELECT 
    p.nombre_producto AS Producto,
    SUM(v.semanas_soporte) AS TotalSemanasSoporte
FROM Ventas v
INNER JOIN Producto p ON v.id_producto = p.id_producto
GROUP BY p.id_producto, p.nombre_producto;

-- Query 5: Listado de ciudades ordenadas de mayor a menor según el total de licencias vendidas
SELECT 
    c.nombre_ciudad AS Ciudad,
    SUM(v.licencias_vendidas) AS TotalLicencias
FROM Ventas v
INNER JOIN Ciudad c ON v.id_ciudad = c.id_ciudad
GROUP BY c.id_ciudad, c.nombre_ciudad
ORDER BY TotalLicencias DESC;



