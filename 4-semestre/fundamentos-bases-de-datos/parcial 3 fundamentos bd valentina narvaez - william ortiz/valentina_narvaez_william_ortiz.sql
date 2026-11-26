--Punto 1: Crear el usuario leonidas_dite con los privilegios CONNECT, RESOURCE y DBA

-- Ejecutar como SYSTEM o Administrador (sqlplus system/manager)
CREATE USER leonidas_dite IDENTIFIED BY admin123;
GRANT CONNECT, RESOURCE, DBA TO leonidas_dite;

-- Punto 2: Conectarse como leonidas_dite

-- Usar alter session set current_schema = leonidas_dite; directamente en la sesión o conectarse así:
-- sqlplus leonidas_dite/admin123

-- Punto 3: Despliegue el catalogo de tablas del usuario leonidas_dite
SELECT * FROM cat;

--Punto 4: Crear las tablas con las especificaciones dadas

-- 1. Tabla de Departamentos (Dependencias)
CREATE TABLE Areas_Empresa (
    cod_area NUMBER(2) PRIMARY KEY, -- Código Departamento
    nom_area VARCHAR2(20)           -- Nombre del Departamento
);

-- 2. Tabla de Sedes (Ciudades)
CREATE TABLE Sedes_Corp (
    id_sede NUMBER(2) PRIMARY KEY,  --Código Ciudad
    nom_sede VARCHAR2(20)           --Nombre de la Ciudad
);

-- 3. Tabla de Roles (Cargos)
CREATE TABLE Roles_Trabajo (
    id_rol NUMBER(2) PRIMARY KEY,   -- Código Cargo
    desc_rol VARCHAR2(20)           -- Nombre del Cargo
);

-- 4. Tabla de Talento Humano (Empleados)
CREATE TABLE Talento_Humano (
    doc_identidad NUMBER(12) PRIMARY KEY, -- Cédula
    nombres_apellidos VARCHAR2(32),       -- Apellidos y Nombres
    dir_domicilio VARCHAR2(30),           -- Dirección
    tel_contacto NUMBER(10),              -- Teléfono
    fk_area NUMBER(2),                    -- Código Dependencia
    fk_sede NUMBER(2),                    -- Código Ciudad
    fk_rol NUMBER(2),                     -- Código de Cargos
    sueldo_men NUMBER(12,2),              -- Salario
    fec_nac DATE,                         -- Fecha de nacimiento
    
    -- Punto 5: Restricciones de Llave Foránea (Foreign Keys)
    CONSTRAINT fk_area_rel FOREIGN KEY (fk_area) REFERENCES Areas_Empresa(cod_area),
    CONSTRAINT fk_sede_rel FOREIGN KEY (fk_sede) REFERENCES Sedes_Corp(id_sede),
    CONSTRAINT fk_rol_rel FOREIGN KEY (fk_rol) REFERENCES Roles_Trabajo(id_rol)
);

-- Punto 6: Insertar datos en las tablas

-- Insertar Areas (5 registros)
INSERT INTO Areas_Empresa VALUES (10, 'Innovacion');
INSERT INTO Areas_Empresa VALUES (20, 'Juridica');
INSERT INTO Areas_Empresa VALUES (30, 'Financiera');
INSERT INTO Areas_Empresa VALUES (40, 'Comercial');
INSERT INTO Areas_Empresa VALUES (50, 'Logistica');

-- Insertar Sedes (3 registros)
INSERT INTO Sedes_Corp VALUES (1, 'Cartagena');
INSERT INTO Sedes_Corp VALUES (2, 'Cali');
INSERT INTO Sedes_Corp VALUES (3, 'Bucaramanga');

-- Insertar Roles (5 registros)
INSERT INTO Roles_Trabajo VALUES (11, 'Ingeniero');
INSERT INTO Roles_Trabajo VALUES (22, 'Abogado');
INSERT INTO Roles_Trabajo VALUES (33, 'Contador');
INSERT INTO Roles_Trabajo VALUES (44, 'Vendedor');
INSERT INTO Roles_Trabajo VALUES (55, 'Conductor');

