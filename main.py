import customtkinter as ctk
from tkinter import messagebox
import consultas

ctk.set_appearance_mode("Dark")

class App(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Among Us consultas")
        self.geometry("700x650")
        
        try:
            self.df = consultas.cargar_datos()
        except Exception as e:
            messagebox.showerror("Error", f"Falla al cargar CSV: {e}")
            self.destroy()

        self.pantalla_login()

    def pantalla_login(self):
        self.frame_login = ctk.CTkFrame(self)
        self.frame_login.pack(pady=60, padx=60, fill="both", expand=True)
        ctk.CTkLabel(self.frame_login, text="Inicio", font=("Arial", 25)).pack(pady=20)
        
        self.user = ctk.CTkEntry(self.frame_login, placeholder_text="Usuario")
        self.user.pack(pady=10)
        self.password = ctk.CTkEntry(self.frame_login, placeholder_text="Contraseña", show="•")
        self.password.pack(pady=10)

        ctk.CTkButton(self.frame_login, text="Entrar", command=self.validar).pack(pady=20)

    def validar(self):
        if self.user.get() == "admin" and self.password.get() == "pwd":
            self.frame_login.destroy()
            self.pantalla_botones()
        else:
            messagebox.showerror("Error", "Credenciales incorrectas")

    def pantalla_botones(self):
        self.frame_dash = ctk.CTkFrame(self)
        self.frame_dash.pack(pady=20, padx=20, fill="both", expand=True)

        self.contenido_dash = ctk.CTkFrame(self.frame_dash, fg_color="transparent")
        self.contenido_dash.place(relx=0.5, rely=0.5, anchor="center")

        ctk.CTkLabel(self.contenido_dash, text="Consultas de Among Us", font=("Arial", 20)).grid(row=0, column=0, columnspan=2, pady=20)

        ctk.CTkButton(self.contenido_dash, text="Prob. Victoria x Tiempo", width=250, height=45, 
                      command=lambda: consultas.grafica_probabilidad_victoria_tiempo(self.df)).grid(row=1, column=0, padx=15, pady=10)

        ctk.CTkButton(self.contenido_dash, text="Kills vs Tiempo", width=250, height=45, 
                      command=lambda: consultas.grafica_asesinatos_tiempo(self.df)).grid(row=1, column=1, padx=15, pady=10)

        ctk.CTkButton(self.contenido_dash, text="Letalidad x Región", width=250, height=45, 
                      command=lambda: consultas.grafica_letalidad_region(self.df)).grid(row=2, column=0, padx=15, pady=10)

        ctk.CTkButton(self.contenido_dash, text="Victoria x Tareas", width=250, height=45, 
                      command=lambda: consultas.grafica_impacto_tareas_victoria(self.df)).grid(row=2, column=1, padx=15, pady=10)

        ctk.CTkButton(self.contenido_dash, text="Pastel de Sabotajes", width=250, height=45, 
                      command=lambda: consultas.grafica_sabotajes_pie(self.df)).grid(row=3, column=0, padx=15, pady=10)

        ctk.CTkButton(self.contenido_dash, text="Eficiencia de Tareas", width=250, height=45, 
                      command=lambda: consultas.grafica_eficiencia_tareas(self.df)).grid(row=3, column=1, padx=15, pady=10)

        ctk.CTkButton(self.contenido_dash, text="Porcentaje de Victorias vs derrotas", width=250, height=45, 
                      command=lambda: consultas.grafica_outcome_pie(self.df)).grid(row=4, column=0, padx=15, pady=10)

        ctk.CTkButton(self.contenido_dash, text="Tareas vs Resultado", width=250, height=45, 
                      command=lambda: consultas.grafica_tareas_vs_resultado(self.df)).grid(row=4, column=1, padx=15, pady=10)

        ctk.CTkButton(self.contenido_dash, text="Muertes x Minuto", width=250, height=45, 
                      command=lambda: consultas.grafica_muertes_minuto(self.df)).grid(row=5, column=0, padx=15, pady=10)

        ctk.CTkButton(self.contenido_dash, text="Tareas x Equipo", width=250, height=45, 
                      command=lambda: consultas.grafica_tareas_equipo(self.df)).grid(row=5, column=1, padx=15, pady=10)

if __name__ == "__main__":
    app = App()
    app.mainloop()