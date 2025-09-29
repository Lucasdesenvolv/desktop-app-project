import tkinter as tk
from tkinter import ttk

def create_main_window():
    root = tk.Tk()
    root.title("Minha Aplicação Desktop")

    # Frame principal
    main_frame = ttk.Frame(root, padding="10 10 10 10")
    main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

    # Label de boas-vindas
    welcome_label = ttk.Label(main_frame, text="Bem-vindo à sua Aplicação Desktop!")
    welcome_label.grid(row=0, column=0, columnspan=2, pady=10)

    # Botão de exemplo
    example_button = ttk.Button(main_frame, text="Clique-me", command=lambda: print("Botão clicado!"))
    example_button.grid(row=1, column=0, pady=5)

    # Campo de entrada de texto
    entry_label = ttk.Label(main_frame, text="Digite algo:")
    entry_label.grid(row=2, column=0, sticky=tk.W, pady=5)
    text_entry = ttk.Entry(main_frame, width=30)
    text_entry.grid(row=2, column=1, pady=5)

    root.mainloop()

if __name__ == "__main__":
    create_main_window()


