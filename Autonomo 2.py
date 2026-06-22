import tkinter as tk
from tkinter import ttk, messagebox
import secrets

# --- CAPA DE LÓGICA (Motor de generación) ---
def generar_pwd_avanzado(clave, longitud, seleccion):
    subs = {'a': '@', 'e': '3', 'i': '!', 'o': '0', 's': '$', 'g': '9'}
    pwd_lista = []
    
    for char in clave:
        temp = char
        if "simb" in seleccion and char.lower() in subs and secrets.choice([True, False]):
            temp = subs[char.lower()]
        if "mayus" in seleccion and secrets.choice([True, False]):
            temp = temp.upper()
        pwd_lista.append(temp)
    
    pool = ""
    if "num" in seleccion: pool += "0123456789"
    if "simb" in seleccion: pool += "#&%?="
    
    while len(pwd_lista) < longitud:
        pos = secrets.randbelow(len(pwd_lista) + 1)
        pwd_lista.insert(pos, secrets.choice(pool if pool else "xyz"))
        
    return "".join(pwd_lista)[:longitud]

# --- CAPA DE PRESENTACIÓN (Interfaz) ---
class GeneradorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Generador Seguro v4")
        self.root.configure(bg="#2c3e50")
        self.pwd_temp = ""
        
        ttk.Label(root, text="Palabra base:", background="#2c3e50", foreground="white").pack()
        self.entry_clave = ttk.Entry(root)
        self.entry_clave.pack()
        
        ttk.Label(root, text="Longitud (6-16):", background="#2c3e50", foreground="white").pack()
        self.entry_longitud = ttk.Entry(root)
        self.entry_longitud.insert(0, "12")
        self.entry_longitud.pack()

        self.chk_mayus = tk.BooleanVar(value=True)
        self.chk_simb = tk.BooleanVar(value=True)
        self.chk_num = tk.BooleanVar(value=True)
        
        frame_chks = tk.Frame(root, bg="#2c3e50")
        frame_chks.pack(pady=5)
        tk.Checkbutton(frame_chks, text="Mayús", variable=self.chk_mayus, bg="#2c3e50", fg="white", selectcolor="#34495e").pack(side="left")
        tk.Checkbutton(frame_chks, text="Símb", variable=self.chk_simb, bg="#2c3e50", fg="white", selectcolor="#34495e").pack(side="left")
        tk.Checkbutton(frame_chks, text="Núm", variable=self.chk_num, bg="#2c3e50", fg="white", selectcolor="#34495e").pack(side="left")

        self.btn_gen = ttk.Button(root, text="Generar / Otra opción", command=self.generar)
        self.btn_gen.pack(pady=10)
        
        self.label_res = tk.Label(root, text="", font=("Courier", 16, "bold"), bg="#34495e", fg="#2ecc71", padx=10, pady=10)
        self.label_res.pack(pady=10)
        
        self.btn_aceptar = ttk.Button(root, text="¡Aceptar esta contraseña!", command=self.aceptar, state="disabled")
        self.btn_aceptar.pack(pady=5)

    def generar(self):
        try:
            long = int(self.entry_longitud.get())
            if not (6 <= long <= 16): raise ValueError
            
            sel = []
            if self.chk_mayus.get(): sel.append("mayus")
            if self.chk_simb.get(): sel.append("simb")
            if self.chk_num.get(): sel.append("num")
            
            if not sel:
                messagebox.showwarning("Atención", "Selecciona al menos una opción.")
                return

            self.pwd_temp = generar_pwd_avanzado(self.entry_clave.get(), long, sel)
            self.label_res.config(text=self.pwd_temp)
            self.btn_aceptar.config(state="normal")
        except ValueError:
            messagebox.showerror("Error", "Longitud debe ser un número entre 6 y 16.")

    def aceptar(self):
        messagebox.showinfo("Confirmado", f"Contraseña aceptada: {self.pwd_temp}")
        self.root.destroy()

root = tk.Tk()
GeneradorApp(root)
root.mainloop()