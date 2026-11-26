using System.Windows.Forms;

namespace WpfCalculatorAppWinForms
{
    partial class CalculatorForm
    {
        private System.ComponentModel.IContainer components = null;
        private System.Windows.Forms.TextBox txtResult;
        private System.Windows.Forms.DataGridView dataGridViewHistory;
        private System.Windows.Forms.Button btnClear;
        private System.Windows.Forms.Button btnEquals;
        private System.Windows.Forms.Button btnDot;
        private System.Windows.Forms.Button btnAdd;
        private System.Windows.Forms.Button btnSubtract;
        private System.Windows.Forms.Button btnMultiply;
        private System.Windows.Forms.Button btnDivide;
        private System.Windows.Forms.Button[] btnNumbers;

        protected override void Dispose(bool disposing)
        {
            if (disposing && (components != null))
                components.Dispose();
            base.Dispose(disposing);
        }

        private void InitializeComponent()
        {
            this.txtResult = new System.Windows.Forms.TextBox();
            this.dataGridViewHistory = new System.Windows.Forms.DataGridView();
            this.btnClear = new System.Windows.Forms.Button();
            this.btnEquals = new System.Windows.Forms.Button();
            this.btnDot = new System.Windows.Forms.Button();
            this.btnAdd = new System.Windows.Forms.Button();
            this.btnSubtract = new System.Windows.Forms.Button();
            this.btnMultiply = new System.Windows.Forms.Button();
            this.btnDivide = new System.Windows.Forms.Button();
            this.btnNumbers = new System.Windows.Forms.Button[10];

            // txtResult
            this.txtResult.Location = new System.Drawing.Point(12, 12);
            this.txtResult.Name = "txtResult";
            this.txtResult.ReadOnly = true;
            this.txtResult.Size = new System.Drawing.Size(210, 23);
            this.txtResult.TabIndex = 0;
            this.txtResult.TextAlign = System.Windows.Forms.HorizontalAlignment.Right;

            // dataGridViewHistory
            this.dataGridViewHistory.Location = new System.Drawing.Point(12, 180);
            this.dataGridViewHistory.Name = "dataGridViewHistory";
            this.dataGridViewHistory.Size = new System.Drawing.Size(260, 120);
            this.dataGridViewHistory.TabIndex = 1;
            this.dataGridViewHistory.ReadOnly = true;
            this.dataGridViewHistory.AutoSizeColumnsMode = System.Windows.Forms.DataGridViewAutoSizeColumnsMode.Fill;

            // btnClear
            this.btnClear.Location = new System.Drawing.Point(228, 12);
            this.btnClear.Name = "btnClear";
            this.btnClear.Size = new System.Drawing.Size(44, 23);
            this.btnClear.TabIndex = 2;
            this.btnClear.Text = "C";
            this.btnClear.Click += new System.EventHandler(this.ClearButton_Click);

            // btnEquals
            this.btnEquals.Location = new System.Drawing.Point(228, 150);
            this.btnEquals.Name = "btnEquals";
            this.btnEquals.Size = new System.Drawing.Size(44, 23);
            this.btnEquals.TabIndex = 3;
            this.btnEquals.Text = "=";
            this.btnEquals.Click += new System.EventHandler(this.EqualsButton_Click);

            // btnDot
            this.btnDot.Location = new System.Drawing.Point(12, 150);
            this.btnDot.Name = "btnDot";
            this.btnDot.Size = new System.Drawing.Size(44, 23);
            this.btnDot.TabIndex = 4;
            this.btnDot.Text = ".";
            this.btnDot.Click += new System.EventHandler(this.Button_Click);

            // btnAdd
            this.btnAdd.Location = new System.Drawing.Point(228, 42);
            this.btnAdd.Name = "btnAdd";
            this.btnAdd.Size = new System.Drawing.Size(44, 23);
            this.btnAdd.TabIndex = 5;
            this.btnAdd.Text = "+";
            this.btnAdd.Click += new System.EventHandler(this.Button_Click);

            // btnSubtract
            this.btnSubtract.Location = new System.Drawing.Point(228, 72);
            this.btnSubtract.Name = "btnSubtract";
            this.btnSubtract.Size = new System.Drawing.Size(44, 23);
            this.btnSubtract.TabIndex = 6;
            this.btnSubtract.Text = "-";
            this.btnSubtract.Click += new System.EventHandler(this.Button_Click);

            // btnMultiply
            this.btnMultiply.Location = new System.Drawing.Point(228, 102);
            this.btnMultiply.Name = "btnMultiply";
            this.btnMultiply.Size = new System.Drawing.Size(44, 23);
            this.btnMultiply.TabIndex = 7;
            this.btnMultiply.Text = "*";
            this.btnMultiply.Click += new System.EventHandler(this.Button_Click);

            // btnDivide
            this.btnDivide.Location = new System.Drawing.Point(228, 126);
            this.btnDivide.Name = "btnDivide";
            this.btnDivide.Size = new System.Drawing.Size(44, 23);
            this.btnDivide.TabIndex = 8;
            this.btnDivide.Text = "/";
            this.btnDivide.Click += new System.EventHandler(this.Button_Click);

            // btnNumbers (0-9)
            for (int i = 0; i < 10; i++)
            {
                this.btnNumbers[i] = new System.Windows.Forms.Button();
                this.btnNumbers[i].Size = new System.Drawing.Size(44, 23);
                this.btnNumbers[i].TabIndex = 9 + i;
                this.btnNumbers[i].Text = i.ToString();
                this.btnNumbers[i].Name = "btn" + i.ToString();
                this.btnNumbers[i].Click += new System.EventHandler(this.Button_Click);
            }
            // Position numbers (simple grid)
            int xBase = 12, yBase = 42, xStep = 58, yStep = 36;
            int[,] positions = { {0,3}, {1,3}, {2,3}, {0,2}, {1,2}, {2,2}, {0,1}, {1,1}, {2,1}, {1,4} };
            for (int i = 1; i <= 9; i++)
                this.btnNumbers[i].Location = new System.Drawing.Point(xBase + xStep * (positions[i][0]), yBase + yStep * (positions[i][1]));
            this.btnNumbers[0].Location = new System.Drawing.Point(xBase + xStep * (positions[0][0]), yBase + yStep * (positions[0][1]));

            // Add controls
            this.Controls.Add(this.txtResult);
            this.Controls.Add(this.dataGridViewHistory);
            this.Controls.Add(this.btnClear);
            this.Controls.Add(this.btnEquals);
            this.Controls.Add(this.btnDot);
            this.Controls.Add(this.btnAdd);
            this.Controls.Add(this.btnSubtract);
            this.Controls.Add(this.btnMultiply);
            this.Controls.Add(this.btnDivide);
            for (int i = 0; i < 10; i++)
                this.Controls.Add(this.btnNumbers[i]);

            this.ClientSize = new System.Drawing.Size(284, 311);
            this.Name = "CalculatorForm";
            this.Text = "Calculadora WinForms";
        }
    }
}