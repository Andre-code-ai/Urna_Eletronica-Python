import tkinter as tk
from tkinter import messagebox
import mysql.connector

from services.vote_service import (
    get_candidate_by_vote_number,
    register_vote,
    register_null_vote,
)


class VotingWindow:
    def __init__(self):
        self.window = tk.Tk()
        self.window.title("Voting Machine")
        self.window.geometry("800x750")

        self.entry = tk.Entry(self.window, highlightthickness=8, highlightbackground="#000000")
        self.entry.place(x=100, y=5, width=600, height=300)
        self.entry.config(font=("Arial", 30), justify="center")

        self._create_buttons()

    def _add_digit(self, n):
        self.entry.insert(tk.END, n)

    def _null_vote(self):
        try:
            register_null_vote()
            self.entry.delete(0, tk.END)
            messagebox.showinfo("Vote", "Null vote confirmed")
        except mysql.connector.Error as err:
            messagebox.showerror("Database Error", f"Error: {err}")

    def _clear_entry(self):
        self.entry.delete(0, tk.END)

    def _confirm_vote(self):
        vote_text = self.entry.get()
        if not vote_text:
            messagebox.showerror("Error", "Type a number")
            return

        try:
            vote_number = int(vote_text)
        except ValueError:
            messagebox.showerror("Error", "Type a valid number before confirming")
            return

        try:
            candidate = get_candidate_by_vote_number(vote_number)
        except mysql.connector.Error as err:
            messagebox.showerror("Database Error", f"Error: {err}")
            return

        if candidate is None:
            messagebox.showerror("Error", "Candidate does not exist")
            self.entry.delete(0, tk.END)
            return

        candidate_id, name = candidate
        if not messagebox.askyesno("Confirm Vote", f"Confirm vote in {name}?"):
            self.entry.delete(0, tk.END)
            return

        try:
            register_vote(candidate_id)
            messagebox.showinfo("Success", f"Vote confirmed in: {name}")
            self.entry.delete(0, tk.END)
        except mysql.connector.Error as err:
            messagebox.showerror("Database Error", f"Error: {err}")

    def _create_buttons(self):
        number_buttons = [
            ("1", 250, 350), ("2", 350, 350), ("3", 450, 350),
            ("4", 250, 450), ("5", 350, 450), ("6", 450, 450),
            ("7", 250, 550), ("8", 350, 550), ("9", 450, 550),
        ]
        for text, x, y in number_buttons:
            btn = tk.Button(
                self.window, text=text, bg="#000000", fg="#FFFFFF",
                command=lambda t=text: self._add_digit(t)
            )
            btn.place(x=x, y=y, width=80, height=80)

        tk.Button(
            self.window, text="0", bg="#000000", fg="#FFFFFF",
            command=lambda: self._add_digit("0")
        ).place(x=350, y=650, width=80, height=80)

        tk.Button(
            self.window, text="Null", bg="#FFFFFF", fg="#000000",
            command=self._null_vote
        ).place(x=550, y=350, width=100, height=80)

        tk.Button(
            self.window, text="Retype", bg="#E60000", fg="#000000",
            command=self._clear_entry
        ).place(x=550, y=450, width=100, height=80)

        tk.Button(
            self.window, text="Confirm", bg="#0DFF00", fg="#000000",
            command=self._confirm_vote
        ).place(x=550, y=550, width=100, height=150)

    def run(self):
        self.window.mainloop()