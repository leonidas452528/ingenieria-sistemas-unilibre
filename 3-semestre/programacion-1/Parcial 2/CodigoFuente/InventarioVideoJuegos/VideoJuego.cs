// Videojuego.cs
using System;

namespace InventarioVideojuegos
{
    public class Videojuego
    {
        public string Nombre { get; set; }
        public DateTime FechaLanzamiento { get; set; }
        public int Duracion { get; set; } // en horas
        public string Genero { get; set; }
        public string Descripcion { get; set; }
        public decimal Precio { get; set; }
        public string Desarrolladora { get; set; }
        public double Calificacion { get; set; } // ej. 8.5
        public string TrailerUrl { get; set; }
    }
}
