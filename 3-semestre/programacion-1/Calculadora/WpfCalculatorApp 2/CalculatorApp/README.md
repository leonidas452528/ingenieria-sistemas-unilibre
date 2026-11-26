# WPF Calculator Application

This is a simple WPF calculator application built using C#. The application provides basic arithmetic operations including addition, subtraction, multiplication, and division.

## Project Structure

The project consists of the following files:

- **CalculatorApp.sln**: The solution file that organizes the WPF calculator application project.
- **App.xaml**: Defines the application-level resources and the startup URI for the main window.
- **App.xaml.cs**: Contains the code-behind for the App.xaml file, initializing the application and handling application-level events.
- **MainWindow.xaml**: Defines the layout and UI elements of the main window of the calculator application.
- **MainWindow.xaml.cs**: Contains the code-behind for the MainWindow.xaml file, handling user interactions and events.
- **Models/CalculatorModel.cs**: Defines the CalculatorModel class, which contains the logic for performing calculations.
- **ViewModels/CalculatorViewModel.cs**: Implements the INotifyPropertyChanged interface, binding the UI to the CalculatorModel and managing the state of the calculator.

## Building and Running the Project

1. Open the solution file `CalculatorApp.sln` in your preferred IDE.
2. Build the solution to restore any dependencies.
3. Run the application to start using the calculator.

## Features

- Basic arithmetic operations: addition, subtraction, multiplication, and division.
- User-friendly interface for easy interaction.

## Future Enhancements

- Implement additional mathematical functions (e.g., square root, exponentiation).
- Improve the UI design for better user experience.
- Add error handling for invalid operations (e.g., division by zero).