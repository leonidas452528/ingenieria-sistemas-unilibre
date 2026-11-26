// Validador de correo electrónico según los requerimientos dados
using System;
using System.Text.RegularExpressions;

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
        string correo = "ejemplo.usuario@dominio.com";
        if (EmailValidator.EsCorreoValido(correo))
            Console.WriteLine("Correo válido");
        else
            Console.WriteLine("Correo inválido");
    }
}