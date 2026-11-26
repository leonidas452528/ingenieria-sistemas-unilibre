// FormDetalles.cs
using System;
using System.Drawing;
using System.Windows.Forms;

namespace InventarioVideojuegos
{
    public partial class FormDetalles : Form
    {
        public FormDetalles(Videojuego juego)
        {
            InitializeComponent();
            CargarDatos(juego);
        }

        private void CargarDatos(Videojuego juego)
        {
            this.Text = $"Detalles de: {juego.Nombre}";
            this.Size = new Size(400, 350);
            this.StartPosition = FormStartPosition.CenterParent;

            string detalles = $"Nombre: {juego.Nombre}\n\n" +
                              $"Fecha de Lanzamiento: {juego.FechaLanzamiento.ToLongDateString()}\n" +
                              $"Duración: {juego.Duracion} horas\n" +
                              $"Género: {juego.Genero}\n" +
                              $"Precio: {juego.Precio:C}\n" + // Formato de moneda
                              $"Desarrolladora: {juego.Desarrolladora}\n" +
                              $"Calificación: {juego.Calificacion:0.0}/10\n\n" +
                              $"Descripción: {juego.Descripcion}";

            Label lblDetalles = new Label();
            lblDetalles.Text = detalles;
            lblDetalles.Dock = DockStyle.Fill;
            lblDetalles.Padding = new Padding(10);
            lblDetalles.Font = new Font("Arial", 10);
            this.Controls.Add(lblDetalles);
        }

        // Este método es necesario porque la clase es 'partial' y espera un InitializeComponent
        private void InitializeComponent()
        {
            this.components = new System.ComponentModel.Container();
            this.AutoScaleMode = System.Windows.Forms.AutoScaleMode.Font;
            this.Text = "FormDetalles";
        }
        private System.ComponentModel.IContainer components = null;
    }
}
