/*
 * ==========================================================
 *  Universidad Libre – Cali
 *  William Andres Ortiz Estrada 2416647
 *  Facultad de Ingeniería
 *  Cátedra de Programación 2 – Corte 2
 *  Comparativa SQL vs LINQ
 * ==========================================================
 *  Instrucciones: 
 *    1. Copie la carpeta "datos" con los CSV junto al .csproj
 *    2. Ejecute: dotnet run
 * ==========================================================
 */

// ===================== MODELOS =====================
record Catedra(int Codigo, int Periodo, int Programa, string Nombre, int CodigoUniversidad,
    int HorasDocente, int HorasIndependiente, int Creditos, int Modalidad);
record Ciudad(int Codigo, string Nombre, int Pais);
record Color(int Codigo, string Nombre);
record EstadoCivil(int Codigo, string Nombre);
record Estudiante(int Codigo, string Nombre1, string Nombre2, string Apellido1, string Apellido2,
    int TipoSangre, double Altura, int Peso, int ColorOjos, string FechaNace,
    int ColorPrefiere, int Profesion, int Nacionalidad, string Correo,
    int EstadoCivil, int CiudadTrabaja);
record Facultad(int Codigo, string Nombre);
record Genero(int Codigo, string Nombre);
record Modalidad(int Codigo, string Nombre);
record Pais(int Codigo, string Nombre);
record Periodo(int Codigo, string Nombre);
record Plataforma(int Codigo, string Nombre);
record Profesion(int Codigo, string Nombre);
record Programa(int Codigo, string Nombre, int FacultadId);
record TipoSangre(int Codigo, string Nombre);
record Videojuego(int Codigo, string Nombre, int PlataformaId, int Anyo, int GeneroId);

// ===================== PROGRAMA PRINCIPAL =====================
class Program {
    // Listas globales (fuentes de datos cargadas desde CSV)
    static List<Catedra> catedras = new();
    static List<Ciudad> ciudades = new();
    static List<Color> colores = new();
    static List<EstadoCivil> estadosCiviles = new();
    static List<Estudiante> estudiantes = new();
    static List<Facultad> facultades = new();
    static List<Genero> generos = new();
    static List<Modalidad> modalidades = new();
    static List<Pais> paises = new();
    static List<Periodo> periodos = new();
    static List<Plataforma> plataformas = new();
    static List<Profesion> profesiones = new();
    static List<Programa> programas = new();
    static List<TipoSangre> tiposSangre = new();
    static List<Videojuego> videojuegos = new();

    static void Main() {
        Console.OutputEncoding = System.Text.Encoding.UTF8;
        Console.WriteLine("╔══════════════════════════════════════════════════════════╗");
        Console.WriteLine("║   PARCIAL CORTE 2 – LINQ vs SQL – Base de datos Educar  ║");
        Console.WriteLine("╚══════════════════════════════════════════════════════════╝\n");

        Console.WriteLine("══════════════════════════════════════════════════════════\n");
        Console.WriteLine("Presentado por: William Andres Ortiz Estrada \n");
        // Cargar todos los CSV
        CargarDatos();

        Console.WriteLine($"  Tablas cargadas correctamente.");
        Console.WriteLine($"  Estudiantes: {estudiantes.Count} | Videojuegos: {videojuegos.Count}");
        Console.WriteLine($"  Ciudades: {ciudades.Count} | Países: {paises.Count}");
        Console.WriteLine($"  Cátedras: {catedras.Count} | Profesiones: {profesiones.Count}");
        Console.WriteLine($"  Colores: {colores.Count} | Plataformas: {plataformas.Count}\n");

        Consulta1_JOIN();
        Consulta2_JOIN();
        Consulta3_JOIN_GROUP();
        Consulta4_JOIN_GROUP();
        Consulta5_Matematica();
        Consulta6_Matematica();
        Consulta7_Inventiva();

        Console.WriteLine("\n✔ Todas las consultas finalizaron correctamente.");
    }

