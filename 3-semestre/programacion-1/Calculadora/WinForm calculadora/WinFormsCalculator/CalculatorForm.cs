using System;
using System.Windows.Forms;
using System.Collections.Generic;
using System.Globalization;

namespace WinFormsCalculator
{
    public partial class CalculatorForm : Form
    {
        private double firstNumber = 0;
        private double secondNumber = 0;
        private string operation = "";
        private bool isOperationPressed = false;
        private List<(string Operacion, string Resultado)> historial = new List<(string, string)>();

        public CalculatorForm()
        {
            InitializeComponent();
        }

        private void NumberButton_Click(object sender, EventArgs e)
        {
            if (txtDisplay.Text == "0" || isOperationPressed)
                txtDisplay.Text = "";

            isOperationPressed = false;
            Button button = (Button)sender;
            txtDisplay.Text += button.Text;
        }

        private void OperationButton_Click(object sender, EventArgs e)
        {
            Button button = (Button)sender;
            operation = button.Text;
            double.TryParse(txtDisplay.Text, NumberStyles.Any, CultureInfo.InvariantCulture, out firstNumber);
            isOperationPressed = true;
        }

        private void DecimalButton_Click(object sender, EventArgs e)
        {
            if (!txtDisplay.Text.Contains("."))
                txtDisplay.Text += ".";
        }

        private void AddToHistory(string operacion, string resultado)
        {
            historial.Add((operacion, resultado));
            dgvHistory.Rows.Add(operacion, resultado);
        }

        private void ClearButton_Click(object sender, EventArgs e)
        {
            txtDisplay.Text = "0";
            firstNumber = 0;
            secondNumber = 0;
            operation = "";
            isOperationPressed = false;
        }

        private void EqualsButton_Click(object sender, EventArgs e)
        {
            double.TryParse(txtDisplay.Text, NumberStyles.Any, CultureInfo.InvariantCulture, out secondNumber);
            double result = 0;
            string operacionCompleta = $"{firstNumber} {operation} {secondNumber}";

            switch (operation)
            {
                case "+":
                    result = firstNumber + secondNumber;
                    break;
                case "-":
                    result = firstNumber - secondNumber;
                    break;
                case "*":
                    result = firstNumber * secondNumber;
                    break;
                case "/":
                    if (secondNumber != 0)
                        result = firstNumber / secondNumber;
                    else
                    {
                        MessageBox.Show("No se puede dividir por cero");
                        return;
                    }
                    break;
            }

            txtDisplay.Text = result.ToString(CultureInfo.InvariantCulture);
            isOperationPressed = true;
            AddToHistory(operacionCompleta, result.ToString(CultureInfo.InvariantCulture));
        }
    }
}