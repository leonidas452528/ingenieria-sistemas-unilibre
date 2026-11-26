// GestorJuegos.cs
using System;
using System.Collections.Generic;

namespace InventarioVideojuegos
{
    public static class GestorJuegos
    {
        public static List<Videojuego> Inventario { get; set; }

        public static readonly List<string> GenerosDisponibles = new List<string> { "Terror", "RPG", "Fantasía", "Aventura", "Simulación", "Gestión", "Acción" };
        public static readonly List<string> DesarrolladorasDisponibles = new List<string> { "Ubisoft", "Microsoft", "Duality Games", "LightHouse Games", "Bloober Team", "Ninja Theory", "Gearbox", "Activision", "CD Projekt Red", "Rockstar Games", "Remedy Entertainment", "Larian Studios", "Colossal Order" };

        static GestorJuegos()
        {
            Inventario = new List<Videojuego>
            {
                new Videojuego
                {
                    Nombre = "The Witcher 3: Wild Hunt",
                    FechaLanzamiento = new DateTime(2015, 5, 19),
                    Duracion = 103,
                    Genero = "RPG",
                    Descripcion = "Un juego de rol de mundo abierto con una historia apasionante, personajes memorables y un vasto mundo por explorar.",
                    Precio = 39.99m,
                    Desarrolladora = "CD Projekt Red",
                    Calificacion = 9.7,
                    TrailerUrl = "https://www.youtube.com/watch?v=c0i88t0Kacs"
                },
                new Videojuego
                {
                    Nombre = "Red Dead Redemption 2",
                    FechaLanzamiento = new DateTime(2018, 10, 26),
                    Duracion = 80,
                    Genero = "Aventura",
                    Descripcion = "Una épica historia del oeste americano sobre honor y lealtad en los albores de la era moderna.",
                    Precio = 59.99m,
                    Desarrolladora = "Rockstar Games",
                    Calificacion = 9.8,
                    TrailerUrl = "https://www.youtube.com/watch?v=gmA6MrX81z4"
                },
                new Videojuego
                {
                    Nombre = "Alan Wake 2",
                    FechaLanzamiento = new DateTime(2023, 10, 27),
                    Duracion = 25,
                    Genero = "Terror",
                    Descripcion = "Una secuela de terror psicológico que sigue al escritor Alan Wake atrapado en una dimensión de pesadilla.",
                    Precio = 49.99m,
                    Desarrolladora = "Remedy Entertainment",
                    Calificacion = 9.0,
                    TrailerUrl = "https://www.youtube.com/watch?v=pwh4g12_v2s"
                },
                new Videojuego
                {
                    Nombre = "Baldur's Gate 3",
                    FechaLanzamiento = new DateTime(2023, 8, 3),
                    Duracion = 150,
                    Genero = "RPG",
                    Descripcion = "Un RPG de nueva generación ambientado en el mundo de Dungeons & Dragons.",
                    Precio = 59.99m,
                    Desarrolladora = "Larian Studios",
                    Calificacion = 9.6,
                    TrailerUrl = "https://www.youtube.com/watch?v=1T22pB-43_M"
                },
                new Videojuego
                {
                    Nombre = "Cyberpunk 2077",
                    FechaLanzamiento = new DateTime(2020, 12, 10),
                    Duracion = 60,
                    Genero = "RPG",
                    Descripcion = "Una aventura de acción y mundo abierto ambientada en Night City, una megalópolis obsesionada con el poder, el glamur y la modificación corporal.",
                    Precio = 29.99m,
                    Desarrolladora = "CD Projekt Red",
                    Calificacion = 8.5,
                    TrailerUrl = "https://www.youtube.com/watch?v=8X2kIfS6fb8"
                },
                new Videojuego
                {
                    Nombre = "Starfield",
                    FechaLanzamiento = new DateTime(2023, 9, 6),
                    Duracion = 90,
                    Genero = "RPG",
                    Descripcion = "El primer universo nuevo en 25 años de Bethesda Game Studios. Crea cualquier personaje que quieras y explora con una libertad sin precedentes.",
                    Precio = 69.99m,
                    Desarrolladora = "Microsoft",
                    Calificacion = 8.3,
                    TrailerUrl = "https://www.youtube.com/watch?v=kfYEiTdsyas"
                },
                new Videojuego
                {
                    Nombre = "Assassin's Creed Mirage",
                    FechaLanzamiento = new DateTime(2023, 10, 5),
                    Duracion = 20,
                    Genero = "Aventura",
                    Descripcion = "Experimenta la historia de Basim, un astuto ladrón callejero con visiones de pesadilla, en busca de respuestas y justicia.",
                    Precio = 49.99m,
                    Desarrolladora = "Ubisoft",
                    Calificacion = 7.8,
                    TrailerUrl = "https://www.youtube.com/watch?v=x55lAlFtXmw"
                },
                new Videojuego
                {
                    Nombre = "Cities: Skylines II",
                    FechaLanzamiento = new DateTime(2023, 10, 24),
                    Duracion = 120,
                    Genero = "Simulación",
                    Descripcion = "Construye una ciudad desde cero y transfórmala en la próspera metrópolis que solo tú puedes imaginar.",
                    Precio = 49.99m,
                    Desarrolladora = "Colossal Order",
                    Calificacion = 7.5,
                    TrailerUrl = "https://www.youtube.com/watch?v=Wd5HpkH_1c4"
                },
                new Videojuego
                {
                    Nombre = "Diablo IV",
                    FechaLanzamiento = new DateTime(2023, 6, 5),
                    Duracion = 50,
                    Genero = "RPG",
                    Descripcion = "Únete a la lucha por Santuario en este RPG de acción de nueva generación.",
                    Precio = 69.99m,
                    Desarrolladora = "Activision",
                    Calificacion = 8.6,
                    TrailerUrl = "https://www.youtube.com/watch?v=Ro26B394Z3s"
                },
                new Videojuego
                {
                    Nombre = "Senua's Saga: Hellblade II",
                    FechaLanzamiento = new DateTime(2024, 5, 21),
                    Duracion = 8,
                    Genero = "Aventura",
                    Descripcion = "Una brutal travesía de supervivencia a través de los mitos y el tormento de la Islandia vikinga.",
                    Precio = 49.99m,
                    Desarrolladora = "Ninja Theory",
                    Calificacion = 8.8,
                    TrailerUrl = "https://www.youtube.com/watch?v=fukja_I2Hgs"
                }
            };
        }
    }
}