    // ===============================================================
    //  CONSULTA 1 – JOIN
    //  Tablas: estudiantes, paises
    //  SQL:
    //    SELECT e.Nombre1, e.Apellido1, p.nombre AS Pais
    //    FROM estudiantes e
    //    JOIN paises p ON e.Nacionalidad = p.codigo
    //    WHERE p.nombre = 'Colombia'
    //    ORDER BY e.Apellido1
    //    LIMIT 15;
    // ===============================================================
    static void Consulta1_JOIN() {
        Console.WriteLine("═══════════════════════════════════════════════════════════");
        Console.WriteLine("CONSULTA 1 – JOIN: Estudiantes de nacionalidad Colombia");
        Console.WriteLine("───────────────────────────────────────────────────────────");
        Console.WriteLine("SQL:");
        Console.WriteLine("  SELECT e.Nombre1, e.Apellido1, p.nombre AS Pais");
        Console.WriteLine("  FROM estudiantes e");
        Console.WriteLine("  JOIN paises p ON e.Nacionalidad = p.codigo");
        Console.WriteLine("  WHERE p.nombre = 'Colombia'");
        Console.WriteLine("  ORDER BY e.Apellido1 LIMIT 15;\n");

        var resultado =
            (from e in estudiantes
             join p in paises on e.Nacionalidad equals p.Codigo
             where p.Nombre == "Colombia"
             orderby e.Apellido1
             select new { e.Nombre1, e.Apellido1, Pais = p.Nombre })
            .Take(15);

        Console.WriteLine($"  {"Nombre",-20} {"Apellido",-20} {"País",-15}");
        Console.WriteLine($"  {"────────────────────"} {"────────────────────"} {"───────────────"}");
        foreach (var r in resultado)
            Console.WriteLine($"  {r.Nombre1,-20} {r.Apellido1,-20} {r.Pais,-15}");
        Console.WriteLine();
    }

    // ===============================================================
    //  CONSULTA 2 – JOIN
    //  Tablas: videojuegos, plataformas, generos
    //  SQL:
    //    SELECT v.nombre, p.nombre AS Plataforma, g.nombre AS Genero, v.anyo
    //    FROM videojuegos v
    //    JOIN plataformas p ON v.plataforma = p.codigo
    //    JOIN generos g ON v.genero = g.codigo
    //    WHERE v.anyo >= 2010 AND g.nombre = 'Shooter'
    //    ORDER BY v.anyo DESC
    //    LIMIT 15;
    // ===============================================================
    static void Consulta2_JOIN() {
        Console.WriteLine("═══════════════════════════════════════════════════════════");
        Console.WriteLine("CONSULTA 2 – JOIN: Videojuegos Shooter desde 2010");
        Console.WriteLine("───────────────────────────────────────────────────────────");
        Console.WriteLine("SQL:");
        Console.WriteLine("  SELECT v.nombre, p.nombre AS Plataforma, g.nombre AS Genero, v.anyo");
        Console.WriteLine("  FROM videojuegos v");
        Console.WriteLine("  JOIN plataformas p ON v.plataforma = p.codigo");
        Console.WriteLine("  JOIN generos g ON v.genero = g.codigo");
        Console.WriteLine("  WHERE v.anyo >= 2010 AND g.nombre = 'Shooter'");
        Console.WriteLine("  ORDER BY v.anyo DESC LIMIT 15;\n");

        var resultado =
            (from v in videojuegos
             join p in plataformas on v.PlataformaId equals p.Codigo
             join g in generos on v.GeneroId equals g.Codigo
             where v.Anyo >= 2010 && g.Nombre == "Shooter"
             orderby v.Anyo descending
             select new { Juego = v.Nombre, Plataforma = p.Nombre, Genero = g.Nombre, v.Anyo })
            .Take(15);

        Console.WriteLine($"  {"Videojuego",-45} {"Plataforma",-12} {"Género",-10} {"Año",5}");
        Console.WriteLine($"  {"─────────────────────────────────────────────"} {"────────────"} {"──────────"} {"─────"}");
        foreach (var r in resultado)
            Console.WriteLine($"  {r.Juego,-45} {r.Plataforma,-12} {r.Genero,-10} {r.Anyo,5}");
        Console.WriteLine();
    }