-- Insertar 20 Trabajadores (Datos nuevos y variados)
INSERT INTO Talento_Humano VALUES (1001, 'Leonidas Dite', 'Calle 1 #2-3', 3001112233, 10, 1, 11, 5000000, TO_DATE('1990-01-01','YYYY-MM-DD'));
INSERT INTO Talento_Humano VALUES (1002, 'Laura Acuña', 'Cra 4 #5-6', 3002223344, 20, 2, 22, 4500000, TO_DATE('1992-05-15','YYYY-MM-DD'));
INSERT INTO Talento_Humano VALUES (1003, 'Pedro Pascal', 'Av 9 #8-7', 3003334455, 30, 3, 33, 3800000, TO_DATE('1988-11-20','YYYY-MM-DD'));
INSERT INTO Talento_Humano VALUES (1004, 'Sofia Vergara', 'Calle 10 #11-12', 3004445566, 40, 1, 44, 2500000, TO_DATE('1995-02-28','YYYY-MM-DD'));
INSERT INTO Talento_Humano VALUES (1005, 'Juanes Perez', 'Transv 20 #30', 3005556677, 50, 2, 55, 1800000, TO_DATE('1998-07-10','YYYY-MM-DD'));
INSERT INTO Talento_Humano VALUES (1006, 'Shakira Mebarak', 'Diag 40 #50', 3006667788, 10, 3, 11, 5200000, TO_DATE('1985-09-09','YYYY-MM-DD'));
INSERT INTO Talento_Humano VALUES (1007, 'Falcao Garcia', 'Calle 100 #20', 3007778899, 40, 1, 44, 2600000, TO_DATE('1986-02-10','YYYY-MM-DD'));
INSERT INTO Talento_Humano VALUES (1008, 'James Rodriguez', 'Cra 80 #10', 3008889900, 10, 2, 11, 4900000, TO_DATE('1991-07-12','YYYY-MM-DD'));
INSERT INTO Talento_Humano VALUES (1009, 'Karol G', 'Av 68 #10', 3009990011, 50, 3, 55, 1900000, TO_DATE('1993-02-14','YYYY-MM-DD'));
INSERT INTO Talento_Humano VALUES (1010, 'Carlos Vives', 'Calle 90 #15', 3010001122, 20, 1, 22, 4600000, TO_DATE('1980-08-07','YYYY-MM-DD'));
INSERT INTO Talento_Humano VALUES (1011, 'Nairo Quintana', 'Cra 7 #100', 3011112233, 50, 2, 55, 1850000, TO_DATE('1990-02-04','YYYY-MM-DD'));
INSERT INTO Talento_Humano VALUES (1012, 'Egan Bernal', 'Calle 12 #5', 3012223344, 10, 3, 11, 5100000, TO_DATE('1997-01-13','YYYY-MM-DD'));
INSERT INTO Talento_Humano VALUES (1013, 'Rigoberto Uran', 'Av Esperanza #50', 3013334455, 40, 1, 44, 2700000, TO_DATE('1987-01-26','YYYY-MM-DD'));
INSERT INTO Talento_Humano VALUES (1014, 'Mariana Pajon', 'Cra 30 #45', 3014445566, 30, 2, 33, 3900000, TO_DATE('1991-10-10','YYYY-MM-DD'));
INSERT INTO Talento_Humano VALUES (1015, 'Caterine Ibarguen', 'Calle 80 #68', 3015556677, 50, 3, 55, 1950000, TO_DATE('1984-02-12','YYYY-MM-DD'));
INSERT INTO Talento_Humano VALUES (1016, 'Juan Cuadrado', 'Transv 50 #20', 3016667788, 40, 1, 44, 2550000, TO_DATE('1988-05-26','YYYY-MM-DD'));
INSERT INTO Talento_Humano VALUES (1017, 'David Ospina', 'Diag 20 #10', 3017778899, 10, 2, 11, 4800000, TO_DATE('1988-08-31','YYYY-MM-DD'));
INSERT INTO Talento_Humano VALUES (1018, 'Luis Diaz', 'Calle 127 #15', 3018889900, 40, 3, 44, 2800000, TO_DATE('1997-01-13','YYYY-MM-DD'));
INSERT INTO Talento_Humano VALUES (1019, 'Yerry Mina', 'Av 19 #100', 3019990011, 20, 1, 22, 4700000, TO_DATE('1994-09-23','YYYY-MM-DD'));
INSERT INTO Talento_Humano VALUES (1020, 'Duvan Zapata', 'Cra 15 #85', 3020001122, 30, 2, 33, 4000000, TO_DATE('1991-04-01','YYYY-MM-DD'));

