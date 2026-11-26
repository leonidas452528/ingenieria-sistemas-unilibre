
# Guía Rápida de Comandos SQL

Este archivo contiene una referencia de los comandos básicos y más comunes de SQL (Structured Query Language). Los ejemplos usan una sintaxis mayormente estándar, pero pueden tener ligeras variaciones dependiendo del motor de base de datos (Oracle, SQL Server, MySQL, PostgreSQL, etc.).

## 1. DDL (Lenguaje de Definición de Datos)

Estos comandos se usan para definir y gestionar la estructura de la base de datos.

### `CREATE TABLE`

Crea una nueva tabla en la base de datos.

**Sintaxis:**
```sql
CREATE TABLE nombre_tabla (
    columna1 tipo_dato [RESTRICCIONES],
    columna2 tipo_dato [RESTRICCIONES],
    ...
    PRIMARY KEY (columna_pk)
);
```

**Ejemplo:**
```sql
CREATE TABLE Clientes (
    ID_Cliente NUMBER(10) NOT NULL,
    Nombre VARCHAR2(50),
    Email VARCHAR2(50),
    FechaRegistro DATE,
    PRIMARY KEY (ID_Cliente)
);
```

### `ALTER TABLE`

Modifica la estructura de una tabla existente.

**Sintaxis y Ejemplos:**

- **Añadir una columna:**
  ```sql
  ALTER TABLE nombre_tabla ADD (nombre_columna tipo_dato);
  -- Ejemplo:
  ALTER TABLE Clientes ADD (Telefono VARCHAR2(15));
  ```

- **Modificar una columna:** (Cambiar tipo de dato, etc.)
  ```sql
  ALTER TABLE nombre_tabla MODIFY (nombre_columna nuevo_tipo_dato);
  -- Ejemplo:
  ALTER TABLE Clientes MODIFY (Email VARCHAR2(100));
  ```

- **Eliminar una columna:**
  ```sql
  ALTER TABLE nombre_tabla DROP COLUMN nombre_columna;
  -- Ejemplo:
  ALTER TABLE Clientes DROP COLUMN Telefono;
  ```

- **Añadir una restricción (Constraint), como una llave foránea:**
  ```sql
  ALTER TABLE tabla_hija ADD CONSTRAINT nombre_fk FOREIGN KEY (columna_fk) REFERENCES tabla_padre (columna_pk);
  -- Ejemplo:
  ALTER TABLE Pedidos ADD CONSTRAINT fk_cliente FOREIGN KEY (ID_Cliente) REFERENCES Clientes (ID_Cliente);
  ```

### `DROP TABLE`

Elimina una tabla y todos sus datos de forma permanente.

**Sintaxis:**
```sql
DROP TABLE nombre_tabla;
```

---

## 2. DML (Lenguaje de Manipulación de Datos)

Estos comandos se usan para manipular los datos dentro de las tablas.

### `INSERT INTO`

Añade una nueva fila (registro) a una tabla.

**Sintaxis:**
```sql
INSERT INTO nombre_tabla (columna1, columna2, ...)
VALUES (valor1, valor2, ...);
```

**Ejemplo:**
```sql
INSERT INTO Clientes (ID_Cliente, Nombre, Email, FechaRegistro)
VALUES (101, 'Juan Perez', 'juan.perez@email.com', '2023-10-28');
```

### `UPDATE`

Modifica los datos de una o más filas existentes.

**Sintaxis:**
```sql
UPDATE nombre_tabla
SET columna1 = valor1, columna2 = valor2
WHERE condicion;
```

**¡Cuidado!** Si omites la cláusula `WHERE`, se actualizarán **todas** las filas de la tabla.

**Ejemplo:**
```sql
UPDATE Clientes
SET Email = 'juan.p.nuevo@email.com'
WHERE ID_Cliente = 101;
```

### `DELETE FROM`

Elimina una o más filas de una tabla.

**Sintaxis:**
```sql
DELETE FROM nombre_tabla WHERE condicion;
```

**¡Cuidado!** Si omites la cláusula `WHERE`, se eliminarán **todas** las filas de la tabla.

**Ejemplo:**
```sql
DELETE FROM Clientes WHERE ID_Cliente = 101;
```

---

## 3. DQL (Lenguaje de Consulta de Datos)

Se usa para consultar y obtener datos de la base de datos.

### `SELECT`

Recupera datos de una o más tablas.

**Sintaxis y Ejemplos:**

- **Seleccionar todas las columnas de una tabla:**
  ```sql
  SELECT * FROM Clientes;
  ```

- **Seleccionar columnas específicas:**
  ```sql
  SELECT Nombre, Email FROM Clientes;
  ```

- **Filtrar resultados con `WHERE`:**
  ```sql
  -- Clientes registrados después de una fecha específica
  SELECT * FROM Clientes WHERE FechaRegistro > '2023-01-01';

  -- Buscar por un patrón de texto (clientes con email que termina en @email.com)
  SELECT * FROM Clientes WHERE Email LIKE '%@email.com';
  ```

- **Ordenar los resultados con `ORDER BY`:**
  ```sql
  -- Ordenar clientes por nombre en orden ascendente (A-Z)
  SELECT * FROM Clientes ORDER BY Nombre ASC;

  -- Ordenar clientes por fecha de registro en orden descendente (más nuevos primero)
  SELECT * FROM Clientes ORDER BY FechaRegistro DESC;
  ```

- **Combinar tablas con `JOIN`:**
  Imagina que tienes una tabla `Pedidos` con una columna `ID_Cliente`.
  ```sql
  SELECT
      c.Nombre,
      p.ID_Pedido,
      p.FechaPedido
  FROM
      Clientes c
  INNER JOIN
      Pedidos p ON c.ID_Cliente = p.ID_Cliente;
  ```

---

## 4. Comandos Utilitarios (Específicos del motor)

Estos comandos varían entre los diferentes sistemas de bases de datos.

### Ver las tablas creadas

- **Oracle:**
  ```sql
  SELECT table_name FROM user_tables;
  ```

- **MySQL / MariaDB:**
  ```sql
  SHOW TABLES;
  ```

- **PostgreSQL:**
  ```sql
  \dt
  ```

- **SQL Server:**
  ```sql
  SELECT name FROM sys.tables;
  ```

### Describir la estructura de una tabla

- **Oracle:**
  ```sql
  DESCRIBE nombre_tabla;
  -- o
  DESC nombre_tabla;
  ```

- **MySQL / MariaDB:**
  ```sql
  DESCRIBE nombre_tabla;
  ```

- **PostgreSQL:**
  ```sql
  \d nombre_tabla
  ```