    // ===============================================================
    //  CONSULTA 3 – JOIN + GROUP
    //  Tablas: videojuegos, generos
    //  SQL:
    //    SELECT g.nombre AS Genero, COUNT(*) AS Total
    //    FROM videojuegos v
    //    JOIN generos g ON v.genero = g.codigo
    //    GROUP BY g.nombre
    //    ORDER BY Total DESC;
    // ===============================================================
    static void Consulta3_JOIN_GROUP() {
        Console.WriteLine("═══════════════════════════════════════════════════════════");
        Console.WriteLine("CONSULTA 3 – JOIN+GROUP: Cantidad de videojuegos por género");
        Console.WriteLine("───────────────────────────────────────────────────────────");
        Console.WriteLine("SQL:");
        Console.WriteLine("  SELECT g.nombre AS Genero, COUNT(*) AS Total");
        Console.WriteLine("  FROM videojuegos v");
        Console.WriteLine("  JOIN generos g ON v.genero = g.codigo");
        Console.WriteLine("  GROUP BY g.nombre");
        Console.WriteLine("  ORDER BY Total DESC;\n");

        var resultado =
            from v in videojuegos
            join g in generos on v.GeneroId equals g.Codigo
            group v by g.Nombre into grp
            orderby grp.Count() descending
            select new { Genero = grp.Key, Total = grp.Count() };

        Console.WriteLine($"  {"Género",-20} {"Total",8}");
        Console.WriteLine($"  {"────────────────────"} {"────────"}");
        foreach (var r in resultado)
            Console.WriteLine($"  {r.Genero,-20} {r.Total,8}");
        Console.WriteLine();
    }

    // ===============================================================
    //  CONSULTA 4 – JOIN + GROUP
    //  Tablas: estudiantes, ciudades, paises
    //  SQL:
    //    SELECT pa.nombre AS Pais, COUNT(*) AS CantidadEstudiantes
    //    FROM estudiantes e
    //    JOIN ciudades c ON e.CiudadTrabaja = c.codigo
    //    JOIN paises pa ON c.pais = pa.codigo
    //    GROUP BY pa.nombre
    //    HAVING COUNT(*) >= 10
    //    ORDER BY CantidadEstudiantes DESC
    //    LIMIT 15;
    // ===============================================================
    static void Consulta4_JOIN_GROUP() {
        Console.WriteLine("═══════════════════════════════════════════════════════════");
        Console.WriteLine("CONSULTA 4 – JOIN+GROUP: Estudiantes agrupados por país");
        Console.WriteLine("                        donde trabajan (mínimo 10)");
        Console.WriteLine("───────────────────────────────────────────────────────────");
        Console.WriteLine("SQL:");
        Console.WriteLine("  SELECT pa.nombre AS Pais, COUNT(*) AS CantEstudiantes");
        Console.WriteLine("  FROM estudiantes e");
        Console.WriteLine("  JOIN ciudades c ON e.CiudadTrabaja = c.codigo");
        Console.WriteLine("  JOIN paises pa ON c.pais = pa.codigo");
        Console.WriteLine("  GROUP BY pa.nombre");
        Console.WriteLine("  HAVING COUNT(*) >= 10");
        Console.WriteLine("  ORDER BY CantEstudiantes DESC LIMIT 15;\n");

        var resultado =
            (from e in estudiantes
             join c in ciudades on e.CiudadTrabaja equals c.Codigo
             join pa in paises on c.Pais equals pa.Codigo
             group e by pa.Nombre into grp
             where grp.Count() >= 10
             orderby grp.Count() descending
             select new { Pais = grp.Key, Cantidad = grp.Count() })
            .Take(15);

        Console.WriteLine($"  {"País",-40} {"Cantidad",10}");
        Console.WriteLine($"  {"────────────────────────────────────────"} {"──────────"}");
        foreach (var r in resultado)
            Console.WriteLine($"  {r.Pais,-40} {r.Cantidad,10}");
        Console.WriteLine();
    }

