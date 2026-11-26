-- ==========================================================
-- PARCIAL CORTE 2 – Consultas SQL – Base de datos Educar
-- ==========================================================

-- CONSULTA 1 – JOIN: Estudiantes de nacionalidad Colombia
-- Tablas: estudiantes, paises
SELECT e.Nombre1, e.Apellido1, p.nombre AS Pais
FROM estudiantes e
JOIN paises p ON e.Nacionalidad = p.codigo
WHERE p.nombre = 'Colombia'
ORDER BY e.Apellido1
LIMIT 15;

-- CONSULTA 2 – JOIN: Videojuegos Shooter desde 2010
-- Tablas: videojuegos, plataformas, generos
SELECT v.nombre, p.nombre AS Plataforma, g.nombre AS Genero, v.anyo
FROM videojuegos v
JOIN plataformas p ON v.plataforma = p.codigo
JOIN generos g ON v.genero = g.codigo
WHERE v.anyo >= 2010 AND g.nombre = 'Shooter'
ORDER BY v.anyo DESC
LIMIT 15;

-- CONSULTA 3 – JOIN + GROUP: Cantidad de videojuegos por género
-- Tablas: videojuegos, generos
SELECT g.nombre AS Genero, COUNT(*) AS Total
FROM videojuegos v
JOIN generos g ON v.genero = g.codigo
GROUP BY g.nombre
ORDER BY Total DESC;

-- CONSULTA 4 – JOIN + GROUP: Estudiantes agrupados por país donde trabajan
-- Tablas: estudiantes, ciudades, paises
SELECT pa.nombre AS Pais, COUNT(*) AS CantEstudiantes
FROM estudiantes e
JOIN ciudades c ON e.CiudadTrabaja = c.codigo
JOIN paises pa ON c.pais = pa.codigo
GROUP BY pa.nombre
HAVING COUNT(*) >= 10
ORDER BY CantEstudiantes DESC
LIMIT 15;

-- CONSULTA 5 – MATEMÁTICA: Promedio altura, peso máximo y mínimo por tipo de sangre
-- Tablas: estudiantes, tiposangre
SELECT ts.nombre AS TipoSangre,
       AVG(e.Altura) AS PromedioAltura,
       MAX(e.Peso)   AS PesoMaximo,
       MIN(e.Peso)   AS PesoMinimo
FROM estudiantes e
JOIN tiposangre ts ON e.TipoSangre = ts.codigo
GROUP BY ts.nombre
ORDER BY PromedioAltura DESC;

-- CONSULTA 6 – MATEMÁTICA: Suma de horas docente y créditos por programa
-- Tablas: catedras, programas
SELECT pr.nombre AS Programa,
       SUM(c.horasdocente) AS TotalHorasDocente,
       SUM(c.creditos)     AS TotalCreditos
FROM catedras c
JOIN programas pr ON c.programa = pr.codigo
GROUP BY pr.nombre;

-- CONSULTA 7 – INVENTIVA: Estudiantes con peso > 80 y altura > 1.80
-- Tablas: estudiantes, profesiones, estadocivil, colores
SELECT e.Nombre1, e.Apellido1, pr.nombre AS Profesion,
       ec.nombre AS EstadoCivil, col.nombre AS ColorPreferido
FROM estudiantes e
JOIN profesiones pr ON e.Profesion = pr.codigo
JOIN estadocivil ec ON e.EstadoCivil = ec.codigo
JOIN colores col ON e.ColorPrefiere = col.codigo
WHERE e.Peso > 80 AND e.Altura > 1.80
ORDER BY e.Apellido1
LIMIT 15;