COMMIT;

-- Punto 8: Configuración de formato (SQL*Plus)
SET LINESIZE 150
SET PAGESIZE 50
COLUMN nom_sede HEADING 'Ciudad Sede' FORMAT A15
COLUMN nom_area HEADING 'Departamento' FORMAT A15
COLUMN nombres_apellidos HEADING 'Nombre Empleado' FORMAT A20
COLUMN sueldo_men HEADING 'Salario Mensual' FORMAT $999,999,999.00

--  Punto 9: Título General
TTITLE LEFT 'INFORME GENERAL DE TALENTO HUMANO' SKIP 1 'EMPRESA LEONIDAS DITE' SKIP 2

-- Confirmar el titulo de la tabla
SELECT doc_identidad, nombres_apellidos, sueldo_men 
FROM Talento_Humano;

-- Punto 7: Consultas SQL para informes
-- 1. Listado General Ordenado por Ciudad, Departamento y Nombre del Empleado
SELECT 
    S.nom_sede, 
    A.nom_area, 
    T.nombres_apellidos,
    T.sueldo_men
FROM 
    Talento_Humano T
    JOIN Sedes_Corp S ON T.fk_sede = S.id_sede
    JOIN Areas_Empresa A ON T.fk_area = A.cod_area
ORDER BY 
    S.nom_sede, A.nom_area, T.nombres_apellidos;

-- Limpiar título para siguientes consultas
TTITLE OFF

-- listado de ciudades, departamentos y roles
SELECT * FROM Sedes_Corp;    -- listado de ciudades
SELECT * FROM Areas_Empresa; -- listado de departamentos (dependencias)
SELECT * FROM Roles_Trabajo; -- listado de roles (cargos)

--Punto 10: Antigüedad en años

-- Formato de columnas adicionales
COLUMN doc_identidad HEADING 'Cédula' FORMAT 999999999999
COLUMN desc_rol HEADING 'Cargo' FORMAT A15
COLUMN Antiguedad_Anios HEADING 'Edad (Años)' FORMAT 99

SELECT 
    T.nombres_apellidos,
    T.doc_identidad,
    S.nom_sede,
    A.nom_area,
    R.desc_rol,
    T.sueldo_men,
    TRUNC(MONTHS_BETWEEN(SYSDATE, T.fec_nac) / 12) AS Antiguedad_Anios
FROM 
    Talento_Humano T
    JOIN Sedes_Corp S ON T.fk_sede = S.id_sede
    JOIN Areas_Empresa A ON T.fk_area = A.cod_area
    JOIN Roles_Trabajo R ON T.fk_rol = R.id_rol;

--Punto 11: Informe general de salarios
SELECT 
    DECODE(GROUPING(S.nom_sede), 1, 'TOTAL GENERAL', S.nom_sede) AS Ciudad,
    DECODE(GROUPING(A.nom_area), 1, 'SUBTOTAL CIUDAD', A.nom_area) AS Departamento,
    DECODE(GROUPING(T.nombres_apellidos), 1, 'SUBTOTAL DEPTO', T.nombres_apellidos) AS Empleado,
    SUM(T.sueldo_men) AS Total_Salario
FROM 
    Talento_Humano T
    JOIN Sedes_Corp S ON T.fk_sede = S.id_sede
    JOIN Areas_Empresa A ON T.fk_area = A.cod_area
GROUP BY ROLLUP (S.nom_sede, A.nom_area, T.nombres_apellidos);

--Punto 12: Adicion de datos al modelo anterior

-- Tabla Tipos de Prestamo
CREATE TABLE Tipos_Credito (
    id_tipo NUMBER(2) PRIMARY KEY,
    desc_tipo VARCHAR2(20)
);

