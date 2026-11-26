using System;
using System.Collections.ObjectModel;
using System.Globalization;
using System.Windows;
using System.Windows.Controls;

namespace CalculatorApp
{
    public class OperationHistory
    {
        public double Valor1 { get; set; }
        public string Operador { get; set; }
        public double Valor2 { get; set; }
        public string Resultado { get; set; }
    }

    public partial class MainWindow : Window
    {
        private string input = "";
        private double result = 0;
        private string operation = "";
        private ObservableCollection<OperationHistory> history = new ObservableCollection<OperationHistory>();

        public MainWindow()
        {
            InitializeComponent();
            HistoryDataGrid.ItemsSource = history;
        }

        private void Button_Click(object sender, RoutedEventArgs e)
        {
            var button = sender as Button;
            string value = button.Content.ToString();

            if ("0123456789".Contains(value))
            {
                input += value;
                ResultTextBox.Text = input;
            }
            else if (value == ".")
            {
                if (!input.Contains("."))
                {
                    if (string.IsNullOrEmpty(input))
                        input = "0.";
                    else
                        input += ".";
                    ResultTextBox.Text = input;
                }
            }
            else if ("+-*/".Contains(value))
            {
                if (!string.IsNullOrEmpty(input))
                {
                    result = double.Parse(input, CultureInfo.InvariantCulture);
                    operation = value;
                    input = "";
                    ResultTextBox.Text = "";
                }
            }
        }

        private void Clear_Click(object sender, RoutedEventArgs e)
        {
            input = "";
            result = 0;
            operation = "";
            ResultTextBox.Text = "";
        }

        private void Equals_Click(object sender, RoutedEventArgs e)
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
                ResultTextBox.Text = tempResult.ToString();
                history.Add(new OperationHistory
                {
                    Valor1 = result,
                    Operador = operation,
                    Valor2 = second,
                    Resultado = tempResult.ToString()
                });
                input = "";
                operation = "";
                result = 0;
            }
        }

        private void Backspace_Click(object sender, RoutedEventArgs e)
        {
            if (!string.IsNullOrEmpty(input))
            {
                input = input.Substring(0, input.Length - 1);
                ResultTextBox.Text = input;
            }
        }
    }
}