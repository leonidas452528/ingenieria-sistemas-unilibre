import tkinter as tk
from tkinter import messagebox, simpledialog, ttk
import itertools

class LogicalExpertSystem:
    def __init__(self, root):
        self.root = root
        self.root.title("Calculadora Lógica Experta Pro")
        self.root.geometry("750x650")
        self.root.minsize(600, 550)
        
        # Configuración de pesos para que la ventana principal sea responsiva
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(1, weight=1)
        
        self.expressions_to_show = [] 
        self.current_tokens = []
        
        self.setup_variables()
        self.build_ui()

    def setup_variables(self):
        num_vars = simpledialog.askinteger("Configuración", "¿Cuántas variables usarás?", minvalue=1, maxvalue=5)
        if not num_vars: self.root.destroy(); return
        
        self.vars = []
        for i in range(num_vars):
            name = simpledialog.askstring("Variables", f"Nombre de variable {i+1}:")
            name = name.strip().lower() if name else f"p{i+1}"
            self.vars.append(name)
            self.expressions_to_show.append(name)

    def build_ui(self):
        # --- PANTALLA LCD RESPONSIVA ---
        self.display_frame = tk.Frame(self.root, bg="#2d3436", bd=5, relief="ridge")
        self.display_frame.grid(row=0, column=0, sticky="nsew", padx=10, pady=10)
        
        # wraplength dinámico se ajustará en un evento, aquí ponemos uno base
        self.display_label = tk.Label(self.display_frame, text="0", font=("Courier New", 22, "bold"), 
                                     bg="#acc099", fg="#2d3436", height=2, wraplength=700, anchor="e")
        self.display_label.pack(fill="both", expand=True)

        # --- BOTONES EN GRID RESPONSIVO ---
        grid_frame = tk.Frame(self.root)
        grid_frame.grid(row=1, column=0, sticky="nsew", padx=10, pady=5)
        
        for i in range(4): grid_frame.columnconfigure(i, weight=1)
        for i in range(7): grid_frame.rowconfigure(i, weight=1)

        buttons = [
            ('AC', '#d63031'), ('DEL', '#e17055'), ('(', '#636e72'), (')', '#636e72'),
            ('¬', '#2d3436'), ('∧', '#2d3436'), ('∨', '#2d3436'), ('→', '#2d3436'),
            ('↔', '#2d3436'), ('⊕', '#2d3436'), 
            ('AÑADIR PASO', '#0984e3'), ('VER RESULTADOS', '#00b894')
        ]

        r, c = 0, 0
        for v in self.vars:
            tk.Button(grid_frame, text=v, bg="#dfe6e9", font=("Arial", 12, "bold"),
                      command=lambda x=v: self.handle_btn(x)).grid(row=r, column=c, sticky="nsew", padx=2, pady=2)
            c += 1
            if c > 3: c=0; r+=1

        for (text, color) in buttons:
            action = self.open_result_window if text == 'VER RESULTADOS' else (self.queue_expr if text == 'AÑADIR PASO' else lambda x=text: self.handle_btn(x))
            span = 2 if text in ['AÑADIR PASO', 'VER RESULTADOS'] else 1
            btn = tk.Button(grid_frame, text=text, bg=color, fg="white", font=("Arial", 10, "bold"), command=action)
            btn.grid(row=r, column=c, columnspan=span, sticky="nsew", padx=2, pady=2)
            c += span
            if c > 3: c=0; r+=1

    def handle_btn(self, char):
        if char == 'AC': self.current_tokens = []
        elif char == 'DEL': 
            if self.current_tokens: self.current_tokens.pop()
        else: self.current_tokens.append(char)
        self.display_label.config(text=" ".join(self.current_tokens) if self.current_tokens else "0")

    def queue_expr(self):
        expr = " ".join(self.current_tokens)
        if expr:
            # Lógica automática: Si hay una negación de una variable base, agregarla como paso previo
            for v in self.vars:
                neg_v = f"¬ {v}"
                if neg_v in expr and neg_v not in self.expressions_to_show:
                    self.expressions_to_show.append(neg_v)
            
            if expr not in self.expressions_to_show:
                self.expressions_to_show.append(expr)
            self.current_tokens = []
            self.display_label.config(text="✓ Agregado")

    def translate_to_py(self, text):
        return text.replace('∧',' and ').replace('∨',' or ').replace('¬',' not ').replace('→',' <= ').replace('↔',' == ').replace('⊕',' != ')

    def open_result_window(self):
        if self.current_tokens: self.queue_expr()
        
        res_win = tk.Toplevel(self.root)
        res_win.title("Tabla de Verdad y Análisis de Leyes")
        res_win.geometry("900x700")
        
        # Pestañas para V/F y 0/1
        nb = ttk.Notebook(res_win)
        nb.pack(fill="both", expand=True)
        
        f_logic = ttk.Frame(nb); f_binary = ttk.Frame(nb)
        nb.add(f_logic, text="Modo V / F")
        nb.add(f_binary, text="Modo 1 / 0")

        results_cache = {expr: [] for expr in self.expressions_to_show}
        combinations = list(itertools.product([True, False], repeat=len(self.vars)))

        # Función interna para construir tablas en cada pestaña
        def build_table(parent_frame, mode):
            parent_frame.rowconfigure(0, weight=1) # Espacio para la tabla
            parent_frame.rowconfigure(1, weight=0) # Espacio para el análisis
            parent_frame.columnconfigure(0, weight=1)

            # Contenedor de tabla con scroll
            container = tk.Frame(parent_frame)
            container.grid(row=0, column=0, sticky="nsew", padx=5, pady=5)
            
            canvas = tk.Canvas(container)
            v_scroll = ttk.Scrollbar(container, orient="vertical", command=canvas.yview)
            h_scroll = ttk.Scrollbar(container, orient="horizontal", command=canvas.xview)
            inner_table = tk.Frame(canvas)

            canvas.create_window((0, 0), window=inner_table, anchor="nw")
            canvas.configure(yscrollcommand=v_scroll.set, xscrollcommand=h_scroll.set)

            # Encabezados y Filas
            for j, expr in enumerate(self.expressions_to_show):
                tk.Label(inner_table, text=expr, font=("Arial", 10, "bold"), relief="raised", width=15).grid(row=0, column=j)
                
                for i, combo in enumerate(combinations):
                    ctx = dict(zip(self.vars, combo))
                    py_expr = self.translate_to_py(expr)
                    val = eval(py_expr, {"__builtins__": None}, ctx)
                    if mode == "logic":
                        txt, color = ("V", "#27ae60") if val else ("F", "#c0392b")
                    else:
                        txt, color = ("1", "#27ae60") if val else ("0", "#c0392b")
                    
                    tk.Label(inner_table, text=txt, fg=color, font=("Arial", 10, "bold"), relief="groove", width=15).grid(row=i+1, column=j)
                    if mode == "logic": results_cache[expr].append(val)

            inner_table.update_idletasks()
            canvas.config(scrollregion=canvas.bbox("all"))
            canvas.grid(row=0, column=0, sticky="nsew")
            v_scroll.grid(row=0, column=1, sticky="ns")
            h_scroll.grid(row=1, column=0, sticky="ew")
            container.columnconfigure(0, weight=1); container.rowconfigure(0, weight=1)

            # Área de Análisis inferior (Consola)
            analysis_text = tk.Text(parent_frame, height=8, bg="#2d3436", fg="#00b894", font=("Consolas", 10))
            analysis_text.grid(row=1, column=0, sticky="ew", padx=10, pady=10)
            
            for expr in self.expressions_to_show:
                if expr not in self.vars:
                    res = results_cache[expr]
                    tipo = "TAUTOLOGÍA" if all(res) else "CONTRADICCIÓN" if not any(res) else "CONTINGENCIA"
                    analysis_text.insert("end", f"> ANALIZANDO: {expr}\n  ESTADO: {tipo}\n" + "-"*40 + "\n")
            analysis_text.config(state="disabled")

        build_table(f_logic, "logic")
        build_table(f_binary, "bin")

if __name__ == "__main__":
    root = tk.Tk()
    app = LogicalExpertSystem(root)
    root.mainloop()