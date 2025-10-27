import math
import re

class CommandLineCalculator:
    def _init_(self):
        self.history = []
        self.operations = {
            '+': lambda x, y: x + y,
            '-': lambda x, y: x - y,
            '*': lambda x, y: x * y,
            '/': lambda x, y: x / y if y != 0 else "Error: Division by zero",
            '': lambda x, y: x ** y,
            '%': lambda x, y: x % y if y != 0 else "Error: Modulo by zero",
            '//': lambda x, y: x // y if y != 0 else "Error: Integer division by zero"
        }
    
    def calculate(self, expression):
        """Evaluate a mathematical expression"""
        try:
            # Remove spaces and validate expression
            expression = expression.replace(' ', '')
            
            # Handle special functions and constants
            expression = self._replace_functions(expression)
            
            # Use eval with limited built-ins for safety
            result = eval(expression, {"_builtins_": None}, {
                'math': math,
                'sin': math.sin,
                'cos': math.cos,
                'tan': math.tan,
                'log': math.log,
                'log10': math.log10,
                'sqrt': math.sqrt,
                'pi': math.pi,
                'e': math.e
            })
            
            self.history.append(f"{expression} = {result}")
            return result
        except ZeroDivisionError:
            return "Error: Division by zero"
        except ValueError as e:
            return f"Error: {str(e)}"
        except Exception as e:
            return f"Error: Invalid expression - {str(e)}"
    
    def _replace_functions(self, expression):
        """Replace common function names with math module equivalents"""
        replacements = {
            'sin': 'math.sin',
            'cos': 'math.cos',
            'tan': 'math.tan',
            'log': 'math.log',
            'log10': 'math.log10',
            'sqrt': 'math.sqrt',
            'pi': 'math.pi',
            'e': 'math.e'
        }
        
        for func, replacement in replacements.items():
            expression = re.sub(rf'\b{func}\b', replacement, expression)
        
        return expression
    
    def show_history(self):
        """Display calculation history"""
        print("\n📊 Calculation History:")
        print("-" * 30)
        for i, calculation in enumerate(self.history[-10:], 1):  # Last 10 calculations
            print(f"{i}. {calculation}")
        print("-" * 30)
    
    def clear_history(self):
        """Clear calculation history"""
        self.history.clear()
        print("History cleared!")
    
    def run(self):
        """Main calculator interface"""
        print("🧮 PYTHON COMMAND-LINE CALCULATOR")
        print("=" * 50)
        print("Operations: +, -, *, /, ** (power), % (modulo), // (floor division)")
        print("Functions: sin(), cos(), tan(), log(), log10(), sqrt()")
        print("Constants: pi, e")
        print("Commands: history, clear, exit")
        print("=" * 50)
        
        while True:
            try:
                user_input = input("\nEnter expression or command: ").strip()
                
                if user_input.lower() == 'exit':
                    print("Goodbye! 👋")
                    break
                elif user_input.lower() == 'history':
                    self.show_history()
                elif user_input.lower() == 'clear':
                    self.clear_history()
                elif user_input:
                    result = self.calculate(user_input)
                    print(f"Result: {result}")
            
            except KeyboardInterrupt:
                print("\n\nGoodbye! 👋")
                break
            except EOFError:
                print("\n\nGoodbye! 👋")
                break

# GUI Calculator using Tkinter
import tkinter as tk
from tkinter import ttk, messagebox

class GUICalculator:
    def _init_(self, root):
        self.root = root
        self.root.title("Python Calculator")
        self.root.geometry("300x400")
        self.root.resizable(False, False)
        
        self.expression = ""
        self.result_var = tk.StringVar()
        
        self.create_widgets()
    
    def create_widgets(self):
        # Result display
        display_frame = ttk.Frame(self.root)
        display_frame.pack(pady=10, padx=10, fill=tk.X)
        
        self.display = ttk.Entry(
            display_frame, 
            textvariable=self.result_var, 
            font=('Arial', 14), 
            justify='right',
            state='readonly'
        )
        self.display.pack(fill=tk.X, ipady=8)
        
        # Buttons frame
        buttons_frame = ttk.Frame(self.root)
        buttons_frame.pack(pady=10, padx=10, fill=tk.BOTH, expand=True)
        
        # Button layout
        buttons = [
            ['C', '⌫', '(', ')'],
            ['7', '8', '9', '/'],
            ['4', '5', '6', '*'],
            ['1', '2', '3', '-'],
            ['0', '.', '=', '+'],
            ['sin', 'cos', 'sqrt', '']
        ]
        
        # Create buttons
        for i, row in enumerate(buttons):
            for j, text in enumerate(row):
                if text == '=':
                    btn = ttk.Button(
                        buttons_frame, 
                        text=text, 
                        command=self.calculate,
                        style='Accent.TButton'
                    )
                elif text == 'C':
                    btn = ttk.Button(
                        buttons_frame, 
                        text=text, 
                        command=self.clear
                    )
                elif text == '⌫':
                    btn = ttk.Button(
                        buttons_frame, 
                        text=text, 
                        command=self.backspace
                    )
                else:
                    btn = ttk.Button(
                        buttons_frame, 
                        text=text, 
                        command=lambda t=text: self.button_click(t)
                    )
                
                btn.grid(row=i, column=j, sticky='nsew', padx=2, pady=2)
        
        # Configure grid weights
        for i in range(len(buttons)):
            buttons_frame.grid_rowconfigure(i, weight=1)
        for j in range(4):
            buttons_frame.grid_columnconfigure(j, weight=1)
    
    def button_click(self, char):
        """Handle button clicks"""
        if char in ['sin', 'cos', 'sqrt']:
            self.expression += f"{char}("
        else:
            self.expression += str(char)
        self.result_var.set(self.expression)
    
    def clear(self):
        """Clear the expression"""
        self.expression = ""
        self.result_var.set("")
    
    def backspace(self):
        """Remove last character"""
        self.expression = self.expression[:-1]
        self.result_var.set(self.expression)
    
    def calculate(self):
        """Evaluate the expression"""
        try:
            if not self.expression:
                return
            
            # Replace GUI symbols with Python operators
            expression = self.expression.replace('', '')
            
            # Use the command-line calculator for evaluation
            calc = CommandLineCalculator()
            result = calc.calculate(expression)
            
            if isinstance(result, (int, float)):
                self.expression = str(result)
                self.result_var.set(self.expression)
            else:
                messagebox.showerror("Error", str(result))
                self.clear()
                
        except Exception as e:
            messagebox.showerror("Error", f"Invalid expression: {str(e)}")
            self.clear()

def main():
    """Main function to choose between CLI and GUI"""
    print("🧮 PYTHON CALCULATOR")
    print("=" * 30)
    print("1. Command Line Calculator")
    print("2. GUI Calculator (Tkinter)")
    
    choice = input("\nChoose calculator type (1 or 2): ").strip()
    
    if choice == '1':
        # Run command-line calculator
        calc = CommandLineCalculator()
        calc.run()
    elif choice == '2':
        # Run GUI calculator
        root = tk.Tk()
        # Create a style for the equals button
        style = ttk.Style()
        style.configure('Accent.TButton', foreground='blue')
        app = GUICalculator(root)
        root.mainloop()
    else:
        print("Invalid choice. Running command-line calculator...")
        calc = CommandLineCalculator()
        calc.run()

if _name_ == "_main_":
    main()