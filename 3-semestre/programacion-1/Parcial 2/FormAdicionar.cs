// FormAdicionar.cs
using System;
using System.Windows.Forms;

namespace InventarioVideojuegos
{
    public partial class FormAdicionar : Form
    {
        public FormAdicionar()
        {
            InitializeComponent();
            // Cargar las listas aquí asegura que estén disponibles para la clase base y las derivadas.
            CargarListas();
        }

        // Hacemos este método 'protected virtual' para que las clases derivadas puedan extenderlo si es necesario.
        protected virtual void CargarListas()
        {
            lstGenero.Items.AddRange(GestorJuegos.GenerosDisponibles.ToArray());
            lstDesarrolladora.Items.AddRange(GestorJuegos.DesarrolladorasDisponibles.ToArray());
        }

        private void FormAdicionar_Load(object sender, EventArgs e)
        {
            // El contenido de este método se ha movido al constructor a través de CargarListas().
            // Se puede dejar vacío o eliminar la suscripción del evento en el .Designer.cs si se prefiere.
        }

        protected virtual void btnGuardar_Click(object sender, EventArgs e)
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

            var nuevoJuego = new Videojuego
            {
                Nombre = txtNombre.Text,
                FechaLanzamiento = dtpFechaLanzamiento.Value,
                Duracion = (int)numDuracion.Value,
                Genero = lstGenero.SelectedItem.ToString(),
                Descripcion = txtDescripcion.Text,
                Precio = numPrecio.Value,
                Desarrolladora = lstDesarrolladora.SelectedItem.ToString(),
                Calificacion = (double)numCalificacion.Value,
                TrailerUrl = txtTrailerUrl.Text
            };

            GestorJuegos.Inventario.Add(nuevoJuego);
            this.DialogResult = DialogResult.OK; // Indicar que la operación fue exitosa
            this.Close();
        }
    }
}
