// Validador de correo electrónico según los requerimientos dados
using System;
using System.Text.RegularExpressions;
using System.Collections.Generic;

public class EmailValidator
{
    public static bool EsCorreoValido(string email)
    {
        // 1. Solo un @
        if (email.Split('@').Length != 2)
            return false;

        // 2. Texto después del @
        var partes = email.Split('@');
        if (string.IsNullOrWhiteSpace(partes[1]))
            return false;

        // 3. Dominio con al menos un punto
        if (!partes[1].Contains("."))
            return false;

        // 4. No debe tener caracteres especiales (solo letras, números, puntos, guion y guion bajo)
        if (!Regex.IsMatch(email, @"^[a-zA-Z0-9._@-]+$"))
            return false;

        // 5. Texto antes de la arroba
        if (string.IsNullOrWhiteSpace(partes[0]))
            return false;

        // 6. No dos o más puntos seguidos
        if (email.Contains(".."))
            return false;

        // 7. No debe tener espacios
        if (email.Contains(" "))
            return false;

        return true;
    }
}

// Ejemplo de uso
class Program
{
    static void Main()
    {
        // Diccionario de correos: clave = correo, valor = descripción
        var correos = new Dictionary<string, string>
        {
            // Correos válidos
            { "juan.perez@correo.com", "Válido" },
            { "maria_123@dominio.co", "Válido" },
            { "usuario-test@empresa.org", "Válido" },
            { "a@b.co", "Válido" },

            // Correos inválidos
            { "sinarroba.com", "No tiene @" },
            { "dos@@arrobas.com", "Tiene dos @" },
            { "usuario@.com", "No hay texto antes del punto en el dominio" },
            { "usuario@dominio", "Dominio sin punto" },
            { "usuario@dominio..com", "Dos puntos seguidos" },
            { "usuario@dominio.c om", "Espacio en el dominio" },
            { "usua rio@dominio.com", "Espacio en el usuario" },
            { "usuario@dominio!.com", "Caracter especial (!)" },
            { "@dominio.com", "No hay texto antes de la @" },
            { "usuario@", "No hay texto después de la @" }
        };

        foreach (var correo in correos)
        {
            bool valido = EmailValidator.EsCorreoValido(correo.Key);
            Console.WriteLine($"{correo.Key,-30} => {(valido ? "Válido" : "Inválido")} ({correo.Value})");
        }
    }
}