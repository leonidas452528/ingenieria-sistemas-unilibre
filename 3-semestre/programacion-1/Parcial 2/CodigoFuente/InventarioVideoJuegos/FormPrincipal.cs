// Miembros del Equipo: [Tu Nombre Aquí]
// FormPrincipal.cs
using System;
using System.Linq;
using System.Windows.Forms;

namespace InventarioVideojuegos
{
    public partial class FormPrincipal : Form
    {
        public FormPrincipal()
        {
            InitializeComponent();
        }

        private void FormPrincipal_Load(object sender, EventArgs e)
        {
            CargarJuegos();
        }

        private void CargarJuegos()
        {
            dgvJuegos.DataSource = null;

            var listaParaMostrar = GestorJuegos.Inventario.Select(juego => new
            {
                Nombre = juego.Nombre,
                FechaDeLanzamiento = juego.FechaLanzamiento.ToShortDateString(),
                Genero = juego.Genero
            }).ToList();

            dgvJuegos.DataSource = listaParaMostrar;

            dgvJuegos.SelectionMode = DataGridViewSelectionMode.FullRowSelect;
            dgvJuegos.MultiSelect = false;
        }

        private Videojuego GetJuegoSeleccionado()
        {
            if (dgvJuegos.SelectedRows.Count == 0)
            {
                MessageBox.Show("Por favor, seleccione un juego de la lista.", "Ningún juego seleccionado", MessageBoxButtons.OK, MessageBoxIcon.Warning);
                return null;
            }

            // Obtener el nombre del juego desde la fila seleccionada
            var nombreJuegoSeleccionado = dgvJuegos.SelectedRows[0].Cells["Nombre"].Value.ToString();
            
            // Buscar el objeto Videojuego completo en la lista original usando el nombre
            // Este es el método más seguro para obtener el objeto completo
            return GestorJuegos.Inventario.FirstOrDefault(j => j.Nombre == nombreJuegoSeleccionado);
        }

        private void btnAdicionar_Click(object sender, EventArgs e)
        {
            using (FormAdicionar formAdicionar = new FormAdicionar())
            {
                // Solo recargar si el usuario guardó los cambios (presionó "Adicionar")
                if (formAdicionar.ShowDialog() == DialogResult.OK)
                    CargarJuegos();
            }
        }

        private void btnDetalles_Click(object sender, EventArgs e)
        {
            Videojuego juegoSeleccionado = GetJuegoSeleccionado();
            if (juegoSeleccionado != null)
            {
                using (FormDetalles formDetalles = new FormDetalles(juegoSeleccionado))
                {
                    formDetalles.ShowDialog();
                }
            }
        }

        private void btnEditar_Click(object sender, EventArgs e)
        {
            Videojuego juegoSeleccionado = GetJuegoSeleccionado();
            if (juegoSeleccionado != null)
            {
                using (FormEditar formEditar = new FormEditar(juegoSeleccionado))
                {
                    // Solo recargar si el usuario guardó los cambios (presionó "Actualizar")
                    if (formEditar.ShowDialog() == DialogResult.OK)
                        CargarJuegos();
                }
            }
        }

        private void btnBorrar_Click(object sender, EventArgs e)
        {
            Videojuego juegoSeleccionado = GetJuegoSeleccionado();
            if (juegoSeleccionado != null)
            {
                using (FormBorrar formBorrar = new FormBorrar(juegoSeleccionado))
                {
                    // Solo recargar si el usuario confirmó el borrado (presionó "SI")
                    if (formBorrar.ShowDialog() == DialogResult.OK)
                        CargarJuegos();
                }
            }
        }
    }
}
