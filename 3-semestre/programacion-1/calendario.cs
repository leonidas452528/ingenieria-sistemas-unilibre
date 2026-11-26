using System;
using System.Globalization;
using System.Text.RegularExpressions;
using System.Linq;
using System.Collections.Generic;
using System.Threading.Tasks;

namespace ejemplo
{
    // Clase para validar fechas
    public class Validando
    {
        // Método público para validar una fecha completa
        public bool Fecha(int dia, int mes, int year)
        {
            return DiaValido(dia, mes, year) && MesValido(mes) && YearValido(year);
        }

        // Método privado para validar el día
        private bool DiaValido(int dia, int mes, int year)
        {
            if (dia < 1) return false;
            int[] diasPorMes = { 31, Bisiesto(year) ? 29 : 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31 };
            if (mes < 1 || mes > 12) return false;
            return dia <= diasPorMes[mes - 1];
        }

        // Método privado para validar el mes
        private bool MesValido(int mes)
        {
            return mes >= 1 && mes <= 12;
        }

        // Método privado para validar el año
        private bool YearValido(int year)
        {
            return year > 0;
        }

        // Método privado para saber si el año es bisiesto
        private bool Bisiesto(int year)
        {
            return (year % 4 == 0 && year % 100 != 0) || (year % 400 == 0);
        }
    }

    // Ejemplo de uso
    class Program
    {
        static void Main()
        {
            Validando validador = new Validando();

            // Datos de ejemplo
            var fechas = new List<(int dia, int mes, int year, string descripcion)>
            {
                (29, 2, 2024, "Bisiesto, debe ser válido"),
                (29, 2, 2023, "No bisiesto, debe ser inválido"),
                (31, 4, 2025, "Abril tiene 30 días, debe ser inválido"),
                (15, 8, 2025, "Fecha válida"),
                (0, 1, 2025, "Día cero, inválido"),
                (10, 13, 2025, "Mes 13, inválido"),
                (25, 12, -5, "Año negativo, inválido"),
                (1, 1, 2025, "Primer día del año, válido"),
                (31, 12, 2025, "Último día del año, válido")
            };

            foreach (var f in fechas)
            {
                bool resultado = validador.Fecha(f.dia, f.mes, f.year);
                Console.WriteLine($"Fecha: {f.dia}/{f.mes}/{f.year} => {(resultado ? "Válida" : "Inválida")} ({f.descripcion})");
            }
        }
    }
}