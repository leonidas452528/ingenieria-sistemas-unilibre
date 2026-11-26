using System;
using System.Collections.Generic;
using System.Globalization;
using System.Windows.Forms;

namespace WpfCalculatorAppWinForms
{
    public class OperationHistory
    {
        public double Valor1 { get; set; }
        public string Operador { get; set; }
        public double Valor2 { get; set; }
        public string Resultado { get; set; }
    }

    public partial class CalculatorForm : Form
    {
        private string input = "";
        private double result = 0;
        private string operation = "";
        private List<OperationHistory> history = new List<OperationHistory>();

        public CalculatorForm()
        {
            InitializeComponent();
            dataGridViewHistory.DataSource = history;
        }

        private void Button_Click(object sender, EventArgs e)
        {
            Button button = sender as Button;
            if (button == null) return;
            string buttonText = button.Text;

            if ("0123456789".Contains(buttonText))
            {
                input += buttonText;
                txtResult.Text = input;
            }
            else if (buttonText == ".")
            {
                if (!input.Contains("."))
                {
                    if (string.IsNullOrEmpty(input))
                        input = "0.";
                    else
                        input += ".";
                    txtResult.Text = input;
                }
            }
            else if ("+-*/".Contains(buttonText))
            {
                if (!string.IsNullOrEmpty(input))
                {
                    result = double.Parse(input, CultureInfo.InvariantCulture);
                    operation = buttonText;
                    input = "";
                    txtResult.Text = "";
                }
            }
        }

        private void EqualsButton_Click(object sender, EventArgs e)
        {
            if (!string.IsNullOrEmpty(input) && !string.IsNullOrEmpty(operation))
            {
                double second = double.Parse(input, CultureInfo.InvariantCulture);
                double tempResult = result;
                switch (operation)
                {
                    case "+": tempResult += second; break;
                    case "-": tempResult -= second; break;
                    case "*": tempResult *= second; break;
                    case "/": tempResult = second != 0 ? tempResult / second : double.NaN; break;
                }
                txtResult.Text = tempResult.ToString();
                history.Add(new OperationHistory
                {
                    Valor1 = result,
                    Operador = operation,
                    Valor2 = second,
                    Resultado = tempResult.ToString()
                });
                dataGridViewHistory.DataSource = null;
                dataGridViewHistory.DataSource = history;
                input = "";
                operation = "";
                result = 0;
            }
        }

        private void ClearButton_Click(object sender, EventArgs e)
        {
            input = "";
            result = 0;
            operation = "";
            txtResult.Text = "";
        }
    }
}