import customtkinter as ctk
from tkinter import messagebox, filedialog
import math
import os

class CalculadoraEdu(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("SVP EDU - Calculadora com Exportação")
        self.geometry("850x550")
        ctk.set_appearance_mode("dark")
        
        # Variável para armazenar o último resultado calculado para exportação
        self.ultimo_resultado = ""

        # Layout (Sidebar + Main)
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self.setup_sidebar()
        
        self.tabview = ctk.CTkTabview(self)
        self.tabview.grid(row=0, column=1, padx=20, pady=20, sticky="nsew")
        
        self.tabview.add("1º Grau")
        self.tabview.add("2º Grau")
        
        self.setup_primeiro_grau()
        self.setup_segundo_grau()

    def setup_sidebar(self):
        self.sidebar = ctk.CTkFrame(self, width=220, corner_radius=0)
        self.sidebar.grid(row=0, column=0, sticky="nsew")
        
        ctk.CTkLabel(self.sidebar, text="SVP EDU", font=("Roboto", 24, "bold"), text_color="#2ecc71").pack(pady=30)
        
        ctk.CTkButton(self.sidebar, text="Ver Teoria", fg_color="#34495e", command=self.mostrar_teoria).pack(pady=10, padx=20)
        
        # Botão de Exportar
        self.btn_exportar = ctk.CTkButton(self.sidebar, text="Guardar Estudo (.txt)", fg_color="#27ae60", 
                                          hover_color="#1e8449", command=self.exportar_resultado)
        self.btn_exportar.pack(pady=10, padx=20)
        
        self.btn_limpar = ctk.CTkButton(self.sidebar, text="Limpar Tudo", fg_color="#c0392b", command=self.limpar_campos)
        self.btn_limpar.pack(pady=10, padx=20)

    def setup_primeiro_grau(self):
        tab = self.tabview.tab("1º Grau")
        ctk.CTkLabel(tab, text="Equação: ax + b = 0", font=("Roboto", 22, "bold")).pack(pady=20)
        
        self.entry_a1 = ctk.CTkEntry(tab, placeholder_text="Valor de a", width=250, height=40)
        self.entry_a1.pack(pady=10)
        
        self.entry_b1 = ctk.CTkEntry(tab, placeholder_text="Valor de b", width=250, height=40)
        self.entry_b1.pack(pady=10)
        
        ctk.CTkButton(tab, text="CALCULAR", fg_color="#2ecc71", command=self.calc_primeiro_grau).pack(pady=20)
        
        self.res_1 = ctk.CTkLabel(tab, text="Aguardando dados...", font=("Roboto", 16), text_color="gray")
        self.res_1.pack(pady=20)

    def setup_segundo_grau(self):
        tab = self.tabview.tab("2º Grau")
        ctk.CTkLabel(tab, text="Equação: ax² + bx + c = 0", font=("Roboto", 22, "bold")).pack(pady=20)
        
        self.entry_a2 = ctk.CTkEntry(tab, placeholder_text="Valor de a", width=250)
        self.entry_a2.pack(pady=5)
        self.entry_b2 = ctk.CTkEntry(tab, placeholder_text="Valor de b", width=250)
        self.entry_b2.pack(pady=5)
        self.entry_c2 = ctk.CTkEntry(tab, placeholder_text="Valor de c", width=250)
        self.entry_c2.pack(pady=5)
        
        ctk.CTkButton(tab, text="CALCULAR RAÍZES", fg_color="#3498db", command=self.calc_segundo_grau).pack(pady=20)
        
        self.res_2 = ctk.CTkLabel(tab, text="Aguardando dados...", font=("Roboto", 15), justify="left")
        self.res_2.pack(pady=10)

    def calc_primeiro_grau(self):
        try:
            a = float(self.entry_a1.get().replace(",", "."))
            b = float(self.entry_b1.get().replace(",", "."))
            if a == 0:
                self.res_1.configure(text="Erro: 'a' não pode ser 0", text_color="#e74c3c")
                return
            x = -b / a
            resultado = f"EQUAÇÃO DO 1º GRAU\nEntradas: a={a}, b={b}\nPasso: x = -({b}) / {a}\nResultado: x = {x:.2f}"
            self.ultimo_resultado = resultado
            self.res_1.configure(text=f"x = {x:.2f}", text_color="#2ecc71")
        except:
            messagebox.showerror("Erro", "Formato numérico inválido.")

    def calc_segundo_grau(self):
        try:
            a = float(self.entry_a2.get().replace(",", "."))
            b = float(self.entry_b2.get().replace(",", "."))
            c = float(self.entry_c2.get().replace(",", "."))
            
            if a == 0:
                self.res_2.configure(text="Erro: 'a' não pode ser 0", text_color="#e74c3c")
                return
            
            delta = (b**2) - (4 * a * c)
            res_txt = f"EQUAÇÃO DO 2º GRAU\nEntradas: a={a}, b={b}, c={c}\nDelta (Δ): {delta:.2f}\n"
            
            if delta < 0:
                res_txt += "Raízes: Não existem raízes reais para Δ negativo."
                self.res_2.configure(text=f"Δ = {delta:.2f}\nSem raízes reais.", text_color="#e74c3c")
            else:
                x1 = (-b + math.sqrt(delta)) / (2 * a)
                x2 = (-b - math.sqrt(delta)) / (2 * a)
                res_txt += f"x' = {x1:.2f}\nx'' = {x2:.2f}"
                self.res_2.configure(text=f"Δ = {delta:.2f}\nx' = {x1:.2f}\nx'' = {x2:.2f}", text_color="#2ecc71")
            
            self.ultimo_resultado = res_txt
        except:
            messagebox.showerror("Erro", "Formato numérico inválido.")

    def exportar_resultado(self):
        if not self.ultimo_resultado:
            messagebox.showwarning("Aviso", "Faça um cálculo primeiro antes de guardar!")
            return
        
        caminho = filedialog.asksaveasfilename(defaultextension=".txt", 
                                               filetypes=[("Arquivo de Texto", "*.txt")],
                                               title="Guardar Estudo")
        if caminho:
            try:
                with open(caminho, "w", encoding="utf-8") as f:
                    f.write("SVP EDU - RELATÓRIO DE ESTUDO\n")
                    f.write("-" * 30 + "\n")
                    f.write(self.ultimo_resultado)
                messagebox.showinfo("Sucesso", "Cálculo guardado com sucesso!")
            except Exception as e:
                messagebox.showerror("Erro", f"Falha ao guardar arquivo: {e}")

    def limpar_campos(self):
        for entry in [self.entry_a1, self.entry_b1, self.entry_a2, self.entry_b2, self.entry_c2]:
            entry.delete(0, "end")
        self.res_1.configure(text="Aguardando dados...", text_color="gray")
        self.res_2.configure(text="Aguardando dados...", text_color="gray")
        self.ultimo_resultado = ""

    def mostrar_teoria(self):
        teoria_win = ctk.CTkToplevel(self)
        teoria_win.title("Conceitos Matemáticos")
        teoria_win.geometry("450x350")
        teoria_win.attributes("-topmost", True)
        
        texto = (
            "1º Grau (ax + b = 0):\n"
            "O objetivo é isolar o X. O termo 'b' muda de lado\n"
            "com o sinal oposto e o 'a' divide o resultado.\n\n"
            "2º Grau (ax² + bx + c = 0):\n"
            "Usamos Bhaskara. O determinante (Δ) decide se há\n"
            "soluções: se Δ < 0, a parábola não toca o eixo X."
        )
        ctk.CTkLabel(teoria_win, text=texto, font=("Roboto", 13), justify="left", padx=20, pady=20).pack()

if __name__ == "__main__":
    app = CalculadoraEdu()
    app.mainloop()