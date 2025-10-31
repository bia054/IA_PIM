from ia_decisao import sugerir_data, buscar_aluno_por_nome, alunos_para_reforco
import tkinter as tk

def iniciar_ia(frame):
    for widget in frame.winfo_children():
        widget.destroy()

    tk.Label(frame, text="IA Inteligente", font=("arial",16)).pack(pady=10)

    #sugestao data,
    tk.Label(frame, text="tipo de atividade:").pack()
    tipo_var=tk.StringVar()
    tk.OptionMenu(frame, tipo_var, "prova", "trabalho", "projeto").pack()

    tk.Label(frame, text="urgencia:").pack()
    urgencia_var=tk.StringVar()
    tk.OptionMenu(frame, urgencia_var, "alta", "media", "baixa").pack()

    def mostrar_data():
        data=sugerir_data(tipo_var.get(), urgencia_var.get())
        tk.Label(frame, text=f"Sugestao:{data.strftime('%d/%m/%y')}", fg="blue").pack()

    tk.Button(frame, text="Sugerir Data", command=mostrar_data).pack(pady=5)

    # Busca de aluno
    tk.Label(frame, text="Buscar aluno:").pack()
    busca_entry = tk.Entry(frame)
    busca_entry.pack()

    def buscar():
        resultados = buscar_aluno_por_nome(busca_entry.get())
        if resultados:
            nomes = ", ".join([r["nome"] for r in resultados])
            tk.Label(frame, text=f"🔍 Encontrado(s): {nomes}", fg="green").pack()
        else:
            tk.Label(frame, text="Nenhum aluno encontrado.", fg="red").pack()

    tk.Button(frame, text="Buscar", command=buscar).pack(pady=5)

    # Alunos para reforço
    def mostrar_reforco():
        alunos = alunos_para_reforco()
        if alunos:
            nomes = ", ".join([a["nome"] for a in alunos])
            tk.Label(frame, text=f"Reforço sugerido para: {nomes}", fg="orange").pack()
        else:
            tk.Label(frame, text="Todos os alunos estão com bom desempenho.", fg="blue").pack()

    tk.Button(frame, text="Analisar Reforço", command=mostrar_reforco).pack(pady=10)
