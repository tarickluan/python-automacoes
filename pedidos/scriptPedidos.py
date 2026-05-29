import pandas as pd
import tkinter as tk
from tkinter import ttk

def exibir_dados():
    
    colunas_selecionadas = [coluna for coluna, var in checkboxes.items() if var.get()]
    
    
    if not colunas_selecionadas:
        tk.messagebox.showwarning("Seleção inválida", "Por favor, selecione pelo menos uma coluna")
        return
    
    tabela_window = tk.Toplevel(root)
    tabela_window.title("Exibição de Dados Selecionados")
    
    tree = ttk.Treeview(tabela_window, columns=colunas_selecionadas, show='headings')
    
    for col in colunas_selecionadas:
        tree.heading(col, text=col)
        tree.column(col, width=150, anchor='w')
        
    for index, row in df[colunas_selecionadas].iterrows():
        tree.insert("", tk.END, values=list(row))
        
        tree.pack(expand=True, fill='both')

# Read CSV file
file_path = "C:\\Users\\Tarick\\Documents\\VS CODE\\pedidos(1).csv"
df = pd.read_csv(file_path)

# Remove unnamed columns
unnamed_cols = [col for col in df.columns if 'Unnamed' in col]
print(unnamed_cols)
df = df.drop(columns=unnamed_cols)


# Force numeric columns
df['QTD'] = pd.to_numeric(df['QTD'], errors='coerce')
df['PESO PRODUTO'] = pd.to_numeric(df['PESO PRODUTO'], errors='coerce')

root = tk.Tk()
root.title("Seleção de Colunas")
root.geometry("500x400")

canvas = tk.Frame(root)
canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

scrollbar = ttk.Scrollbar(root, orient=tk.VERTICAL)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

checkbox_frame = tk.Frame(canvas)
canvas.create_window((0, 0), window=checkbox_frame, anchor="nw")

def on_frame_configure(event):
    canvas.configure(scrollregion=canvas.bbox("all"))
    
checkbox_frame.bind("<Configure>", on_frame_configure)


checkboxes = {}


for coluna in df.columns:
    var = tk.BooleanVar()
    checkbox = tk.Checkbutton(checkbox_frame, text=coluna, variable=var)
    checkbox.pack(anchor='w')
    checkboxes[coluna] = var
    
botao_exibir = tk.Button(root, text="Exibir Dados", command=exibir_dados)
botao_exibir.pack(pady=10)

canvas.configure(yscrollcommand=scrollbar.set)

# Execute
root.mainloop()

# Show the first lines to understand the file structure
# print (df.head())

# Report 1: Sales
total_qtd = df['QTD'].sum()
print(f"Total de produtos vendidos: {total_qtd}")
