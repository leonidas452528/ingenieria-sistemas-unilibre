namespace InventarioVideojuegos
{
    partial class FormAdicionar
    {
        private System.ComponentModel.IContainer components = null;

        protected override void Dispose(bool disposing)
        {
            if (disposing && (components != null))
            {
                components.Dispose();
            }
            base.Dispose(disposing);
        }

        #region Windows Form Designer generated code

        protected void InitializeComponent()
        {
            this.lblNombre = new System.Windows.Forms.Label();
            this.txtNombre = new System.Windows.Forms.TextBox();
            this.lblFechaLanzamiento = new System.Windows.Forms.Label();
            this.dtpFechaLanzamiento = new System.Windows.Forms.DateTimePicker();
            this.lblDuracion = new System.Windows.Forms.Label();
            this.numDuracion = new System.Windows.Forms.NumericUpDown();
            this.lblGenero = new System.Windows.Forms.Label();
            this.lstGenero = new System.Windows.Forms.ListBox();
            this.lblDescripcion = new System.Windows.Forms.Label();
            this.txtDescripcion = new System.Windows.Forms.TextBox();
            this.lblPrecio = new System.Windows.Forms.Label();
            this.numPrecio = new System.Windows.Forms.NumericUpDown();
            this.lblDesarrolladora = new System.Windows.Forms.Label();
            this.lstDesarrolladora = new System.Windows.Forms.ListBox();
            this.lblCalificacion = new System.Windows.Forms.Label();
            this.numCalificacion = new System.Windows.Forms.NumericUpDown();
            this.lblTrailerUrl = new System.Windows.Forms.Label();
            this.txtTrailerUrl = new System.Windows.Forms.TextBox();
            this.btnGuardar = new System.Windows.Forms.Button();
            ((System.ComponentModel.ISupportInitialize)(this.numDuracion)).BeginInit();
            ((System.ComponentModel.ISupportInitialize)(this.numPrecio)).BeginInit();
            ((System.ComponentModel.ISupportInitialize)(this.numCalificacion)).BeginInit();
            this.SuspendLayout();
            // 
            // lblNombre
            // 
            this.lblNombre.AutoSize = true;
            this.lblNombre.Location = new System.Drawing.Point(12, 15);
            this.lblNombre.Name = "lblNombre";
            this.lblNombre.Size = new System.Drawing.Size(47, 13);
            this.lblNombre.TabIndex = 0;
            this.lblNombre.Text = "Nombre:";
            // 
            // txtNombre
            // 
            this.txtNombre.Location = new System.Drawing.Point(121, 12);
            this.txtNombre.Name = "txtNombre";
            this.txtNombre.Size = new System.Drawing.Size(251, 20);
            this.txtNombre.TabIndex = 1;
            // 
            // lblFechaLanzamiento
            // 
            this.lblFechaLanzamiento.AutoSize = true;
            this.lblFechaLanzamiento.Location = new System.Drawing.Point(12, 44);
            this.lblFechaLanzamiento.Name = "lblFechaLanzamiento";
            this.lblFechaLanzamiento.Size = new System.Drawing.Size(100, 13);
            this.lblFechaLanzamiento.TabIndex = 2;
            this.lblFechaLanzamiento.Text = "Fecha Lanzamiento:";
            // 
            // dtpFechaLanzamiento
            // 
            this.dtpFechaLanzamiento.Location = new System.Drawing.Point(121, 38);
            this.dtpFechaLanzamiento.Name = "dtpFechaLanzamiento";
            this.dtpFechaLanzamiento.Size = new System.Drawing.Size(251, 20);
            this.dtpFechaLanzamiento.TabIndex = 3;
            // 
            // lblDuracion
            // 
            this.lblDuracion.AutoSize = true;
            this.lblDuracion.Location = new System.Drawing.Point(12, 69);
            this.lblDuracion.Name = "lblDuracion";
            this.lblDuracion.Size = new System.Drawing.Size(83, 13);
            this.lblDuracion.TabIndex = 4;
            this.lblDuracion.Text = "Duración (Horas):";
            // 
            // numDuracion
            // 
            this.numDuracion.Location = new System.Drawing.Point(121, 67);
            this.numDuracion.Maximum = new decimal(new int[] { 1000, 0, 0, 0});
            this.numDuracion.Name = "numDuracion";
            this.numDuracion.Size = new System.Drawing.Size(251, 20);
            this.numDuracion.TabIndex = 5;
            // 
            // lblGenero
            // 
            this.lblGenero.AutoSize = true;
            this.lblGenero.Location = new System.Drawing.Point(12, 95);
            this.lblGenero.Name = "lblGenero";
            this.lblGenero.Size = new System.Drawing.Size(45, 13);
            this.lblGenero.TabIndex = 6;
            this.lblGenero.Text = "Género:";
            // 
            // lstGenero
            // 
            this.lstGenero.FormattingEnabled = true;
            this.lstGenero.Location = new System.Drawing.Point(121, 95);
            this.lstGenero.Name = "lstGenero";
            this.lstGenero.Size = new System.Drawing.Size(251, 69);
            this.lstGenero.TabIndex = 7;
            // 
            // lblDescripcion
            // 
            this.lblDescripcion.AutoSize = true;
            this.lblDescripcion.Location = new System.Drawing.Point(12, 173);
            this.lblDescripcion.Name = "lblDescripcion";
            this.lblDescripcion.Size = new System.Drawing.Size(66, 13);
            this.lblDescripcion.TabIndex = 8;
            this.lblDescripcion.Text = "Descripción:";
            // 
            // txtDescripcion
            // 
            this.txtDescripcion.Location = new System.Drawing.Point(121, 170);
            this.txtDescripcion.Multiline = true;
            this.txtDescripcion.Name = "txtDescripcion";
            this.txtDescripcion.ScrollBars = System.Windows.Forms.ScrollBars.Vertical;
            this.txtDescripcion.Size = new System.Drawing.Size(251, 69);
            this.txtDescripcion.TabIndex = 9;
            // 
            // lblPrecio
            // 
            this.lblPrecio.AutoSize = true;
            this.lblPrecio.Location = new System.Drawing.Point(12, 248);
            this.lblPrecio.Name = "lblPrecio";
            this.lblPrecio.Size = new System.Drawing.Size(40, 13);
            this.lblPrecio.TabIndex = 10;
            this.lblPrecio.Text = "Precio:";
            // 
            // numPrecio
            // 
            this.numPrecio.DecimalPlaces = 2;
            this.numPrecio.Location = new System.Drawing.Point(121, 246);
            this.numPrecio.Maximum = new decimal(new int[] { 1000, 0, 0, 0});
            this.numPrecio.Name = "numPrecio";
            this.numPrecio.Size = new System.Drawing.Size(251, 20);
            this.numPrecio.TabIndex = 11;
            // 
            // lblDesarrolladora
            // 
            this.lblDesarrolladora.AutoSize = true;
            this.lblDesarrolladora.Location = new System.Drawing.Point(12, 276);
            this.lblDesarrolladora.Name = "lblDesarrolladora";
            this.lblDesarrolladora.Size = new System.Drawing.Size(79, 13);
            this.lblDesarrolladora.TabIndex = 12;
            this.lblDesarrolladora.Text = "Desarrolladora:";
            // 
            // lstDesarrolladora
            // 
            this.lstDesarrolladora.FormattingEnabled = true;
            this.lstDesarrolladora.Location = new System.Drawing.Point(121, 276);
            this.lstDesarrolladora.Name = "lstDesarrolladora";
            this.lstDesarrolladora.Size = new System.Drawing.Size(251, 69);
            this.lstDesarrolladora.TabIndex = 13;
            // 
            // lblCalificacion
            // 
            this.lblCalificacion.AutoSize = true;
            this.lblCalificacion.Location = new System.Drawing.Point(12, 354);
            this.lblCalificacion.Name = "lblCalificacion";
            this.lblCalificacion.Size = new System.Drawing.Size(64, 13);
            this.lblCalificacion.TabIndex = 14;
            this.lblCalificacion.Text = "Calificación:";
            // 
            // numCalificacion
            // 
            this.numCalificacion.DecimalPlaces = 1;
            this.numCalificacion.Increment = new decimal(new int[] { 1, 0, 0, 65536});
            this.numCalificacion.Location = new System.Drawing.Point(121, 352);
            this.numCalificacion.Maximum = new decimal(new int[] { 10, 0, 0, 0});
            this.numCalificacion.Name = "numCalificacion";
            this.numCalificacion.Size = new System.Drawing.Size(251, 20);
            this.numCalificacion.TabIndex = 15;
            // 
            // lblTrailerUrl
            // 
            this.lblTrailerUrl.AutoSize = true;
            this.lblTrailerUrl.Location = new System.Drawing.Point(12, 381);
            this.lblTrailerUrl.Name = "lblTrailerUrl";
            this.lblTrailerUrl.Size = new System.Drawing.Size(61, 13);
            this.lblTrailerUrl.TabIndex = 16;
            this.lblTrailerUrl.Text = "URL Trailer:";
            // 
            // txtTrailerUrl
            // 
            this.txtTrailerUrl.Location = new System.Drawing.Point(121, 378);
            this.txtTrailerUrl.Name = "txtTrailerUrl";
            this.txtTrailerUrl.Size = new System.Drawing.Size(251, 20);
            this.txtTrailerUrl.TabIndex = 17;
            // 
            // btnGuardar
            // 
            this.btnGuardar.Location = new System.Drawing.Point(121, 415);
            this.btnGuardar.Name = "btnGuardar";
            this.btnGuardar.Size = new System.Drawing.Size(150, 35);
            this.btnGuardar.TabIndex = 18;
            this.btnGuardar.Text = "Adicionar";
            this.btnGuardar.UseVisualStyleBackColor = true;
            this.btnGuardar.Click += new System.EventHandler(this.btnGuardar_Click);
            // 
            // FormAdicionar
            // 
            this.AutoScaleDimensions = new System.Drawing.SizeF(6F, 13F);
            this.AutoScaleMode = System.Windows.Forms.AutoScaleMode.Font;
            this.ClientSize = new System.Drawing.Size(384, 462);
            this.Controls.Add(this.btnGuardar);
            this.Controls.Add(this.txtTrailerUrl);
            this.Controls.Add(this.lblTrailerUrl);
            this.Controls.Add(this.numCalificacion);
            this.Controls.Add(this.lblCalificacion);
            this.Controls.Add(this.lstDesarrolladora);
            this.Controls.Add(this.lblDesarrolladora);
            this.Controls.Add(this.numPrecio);
            this.Controls.Add(this.lblPrecio);
            this.Controls.Add(this.txtDescripcion);
            this.Controls.Add(this.lblDescripcion);
            this.Controls.Add(this.lstGenero);
            this.Controls.Add(this.lblGenero);
            this.Controls.Add(this.numDuracion);
            this.Controls.Add(this.lblDuracion);
            this.Controls.Add(this.dtpFechaLanzamiento);
            this.Controls.Add(this.lblFechaLanzamiento);
            this.Controls.Add(this.txtNombre);
            this.Controls.Add(this.lblNombre);
            this.FormBorderStyle = System.Windows.Forms.FormBorderStyle.FixedDialog;
            this.MaximizeBox = false;
            this.MinimizeBox = false;
            this.Name = "FormAdicionar";
            this.StartPosition = System.Windows.Forms.FormStartPosition.CenterParent;
            this.Text = "Adicionar Videojuego";
            this.Load += new System.EventHandler(this.FormAdicionar_Load);
            ((System.ComponentModel.ISupportInitialize)(this.numDuracion)).EndInit();
            ((System.ComponentModel.ISupportInitialize)(this.numPrecio)).EndInit();
            ((System.ComponentModel.ISupportInitialize)(this.numCalificacion)).EndInit();
            this.ResumeLayout(false);
            this.PerformLayout();

        }

        #endregion

        protected System.Windows.Forms.Label lblNombre;
        protected System.Windows.Forms.TextBox txtNombre;
        protected System.Windows.Forms.Label lblFechaLanzamiento;
        protected System.Windows.Forms.DateTimePicker dtpFechaLanzamiento;
        protected System.Windows.Forms.Label lblDuracion;
        protected System.Windows.Forms.NumericUpDown numDuracion;
        protected System.Windows.Forms.Label lblGenero;
        protected System.Windows.Forms.ListBox lstGenero;
        protected System.Windows.Forms.Label lblDescripcion;
        protected System.Windows.Forms.TextBox txtDescripcion;
        protected System.Windows.Forms.Label lblPrecio;
        protected System.Windows.Forms.NumericUpDown numPrecio;
        protected System.Windows.Forms.Label lblDesarrolladora;
        protected System.Windows.Forms.ListBox lstDesarrolladora;
        protected System.Windows.Forms.Label lblCalificacion;
        protected System.Windows.Forms.NumericUpDown numCalificacion;
        protected System.Windows.Forms.Label lblTrailerUrl;
        protected System.Windows.Forms.TextBox txtTrailerUrl;
        protected System.Windows.Forms.Button btnGuardar;
    }
}
