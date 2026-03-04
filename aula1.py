import tkinter as tk
from tkinter import messagebox
import mysql.connector

def cadastrar():
    nome = entrada_nome.get() 
    endereco = entrada_endereco.get()

    if nome == "" or endereco == "":
        messagebox.showwarning("Erro", "Preencha todos os campos!")
        return
    try:
        mydb = mysql.connector.connect(
            host="localhost",
            user="root",
            password="codaboltamora",
            database="mydatabase"
        )
        mycursor = mydb.cursor()

        sql = "INSERT INTO customers (name, address) VALUES (%s, %s)"
        val = (nome, endereco)

        mycursor.execute(sql, val)
        mydb.commit()

        messagebox.showinfo("Sucesso", f"{mycursor.rowcount} registro adicionado!")

        entrada_nome.delete(0, tk.END)
        entrada_endereco.delete(0, tk.END)

        mycursor.close()
        mydb.close()

    except mysql.connector.Error as erro:
        messagebox.showerror("Erro no Banco de dados", f"Erro: {erro}")

janela = tk.Tk() 
janela.title("Cadastro de Clientes")
janela.geometry("300x250")

tk.Label(janela, text="Nome:").pack(pady=5)
entrada_nome = tk.Entry(janela)
entrada_nome.pack(pady=5)

tk.Label(janela, text="Endereço",).pack(pady=5)
entrada_endereco = tk.Entry(janela)
entrada_endereco.pack(pady=5)

botao_salvar = tk.Button(janela, text="Salvar", command=cadastrar)
botao_salvar.pack(pady=20)

janela.mainloop()