INSERT INTO Tipos_Credito VALUES (1, 'Vivienda');
INSERT INTO Tipos_Credito VALUES (2, 'Vehiculo');
INSERT INTO Tipos_Credito VALUES (3, 'Libre Inversion');

-- Tabla Creditos (Prestamos)
CREATE TABLE Creditos_Emp (
    num_credito NUMBER(10) PRIMARY KEY,
    fk_empleado NUMBER(12),
    valor_credito NUMBER(12,2),
    fk_tipo NUMBER(2),
    CONSTRAINT fk_emp_cred FOREIGN KEY (fk_empleado) REFERENCES Talento_Humano(doc_identidad),
    CONSTRAINT fk_tipo_cred FOREIGN KEY (fk_tipo) REFERENCES Tipos_Credito(id_tipo)
);

-- Tabla Abonos (Solicitada en el punto 65)
CREATE TABLE Abonos_Cred (
    id_abono NUMBER(10) PRIMARY KEY,
    fk_credito NUMBER(10),
    monto_abono NUMBER(12,2),
    fec_abono DATE,
    CONSTRAINT fk_abono_cred FOREIGN KEY (fk_credito) REFERENCES Creditos_Emp(num_credito)
);

-- SECUENCIA y TRIGGER para Autoincremental (Punto 66)
CREATE SEQUENCE seq_num_credito START WITH 1 INCREMENT BY 1;

CREATE OR REPLACE TRIGGER trg_creditos_id
BEFORE INSERT ON Creditos_Emp
FOR EACH ROW
BEGIN
    SELECT seq_num_credito.NEXTVAL INTO :new.num_credito FROM dual;
END;
/

--Punto 13: Asignacion de varios prestamos a trabajadores y luego
--subtotalizar y totalizar los prestamos asignados con nombre del trabajador
--y nombre del prestamo asignado

-- El num_credito se genera solo gracias al trigger
-- Préstamos para Leonidas Dite (Tiene 2 préstamos)
INSERT INTO Creditos_Emp (fk_empleado, valor_credito, fk_tipo) VALUES (1001, 5000000, 3);
INSERT INTO Creditos_Emp (fk_empleado, valor_credito, fk_tipo) VALUES (1001, 20000000, 2);

-- Préstamo para Shakira
INSERT INTO Creditos_Emp (fk_empleado, valor_credito, fk_tipo) VALUES (1006, 100000000, 1);

-- Préstamos para Juanes (Tiene 2 préstamos)
INSERT INTO Creditos_Emp (fk_empleado, valor_credito, fk_tipo) VALUES (1005, 2000000, 3);
INSERT INTO Creditos_Emp (fk_empleado, valor_credito, fk_tipo) VALUES (1005, 3000000, 3);

COMMIT;

--Subtotalizacion y totalizacion:
BREAK ON nombre_empleado SKIP 1

SELECT 
    T.nombres_apellidos AS nombre_empleado,
    TC.desc_tipo AS tipo_prestamo,
    C.valor_credito
FROM 
    Creditos_Emp C
    JOIN Talento_Humano T ON C.fk_empleado = T.doc_identidad
    JOIN Tipos_Credito TC ON C.fk_tipo = TC.id_tipo
ORDER BY 
    T.nombres_apellidos;

-- Para ver los totales numéricos exactos usando SQL puro con ROLLUP:
SELECT 
    CASE WHEN GROUPING(T.nombres_apellidos) = 1 THEN 'TOTAL GENERAL' ELSE T.nombres_apellidos END AS Empleado,
    CASE WHEN GROUPING(TC.desc_tipo) = 1 THEN 'SUBTOTAL EMPLEADO' ELSE TC.desc_tipo END AS Tipo,
    SUM(C.valor_credito) AS Total_Prestado
FROM 
    Creditos_Emp C
    JOIN Talento_Humano T ON C.fk_empleado = T.doc_identidad
    JOIN Tipos_Credito TC ON C.fk_tipo = TC.id_tipo
GROUP BY ROLLUP (T.nombres_apellidos, TC.desc_tipo);