    // ===============================================================
    //  CONSULTA 5 – OPERACIÓN MATEMÁTICA (Promedio, Máximo, Mínimo)
    //  Tablas: estudiantes, tiposangre
    //  SQL:
    //    SELECT ts.nombre AS TipoSangre,
    //           AVG(e.Altura) AS PromedioAltura,
    //           MAX(e.Peso)   AS PesoMaximo,
    //           MIN(e.Peso)   AS PesoMinimo
    //    FROM estudiantes e
    //    JOIN tiposangre ts ON e.TipoSangre = ts.codigo
    //    GROUP BY ts.nombre
    //    ORDER BY PromedioAltura DESC;
    // ===============================================================
    static void Consulta5_Matematica() {
        Console.WriteLine("═══════════════════════════════════════════════════════════");
        Console.WriteLine("CONSULTA 5 – MATEMÁTICA: Promedio altura, peso máx/mín");
        Console.WriteLine("                         por tipo de sangre");
        Console.WriteLine("───────────────────────────────────────────────────────────");
        Console.WriteLine("SQL:");
        Console.WriteLine("  SELECT ts.nombre, AVG(e.Altura) AS PromAltura,");
        Console.WriteLine("         MAX(e.Peso) AS PesoMax, MIN(e.Peso) AS PesoMin");
        Console.WriteLine("  FROM estudiantes e");
        Console.WriteLine("  JOIN tiposangre ts ON e.TipoSangre = ts.codigo");
        Console.WriteLine("  GROUP BY ts.nombre");
        Console.WriteLine("  ORDER BY PromAltura DESC;\n");

        var resultado =
            from e in estudiantes
            join ts in tiposSangre on e.TipoSangre equals ts.Codigo
            group e by ts.Nombre into grp
            orderby grp.Average(x => x.Altura) descending
            select new {
                Tipo = grp.Key,
                PromAltura = grp.Average(x => x.Altura),
                PesoMax = grp.Max(x => x.Peso),
                PesoMin = grp.Min(x => x.Peso)
            };

        Console.WriteLine($"  {"Tipo Sangre",-12} {"Prom. Altura",14} {"Peso Máx",10} {"Peso Mín",10}");
        Console.WriteLine($"  {"────────────"} {"──────────────"} {"──────────"} {"──────────"}");
        foreach (var r in resultado)
            Console.WriteLine($"  {r.Tipo,-12} {r.PromAltura,14:F4} {r.PesoMax,10} {r.PesoMin,10}");
        Console.WriteLine();
    }

    // ===============================================================
    //  CONSULTA 6 – OPERACIÓN MATEMÁTICA (Suma)
    //  Tablas: catedras, programas
    //  SQL:
    //    SELECT pr.nombre AS Programa,
    //           SUM(c.horasdocente) AS TotalHorasDocente,
    //           SUM(c.creditos)     AS TotalCreditos
    //    FROM catedras c
    //    JOIN programas pr ON c.programa = pr.codigo
    //    GROUP BY pr.nombre;
    // ===============================================================
    static void Consulta6_Matematica() {
        Console.WriteLine("═══════════════════════════════════════════════════════════");
        Console.WriteLine("CONSULTA 6 – MATEMÁTICA: Suma de horas docente y créditos");
        Console.WriteLine("                         por programa académico");
        Console.WriteLine("───────────────────────────────────────────────────────────");
        Console.WriteLine("SQL:");
        Console.WriteLine("  SELECT pr.nombre AS Programa,");
        Console.WriteLine("         SUM(c.horasdocente) AS TotalHoras,");
        Console.WriteLine("         SUM(c.creditos) AS TotalCreditos");
        Console.WriteLine("  FROM catedras c");
        Console.WriteLine("  JOIN programas pr ON c.programa = pr.codigo");
        Console.WriteLine("  GROUP BY pr.nombre;\n");

        var resultado =
            from c in catedras
            join pr in programas on c.Programa equals pr.Codigo
            group c by pr.Nombre into grp
            select new {
                Programa = grp.Key,
                TotalHoras = grp.Sum(x => x.HorasDocente),
                TotalCreditos = grp.Sum(x => x.Creditos)
            };

        Console.WriteLine($"  {"Programa",-30} {"Total Horas",13} {"Total Créditos",16}");
        Console.WriteLine($"  {"──────────────────────────────"} {"─────────────"} {"────────────────"}");
        foreach (var r in resultado)
            Console.WriteLine($"  {r.Programa,-30} {r.TotalHoras,13} {r.TotalCreditos,16}");
        Console.WriteLine();
    }

