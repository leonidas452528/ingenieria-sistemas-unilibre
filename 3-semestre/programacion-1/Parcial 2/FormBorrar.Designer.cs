namespace InventarioVideojuegos
{
    partial class FormBorrar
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

        private void InitializeComponent()
        {
            this.lblPregunta = new System.Windows.Forms.Label();
            this.btnSi = new System.Windows.Forms.Button();
            this.btnNo = new System.Windows.Forms.Button();
            this.lblNombreTitulo = new System.Windows.Forms.Label();
            this.lblNombreDato = new System.Windows.Forms.Label();
            this.lblGeneroDato = new System.Windows.Forms.Label();
            this.lblGeneroTitulo = new System.Windows.Forms.Label();
            this.lblDesarrolladoraDato = new System.Windows.Forms.Label();
            this.lblDesarrolladoraTitulo = new System.Windows.Forms.Label();
            this.lblFechaLanzamientoDato = new System.Windows.Forms.Label();
            this.lblFechaLanzamientoTitulo = new System.Windows.Forms.Label();
            this.lblDuracionDato = new System.Windows.Forms.Label();
            this.lblDuracionTitulo = new System.Windows.Forms.Label();
            this.lblPrecioDato = new System.Windows.Forms.Label();
            this.lblPrecioTitulo = new System.Windows.Forms.Label();
            this.lblCalificacionDato = new System.Windows.Forms.Label();
            this.lblCalificacionTitulo = new System.Windows.Forms.Label();
            this.lblDescripcionTitulo = new System.Windows.Forms.Label();
            this.txtDescripcionDato = new System.Windows.Forms.TextBox();
            this.txtTrailerUrlDato = new System.Windows.Forms.TextBox();
            this.lblTrailerUrlTitulo = new System.Windows.Forms.Label();
            this.SuspendLayout();
            // 
            // lblPregunta
            // 
            this.lblPregunta.AutoSize = true;
            this.lblPregunta.Font = new System.Drawing.Font("Microsoft Sans Serif", 9.75F, System.Drawing.FontStyle.Bold, System.Drawing.GraphicsUnit.Point, ((byte)(0)));
            this.lblPregunta.Location = new System.Drawing.Point(12, 330);
            this.lblPregunta.Name = "lblPregunta";
            this.lblPregunta.Size = new System.Drawing.Size(232, 16);
            this.lblPregunta.TabIndex = 0;
            this.lblPregunta.Text = "¿Está seguro de borrar el juego?";
            // 
            // btnSi
            // 
            this.btnSi.Location = new System.Drawing.Point(50, 365);
            this.btnSi.Name = "btnSi";
            this.btnSi.Size = new System.Drawing.Size(100, 30);
            this.btnSi.TabIndex = 1;
            this.btnSi.Text = "SI";
            this.btnSi.UseVisualStyleBackColor = true;
            this.btnSi.Click += new System.EventHandler(this.btnSi_Click);
            // 
            // btnNo
            // 
            this.btnNo.DialogResult = System.Windows.Forms.DialogResult.Cancel;
            this.btnNo.Location = new System.Drawing.Point(180, 365);
            this.btnNo.Name = "btnNo";
            this.btnNo.Size = new System.Drawing.Size(100, 30);
            this.btnNo.TabIndex = 2;
            this.btnNo.Text = "NO";
            this.btnNo.UseVisualStyleBackColor = true;
            this.btnNo.Click += new System.EventHandler(this.btnNo_Click);
            // 
            // lblNombreTitulo
            // 
            this.lblNombreTitulo.AutoSize = true;
            this.lblNombreTitulo.Font = new System.Drawing.Font("Microsoft Sans Serif", 8.25F, System.Drawing.FontStyle.Bold, System.Drawing.GraphicsUnit.Point, ((byte)(0)));
            this.lblNombreTitulo.Location = new System.Drawing.Point(12, 20);
            this.lblNombreTitulo.Name = "lblNombreTitulo";
            this.lblNombreTitulo.Size = new System.Drawing.Size(54, 13);
            this.lblNombreTitulo.TabIndex = 3;
            this.lblNombreTitulo.Text = "Nombre:";
            // 
            // lblNombreDato
            // 
            this.lblNombreDato.AutoSize = true;
            this.lblNombreDato.Location = new System.Drawing.Point(130, 20);
            this.lblNombreDato.Name = "lblNombreDato";
            this.lblNombreDato.Size = new System.Drawing.Size(35, 13);
            this.lblNombreDato.TabIndex = 4;
            this.lblNombreDato.Text = "[Dato]";
            // 
            // lblGeneroDato
            // 
            this.lblGeneroDato.AutoSize = true;
            this.lblGeneroDato.Location = new System.Drawing.Point(130, 45);
            this.lblGeneroDato.Name = "lblGeneroDato";
            this.lblGeneroDato.Size = new System.Drawing.Size(35, 13);
            this.lblGeneroDato.TabIndex = 6;
            this.lblGeneroDato.Text = "[Dato]";
            // 
            // lblGeneroTitulo
            // 
            this.lblGeneroTitulo.AutoSize = true;
            this.lblGeneroTitulo.Font = new System.Drawing.Font("Microsoft Sans Serif", 8.25F, System.Drawing.FontStyle.Bold, System.Drawing.GraphicsUnit.Point, ((byte)(0)));
            this.lblGeneroTitulo.Location = new System.Drawing.Point(12, 45);
            this.lblGeneroTitulo.Name = "lblGeneroTitulo";
            this.lblGeneroTitulo.Size = new System.Drawing.Size(52, 13);
            this.lblGeneroTitulo.TabIndex = 5;
            this.lblGeneroTitulo.Text = "Género:";
            // 
            // lblDesarrolladoraDato
            // 
            this.lblDesarrolladoraDato.AutoSize = true;
            this.lblDesarrolladoraDato.Location = new System.Drawing.Point(130, 70);
            this.lblDesarrolladoraDato.Name = "lblDesarrolladoraDato";
            this.lblDesarrolladoraDato.Size = new System.Drawing.Size(35, 13);
            this.lblDesarrolladoraDato.TabIndex = 8;
            this.lblDesarrolladoraDato.Text = "[Dato]";
            // 
            // lblDesarrolladoraTitulo
            // 
            this.lblDesarrolladoraTitulo.AutoSize = true;
            this.lblDesarrolladoraTitulo.Font = new System.Drawing.Font("Microsoft Sans Serif", 8.25F, System.Drawing.FontStyle.Bold, System.Drawing.GraphicsUnit.Point, ((byte)(0)));
            this.lblDesarrolladoraTitulo.Location = new System.Drawing.Point(12, 70);
            this.lblDesarrolladoraTitulo.Name = "lblDesarrolladoraTitulo";
            this.lblDesarrolladoraTitulo.Size = new System.Drawing.Size(92, 13);
            this.lblDesarrolladoraTitulo.TabIndex = 7;
            this.lblDesarrolladoraTitulo.Text = "Desarrolladora:";
            // 
            // lblFechaLanzamientoDato
            // 
            this.lblFechaLanzamientoDato.AutoSize = true;
            this.lblFechaLanzamientoDato.Location = new System.Drawing.Point(130, 95);
            this.lblFechaLanzamientoDato.Name = "lblFechaLanzamientoDato";
            this.lblFechaLanzamientoDato.Size = new System.Drawing.Size(35, 13);
            this.lblFechaLanzamientoDato.TabIndex = 10;
            this.lblFechaLanzamientoDato.Text = "[Dato]";
            // 
            // lblFechaLanzamientoTitulo
            // 
            this.lblFechaLanzamientoTitulo.AutoSize = true;
            this.lblFechaLanzamientoTitulo.Font = new System.Drawing.Font("Microsoft Sans Serif", 8.25F, System.Drawing.FontStyle.Bold, System.Drawing.GraphicsUnit.Point, ((byte)(0)));
            this.lblFechaLanzamientoTitulo.Location = new System.Drawing.Point(12, 95);
            this.lblFechaLanzamientoTitulo.Name = "lblFechaLanzamientoTitulo";
            this.lblFechaLanzamientoTitulo.Size = new System.Drawing.Size(116, 13);
            this.lblFechaLanzamientoTitulo.TabIndex = 9;
            this.lblFechaLanzamientoTitulo.Text = "Fecha Lanzamiento:";
            // 
            // lblDuracionDato
            // 
            this.lblDuracionDato.AutoSize = true;
            this.lblDuracionDato.Location = new System.Drawing.Point(130, 120);
            this.lblDuracionDato.Name = "lblDuracionDato";
            this.lblDuracionDato.Size = new System.Drawing.Size(35, 13);
            this.lblDuracionDato.TabIndex = 12;
            this.lblDuracionDato.Text = "[Dato]";
            // 
            // lblDuracionTitulo
            // 
            this.lblDuracionTitulo.AutoSize = true;
            this.lblDuracionTitulo.Font = new System.Drawing.Font("Microsoft Sans Serif", 8.25F, System.Drawing.FontStyle.Bold, System.Drawing.GraphicsUnit.Point, ((byte)(0)));
            this.lblDuracionTitulo.Location = new System.Drawing.Point(12, 120);
            this.lblDuracionTitulo.Name = "lblDuracionTitulo";
            this.lblDuracionTitulo.Size = new System.Drawing.Size(61, 13);
            this.lblDuracionTitulo.TabIndex = 11;
            this.lblDuracionTitulo.Text = "Duración:";
            // 
            // lblPrecioDato
            // 
            this.lblPrecioDato.AutoSize = true;
            this.lblPrecioDato.Location = new System.Drawing.Point(130, 145);
            this.lblPrecioDato.Name = "lblPrecioDato";
            this.lblPrecioDato.Size = new System.Drawing.Size(35, 13);
            this.lblPrecioDato.TabIndex = 14;
            this.lblPrecioDato.Text = "[Dato]";
            // 
            // lblPrecioTitulo
            // 
            this.lblPrecioTitulo.AutoSize = true;
            this.lblPrecioTitulo.Font = new System.Drawing.Font("Microsoft Sans Serif", 8.25F, System.Drawing.FontStyle.Bold, System.Drawing.GraphicsUnit.Point, ((byte)(0)));
            this.lblPrecioTitulo.Location = new System.Drawing.Point(12, 145);
            this.lblPrecioTitulo.Name = "lblPrecioTitulo";
            this.lblPrecioTitulo.Size = new System.Drawing.Size(47, 13);
            this.lblPrecioTitulo.TabIndex = 13;
            this.lblPrecioTitulo.Text = "Precio:";
            // 
            // lblCalificacionDato
            // 
            this.lblCalificacionDato.AutoSize = true;
            this.lblCalificacionDato.Location = new System.Drawing.Point(130, 170);
            this.lblCalificacionDato.Name = "lblCalificacionDato";
            this.lblCalificacionDato.Size = new System.Drawing.Size(35, 13);
            this.lblCalificacionDato.TabIndex = 16;
            this.lblCalificacionDato.Text = "[Dato]";
            // 
            // lblCalificacionTitulo
            // 
            this.lblCalificacionTitulo.AutoSize = true;
            this.lblCalificacionTitulo.Font = new System.Drawing.Font("Microsoft Sans Serif", 8.25F, System.Drawing.FontStyle.Bold, System.Drawing.GraphicsUnit.Point, ((byte)(0)));
            this.lblCalificacionTitulo.Location = new System.Drawing.Point(12, 170);
            this.lblCalificacionTitulo.Name = "lblCalificacionTitulo";
            this.lblCalificacionTitulo.Size = new System.Drawing.Size(77, 13);
            this.lblCalificacionTitulo.TabIndex = 15;
            this.lblCalificacionTitulo.Text = "Calificación:";
            // 
            // lblDescripcionTitulo
            // 
            this.lblDescripcionTitulo.AutoSize = true;
            this.lblDescripcionTitulo.Font = new System.Drawing.Font("Microsoft Sans Serif", 8.25F, System.Drawing.FontStyle.Bold, System.Drawing.GraphicsUnit.Point, ((byte)(0)));
            this.lblDescripcionTitulo.Location = new System.Drawing.Point(12, 195);
            this.lblDescripcionTitulo.Name = "lblDescripcionTitulo";
            this.lblDescripcionTitulo.Size = new System.Drawing.Size(78, 13);
            this.lblDescripcionTitulo.TabIndex = 17;
            this.lblDescripcionTitulo.Text = "Descripción:";
            // 
            // txtDescripcionDato
            // 
            this.txtDescripcionDato.Location = new System.Drawing.Point(15, 211);
            this.txtDescripcionDato.Multiline = true;
            this.txtDescripcionDato.Name = "txtDescripcionDato";
            this.txtDescripcionDato.ReadOnly = true;
            this.txtDescripcionDato.ScrollBars = System.Windows.Forms.ScrollBars.Vertical;
            this.txtDescripcionDato.Size = new System.Drawing.Size(307, 70);
            this.txtDescripcionDato.TabIndex = 18;
            // 
            // txtTrailerUrlDato
            // 
            this.txtTrailerUrlDato.Location = new System.Drawing.Point(15, 303);
            this.txtTrailerUrlDato.Name = "txtTrailerUrlDato";
            this.txtTrailerUrlDato.ReadOnly = true;
            this.txtTrailerUrlDato.Size = new System.Drawing.Size(307, 20);
            this.txtTrailerUrlDato.TabIndex = 20;
            // 
            // lblTrailerUrlTitulo
            // 
            this.lblTrailerUrlTitulo.AutoSize = true;
            this.lblTrailerUrlTitulo.Font = new System.Drawing.Font("Microsoft Sans Serif", 8.25F, System.Drawing.FontStyle.Bold, System.Drawing.GraphicsUnit.Point, ((byte)(0)));
            this.lblTrailerUrlTitulo.Location = new System.Drawing.Point(12, 287);
            this.lblTrailerUrlTitulo.Name = "lblTrailerUrlTitulo";
            this.lblTrailerUrlTitulo.Size = new System.Drawing.Size(72, 13);
            this.lblTrailerUrlTitulo.TabIndex = 19;
            this.lblTrailerUrlTitulo.Text = "URL Trailer:";
            // 
            // FormBorrar
            // 
            this.AcceptButton = this.btnSi;
            this.AutoScaleDimensions = new System.Drawing.SizeF(6F, 13F);
            this.AutoScaleMode = System.Windows.Forms.AutoScaleMode.Font;
            this.CancelButton = this.btnNo;
            this.ClientSize = new System.Drawing.Size(334, 411);
            this.Controls.Add(this.txtTrailerUrlDato);
            this.Controls.Add(this.lblTrailerUrlTitulo);
            this.Controls.Add(this.txtDescripcionDato);
            this.Controls.Add(this.lblDescripcionTitulo);
            this.Controls.Add(this.lblCalificacionDato);
            this.Controls.Add(this.lblCalificacionTitulo);
            this.Controls.Add(this.lblPrecioDato);
            this.Controls.Add(this.lblPrecioTitulo);
            this.Controls.Add(this.lblDuracionDato);
            this.Controls.Add(this.lblDuracionTitulo);
            this.Controls.Add(this.lblFechaLanzamientoDato);
            this.Controls.Add(this.lblFechaLanzamientoTitulo);
            this.Controls.Add(this.lblDesarrolladoraDato);
            this.Controls.Add(this.lblDesarrolladoraTitulo);
            this.Controls.Add(this.lblGeneroDato);
            this.Controls.Add(this.lblGeneroTitulo);
            this.Controls.Add(this.lblNombreDato);
            this.Controls.Add(this.lblNombreTitulo);
            this.Controls.Add(this.btnNo);
            this.Controls.Add(this.btnSi);
            this.Controls.Add(this.lblPregunta);
            this.FormBorderStyle = System.Windows.Forms.FormBorderStyle.FixedDialog;
            this.MaximizeBox = false;
            this.MinimizeBox = false;
            this.Name = "FormBorrar";
            this.StartPosition = System.Windows.Forms.FormStartPosition.CenterParent;
            this.Text = "Confirmar Borrado";
            // No se necesita el evento Load si los datos se cargan en el constructor o en FormBorrar_Load
            this.ResumeLayout(false);
            this.PerformLayout();

        }

        #endregion

        private System.Windows.Forms.Label lblPregunta;
        private System.Windows.Forms.Button btnSi;
        private System.Windows.Forms.Button btnNo;
        private System.Windows.Forms.Label lblNombreTitulo;
        private System.Windows.Forms.Label lblNombreDato;
        private System.Windows.Forms.Label lblGeneroDato;
        private System.Windows.Forms.Label lblGeneroTitulo;
        private System.Windows.Forms.Label lblDesarrolladoraDato;
        private System.Windows.Forms.Label lblDesarrolladoraTitulo;
        private System.Windows.Forms.Label lblFechaLanzamientoDato;
        private System.Windows.Forms.Label lblFechaLanzamientoTitulo;
        private System.Windows.Forms.Label lblDuracionDato;
        private System.Windows.Forms.Label lblDuracionTitulo;
        private System.Windows.Forms.Label lblPrecioDato;
        private System.Windows.Forms.Label lblPrecioTitulo;
        private System.Windows.Forms.Label lblCalificacionDato;
        private System.Windows.Forms.Label lblCalificacionTitulo;
        private System.Windows.Forms.Label lblDescripcionTitulo;
        private System.Windows.Forms.TextBox txtDescripcionDato;
        private System.Windows.Forms.TextBox txtTrailerUrlDato;
        private System.Windows.Forms.Label lblTrailerUrlTitulo;
    }
}
