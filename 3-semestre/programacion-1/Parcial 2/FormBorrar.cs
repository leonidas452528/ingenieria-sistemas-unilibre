// FormBorrar.cs
using System;
using System.Windows.Forms;

namespace InventarioVideojuegos
{
    public partial class FormBorrar : Form
    {
        private Videojuego _juegoABorrar;

        public FormBorrar(Videojuego juego)
        {
            _juegoABorrar = juego;
            InitializeComponent();
            // Es mejor llamar a la carga de datos aquí, después de InitializeComponent.
            CargarDatosJuego();
        }

        private void CargarDatosJuego()
        {
            lblNombreDato.Text = _juegoABorrar.Nombre;
            lblGeneroDato.Text = _juegoABorrar.Genero;
            lblDesarrolladoraDato.Text = _juegoABorrar.Desarrolladora;
            lblFechaLanzamientoDato.Text = _juegoABorrar.FechaLanzamiento.ToShortDateString();
            lblDuracionDato.Text = $"{_juegoABorrar.Duracion} horas";
            lblPrecioDato.Text = _juegoABorrar.Precio.ToString("C"); // Formato de moneda
            lblCalificacionDato.Text = $"{_juegoABorrar.Calificacion:0.0}/10";
            txtDescripcionDato.Text = _juegoABorrar.Descripcion;
            txtTrailerUrlDato.Text = _juegoABorrar.TrailerUrl;
        }

        private void btnSi_Click(object sender, EventArgs e)
        {
            GestorJuegos.Inventario.Remove(_juegoABorrar);
            this.DialogResult = DialogResult.OK; // Indicar que la operación fue exitosa
            this.Close();
        }

        private void btnNo_Click(object sender, EventArgs e)
        {
            this.Close();
        }
    }
}