    // ===============================================================
    //  CONSULTA 7 – DE PROPIA INVENTIVA
    //  Tablas: estudiantes, profesiones, estadocivil, colores
    //  SQL:
    //    SELECT e.Nombre1, e.Apellido1, pr.nombre AS Profesion,
    //           ec.nombre AS EstadoCivil, col.nombre AS ColorPreferido
    //    FROM estudiantes e
    //    JOIN profesiones pr ON e.Profesion = pr.codigo
    //    JOIN estadocivil ec ON e.EstadoCivil = ec.codigo
    //    JOIN colores col ON e.ColorPrefiere = col.codigo
    //    WHERE e.Peso > 80 AND e.Altura > 1.80
    //    ORDER BY e.Apellido1
    //    LIMIT 15;
    // ===============================================================
    static void Consulta7_Inventiva() {
        Console.WriteLine("═══════════════════════════════════════════════════════════");
        Console.WriteLine("CONSULTA 7 – INVENTIVA: Estudiantes con peso > 80 kg y");
        Console.WriteLine("  altura > 1.80 m, mostrando profesión, estado civil");
        Console.WriteLine("  y color preferido");
        Console.WriteLine("───────────────────────────────────────────────────────────");
        Console.WriteLine("SQL:");
        Console.WriteLine("  SELECT e.Nombre1, e.Apellido1, pr.nombre AS Profesion,");
        Console.WriteLine("         ec.nombre AS EstadoCivil, col.nombre AS ColorPref");
        Console.WriteLine("  FROM estudiantes e");
        Console.WriteLine("  JOIN profesiones pr ON e.Profesion = pr.codigo");
        Console.WriteLine("  JOIN estadocivil ec ON e.EstadoCivil = ec.codigo");
        Console.WriteLine("  JOIN colores col ON e.ColorPrefiere = col.codigo");
        Console.WriteLine("  WHERE e.Peso > 80 AND e.Altura > 1.80");
        Console.WriteLine("  ORDER BY e.Apellido1 LIMIT 15;\n");

        var resultado =
            (from e in estudiantes
             join pr in profesiones on e.Profesion equals pr.Codigo
             join ec in estadosCiviles on e.EstadoCivil equals ec.Codigo
             join col in colores on e.ColorPrefiere equals col.Codigo
             where e.Peso > 80 && e.Altura > 1.80
             orderby e.Apellido1
             select new {
                 e.Nombre1,
                 e.Apellido1,
                 Profesion = pr.Nombre.Length > 30 ? pr.Nombre[..30] + "..." : pr.Nombre,
                 EstadoCivil = ec.Nombre,
                 ColorPref = col.Nombre
             })
            .Take(15);

        Console.WriteLine($"  {"Nombre",-15} {"Apellido",-15} {"Profesión",-34} {"E.Civil",-12} {"Color Pref.",-20}");
        Console.WriteLine($"  {"───────────────"} {"───────────────"} {"──────────────────────────────────"} {"────────────"} {"────────────────────"}");
        foreach (var r in resultado)
            Console.WriteLine($"  {r.Nombre1,-15} {r.Apellido1,-15} {r.Profesion,-34} {r.EstadoCivil,-12} {r.ColorPref,-20}");
        Console.WriteLine();
    }

