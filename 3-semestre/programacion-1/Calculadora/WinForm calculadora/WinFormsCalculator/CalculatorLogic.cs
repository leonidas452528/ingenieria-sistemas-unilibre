using System;

public class CalculatorLogic
{
    private double result;
    private string operation;
    private double lastValue;

    public CalculatorLogic()
    {
        result = 0;
        operation = string.Empty;
        lastValue = 0;
    }

    public void SetOperation(string op)
    {
        if (operation != string.Empty)
        {
            Calculate(lastValue);
        }
        operation = op;
        lastValue = result;
        result = 0;
    }

    public void Add(double value)
    {
        result += value;
    }

    public void Subtract(double value)
    {
        result -= value;
    }

    public void Multiply(double value)
    {
        result *= value;
    }

    public void Divide(double value)
    {
        if (value != 0)
        {
            result /= value;
        }
        else
        {
            throw new DivideByZeroException("Cannot divide by zero.");
        }
    }

    public double Calculate(double value)
    {
        switch (operation)
        {
            case "+":
                Add(value);
                break;
            case "-":
                Subtract(value);
                break;
            case "*":
                Multiply(value);
                break;
            case "/":
                Divide(value);
                break;
        }
        operation = string.Empty;
        return result;
    }

    public double GetResult()
    {
        return result;
    }

    public void Clear()
    {
        result = 0;
        operation = string.Empty;
        lastValue = 0;
    }
}