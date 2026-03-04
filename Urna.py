import tkinter as tk
from tkinter import messagebox
import mysql.connector
import os
from dotenv import load_dotenv

load_dotenv("senha.env")

janela = tk.Tk()
janela.title("Voting Machine")
janela.geometry("800x750")

candidates = {
    1234: "Jampaguara",
    4567: "Shaulin",
    8989: "Kendry"
}

def data_base():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASS"),
        database=os.getenv("DB_NAME")
    )

def numbers(n):
    entry.insert(tk.END, n)

def none():
    try:
        mydb = data_base()
        cursor = mydb.cursor()
        cursor.execute("INSERT INTO votes (numbers_votes) VALUES (NULL)")
        mydb.commit()
        cursor.close()
        mydb.close()
        entry.delete(0, tk.END)
        messagebox.showinfo("Vote", "Null vote confirmed")
    except mysql.connector.Error as err:
        messagebox.showerror("Database Error", f"Error: {err}")

def retype():
    entry.delete(0, tk.END)

def confirm():
    vote_text = entry.get()
    if not vote_text:
        messagebox.showerror("Error", "Type a number")
        return
    try: 
        vote_number = int(vote_text)
        if vote_number in candidates:
            name = candidates[vote_number]
            if messagebox.askyesno("Confirm Vote", f"Confirm vote in {name}?"):
                mydb = data_base()
                mycursor = mydb.cursor()

                sql = "INSERT INTO votes (numbers_votes) VALUES (%s)"
                val = (vote_number,)

                mycursor.execute(sql, val)
                mydb.commit()

                mycursor.close()
                mydb.close()
            
                messagebox.showinfo("Sucess", f"Vote confirmed in: {name}")
                entry.delete(0, tk.END)
            else:
                entry.delete(0, tk.END)
        else:
            messagebox.showerror("Error", "Cantidate don't exist")
            entry.delete(0, tk.END)
    except mysql.connector.Error as err:
        messagebox.showerror("Database Error", f"Error: {err}")
    except ValueError:
        messagebox.showerror("Error", "Type an valid number before confirm")


entry = tk.Entry(janela, highlightthickness=8, highlightbackground="#000000")
entry.place(x=100, y=5, width=600, height=300)
entry.config(font=("Arial", 30), justify="center")

button1 = tk.Button(janela, text="1", bg="#000000", fg="#FFFFFF", command=lambda: numbers("1"))
button1.place(x=250, y=350, width=80, height=80)

button2 = tk.Button(janela, text="2", bg="#000000", fg="#FFFFFF", command=lambda: numbers("2"))
button2.place(x=350, y=350, width=80, height=80)

button3 = tk.Button(janela, text="3", bg="#000000", fg="#FFFFFF", command=lambda: numbers("3"))
button3.place(x=450, y=350, width=80, height=80)

button_Null = tk.Button(janela, text="Null", bg="#FFFFFF", fg="#000000", command= none)
button_Null.place(x=550, y=350, width=100, height=80)

button4 = tk.Button(janela, text="4", bg="#000000", fg="#FFFFFF", command=lambda: numbers("4"))
button4.place(x=250, y=450, width=80, height=80)

button5 = tk.Button(janela, text="5", bg="#000000", fg="#FFFFFF", command=lambda: numbers("5"))
button5.place(x=350, y=450, width=80, height=80)

button6 = tk.Button(janela, text="6", bg="#000000", fg="#FFFFFF", command=lambda: numbers("6"))
button6.place(x=450, y=450, width=80, height=80)

button_Retype = tk.Button(janela, text="Retype", bg="#E60000", fg="#000000", command= retype)
button_Retype.place(x=550, y=450, width=100, height=80)

button7 = tk.Button(janela, text="7", bg="#000000", fg="#FFFFFF", command=lambda: numbers("7"))
button7.place(x=250, y=550, width=80, height=80)

button8 = tk.Button(janela, text="8", bg="#000000", fg="#FFFFFF", command=lambda: numbers("8"))
button8.place(x=350, y=550, width=80, height=80)

button9 = tk.Button(janela, text="9", bg="#000000", fg="#FFFFFF", command=lambda: numbers("9"))
button9.place(x=450, y=550, width=80, height=80)

button_Confirm = tk.Button(janela, text="Confirm", bg="#0DFF00", fg="#000000", command= confirm)
button_Confirm.place(x=550, y=550, width=100, height=150)

button0 = tk.Button(janela, text="0", bg="#000000", fg="#FFFFFF", command=lambda: numbers("0"))
button0.place(x=350, y=650, width=80, height=80)

janela.mainloop()