    // ===================== CARGA DE DATOS =====================
    static void CargarDatos() {
        string ruta = Path.Combine(AppDomain.CurrentDomain.BaseDirectory, "datos");
        // Si no encuentra en BaseDirectory, buscar junto al .csproj
        if (!Directory.Exists(ruta))
            ruta = Path.Combine(Directory.GetCurrentDirectory(), "datos");
        if (!Directory.Exists(ruta)) {
            Console.WriteLine("ERROR: No se encontró la carpeta 'datos' con los CSV.");
            Console.WriteLine("Asegúrese de que la carpeta 'datos' esté junto al archivo .csproj");
            Environment.Exit(1);
        }

        Console.WriteLine($"  Cargando datos desde: {ruta}\n");

        catedras = LeerCSV(Path.Combine(ruta, "catedras.csv"), c =>
            new Catedra(Int(c[0]), Int(c[1]), Int(c[2]), c[3], Int(c[4]),
                Int(c[5]), Int(c[6]), Int(c[7]), Int(c[8])));

        ciudades = LeerCSV(Path.Combine(ruta, "ciudades.csv"), c =>
            new Ciudad(Int(c[0]), c[1], Int(c[2])));

        colores = LeerCSV(Path.Combine(ruta, "colores.csv"), c =>
            new Color(Int(c[0]), c[1]));

        estadosCiviles = LeerCSV(Path.Combine(ruta, "estadocivil.csv"), c =>
            new EstadoCivil(Int(c[0]), c[1]));

        estudiantes = LeerCSV(Path.Combine(ruta, "estudiantes.csv"), c =>
            new Estudiante(Int(c[0]), c[1], c[2], c[3], c[4],
                Int(c[5]), Dbl(c[6]), Int(c[7]), Int(c[8]), c[9],
                Int(c[10]), Int(c[11]), Int(c[12]), c[13],
                Int(c[17]), Int(c[18])));

        facultades = LeerCSV(Path.Combine(ruta, "facultades.csv"), c =>
            new Facultad(Int(c[0]), c[1]));

        generos = LeerCSV(Path.Combine(ruta, "generos.csv"), c =>
            new Genero(Int(c[0]), c[1]));

        modalidades = LeerCSV(Path.Combine(ruta, "modalidades.csv"), c =>
            new Modalidad(Int(c[0]), c[1]));

        paises = LeerCSV(Path.Combine(ruta, "paises.csv"), c =>
            new Pais(Int(c[0]), c[1]));

        periodos = LeerCSV(Path.Combine(ruta, "periodos.csv"), c =>
            new Periodo(Int(c[0]), c[1]));

        plataformas = LeerCSV(Path.Combine(ruta, "plataformas.csv"), c =>
            new Plataforma(Int(c[0]), c[1]));

        profesiones = LeerCSV(Path.Combine(ruta, "profesiones.csv"), c =>
            new Profesion(Int(c[0]), c[1]));

        programas = LeerCSV(Path.Combine(ruta, "programas.csv"), c =>
            new Programa(Int(c[0]), c[1], Int(c[2])));

        tiposSangre = LeerCSV(Path.Combine(ruta, "tiposangre.csv"), c =>
            new TipoSangre(Int(c[0]), c[1]));

        videojuegos = LeerCSV(Path.Combine(ruta, "videojuegos.csv"), c =>
            new Videojuego(Int(c[0]), c[1], Int(c[2]), Int(c[3]), Int(c[4])));
    }

    // ===================== UTILIDADES CSV =====================
    static List<T> LeerCSV<T>(string archivo, Func<string[], T> mapear) {
        var lista = new List<T>();
        if (!File.Exists(archivo)) {
            Console.WriteLine($"  ADVERTENCIA: No se encontró {archivo}");
            return lista;
        }
        var lineas = File.ReadAllLines(archivo, System.Text.Encoding.UTF8);
        for (int i = 1; i < lineas.Length; i++) { // Saltar encabezado
            var linea = lineas[i].Trim();
            if (string.IsNullOrEmpty(linea)) continue;
            try {
                var campos = ParseCSVLine(linea);
                lista.Add(mapear(campos));
            } catch {
                // Saltar filas con formato inválido
            }
        }
        return lista;
    }

    static string[] ParseCSVLine(string linea) {
        var campos = new List<string>();
        bool enComillas = false;
        var campo = new System.Text.StringBuilder();
        for (int i = 0; i < linea.Length; i++) {
            char c = linea[i];
            if (enComillas) {
                if (c == '"' && i + 1 < linea.Length && linea[i + 1] == '"') {
                    campo.Append('"');
                    i++;
                } else if (c == '"') {
                    enComillas = false;
                } else {
                    campo.Append(c);
                }
            } else {
                if (c == '"') {
                    enComillas = true;
                } else if (c == ',') {
                    campos.Add(campo.ToString());
                    campo.Clear();
                } else {
                    campo.Append(c);
                }
            }
        }
        campos.Add(campo.ToString());
        return campos.ToArray();
    }

    static int Int(string s) => int.TryParse(s.Trim(), out int v) ? v : 0;
    static double Dbl(string s) => double.TryParse(s.Trim(),
        System.Globalization.NumberStyles.Any,
        System.Globalization.CultureInfo.InvariantCulture, out double v) ? v : 0.0;
}
