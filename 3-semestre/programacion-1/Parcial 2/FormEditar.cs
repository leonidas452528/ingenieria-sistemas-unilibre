// FormEditar.cs
using System;
using System.Windows.Forms;

namespace InventarioVideojuegos
{
    public partial class FormEditar : Form
    {
        private Videojuego _juegoAEditar;

        public FormEditar(Videojuego juego)
        {
            InitializeComponent();
            _juegoAEditar = juego;
            CargarListas();
            CargarDatosJuego();
        }

        private void CargarListas()
        {
            lstGenero.Items.AddRange(GestorJuegos.GenerosDisponibles.ToArray());
            lstDesarrolladora.Items.AddRange(GestorJuegos.DesarrolladorasDisponibles.ToArray());
        }

        private void CargarDatosJuego()
        {
            if (_juegoAEditar == null) return;

            txtNombre.Text = _juegoAEditar.Nombre;
            dtpFechaLanzamiento.Value = _juegoAEditar.FechaLanzamiento;

            if (numDuracion.Minimum <= _juegoAEditar.Duracion && _juegoAEditar.Duracion <= numDuracion.Maximum)
                numDuracion.Value = _juegoAEditar.Duracion;

            lstGenero.SelectedItem = _juegoAEditar.Genero;
            txtDescripcion.Text = _juegoAEditar.Descripcion;

            if (numPrecio.Minimum <= _juegoAEditar.Precio && _juegoAEditar.Precio <= numPrecio.Maximum)
                numPrecio.Value = _juegoAEditar.Precio;

            lstDesarrolladora.SelectedItem = _juegoAEditar.Desarrolladora;

            decimal cal = (decimal)_juegoAEditar.Calificacion;
            if (numCalificacion.Minimum <= cal && cal <= numCalificacion.Maximum)
                numCalificacion.Value = cal;

            txtTrailerUrl.Text = _juegoAEditar.TrailerUrl;
        }

        private void btnActualizar_Click(object sender, EventArgs e)
        {
            if (string.IsNullOrWhiteSpace(txtNombre.Text) ||
                string.IsNullOrWhiteSpace(txtDescripcion.Text) ||
                string.IsNullOrWhiteSpace(txtTrailerUrl.Text) ||
                lstGenero.SelectedItem == null ||
                lstDesarrolladora.SelectedItem == null)
            {
                MessageBox.Show("Falta digitar datos. Por favor, complete todos los campos.", "Error de Validación", MessageBoxButtons.OK, MessageBoxIcon.Error);
                return;
            }

            _juegoAEditar.Nombre = txtNombre.Text;
            _juegoAEditar.FechaLanzamiento = dtpFechaLanzamiento.Value;
            _juegoAEditar.Duracion = (int)numDuracion.Value;
            _juegoAEditar.Genero = lstGenero.SelectedItem.ToString();
            _juegoAEditar.Descripcion = txtDescripcion.Text;
            _juegoAEditar.Precio = numPrecio.Value;
            _juegoAEditar.Desarrolladora = lstDesarrolladora.SelectedItem.ToString();
            _juegoAEditar.Calificacion = (double)numCalificacion.Value;
            _juegoAEditar.TrailerUrl = txtTrailerUrl.Text;

            this.DialogResult = DialogResult.OK;
            this.Close();
        }
    }
}