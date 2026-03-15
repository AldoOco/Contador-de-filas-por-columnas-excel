import tkinter as tk
from tkinter import filedialog, ttk
import pandas as pd
import os

BG_COLOR = "#1e1e1e"
FG_COLOR = "#ffffff"
BTN_COLOR = "#2d2d2d"
TEXT_BG = "#252526"
TEXT_FG = "#ffffff"

def cargar_archivo():
    archivo = filedialog.askopenfilename(
        title="Seleccionar archivo",
        filetypes=[
            ("Archivos Excel", "*.xlsx *.xls"),
            ("Archivos CSV", "*.csv")
        ]
    )

    if archivo:
        global df
        extension = os.path.splitext(archivo)[1].lower()

        try:
            if extension in [".xlsx", ".xls"]:
                df = pd.read_excel(archivo)

            elif extension == ".csv":
                df = pd.read_csv(archivo)

            columnas = list(df.columns)

            combo_columnas['values'] = columnas
            combo_columnas.current(0)

            resultado_text.delete(1.0, tk.END)
            resultado_text.insert(tk.END, f"Archivo cargado:\n{archivo}\n\nColumnas detectadas:\n")

            for col in columnas:
                resultado_text.insert(tk.END, f"- {col}\n")

        except Exception as e:
            resultado_text.delete(1.0, tk.END)
            resultado_text.insert(tk.END, f"Error al leer el archivo:\n{str(e)}")


def analizar():
    columna = combo_columnas.get()

    if columna and df is not None:

        conteo = df[columna].value_counts()

        resultado_text.delete(1.0, tk.END)
        resultado_text.insert(tk.END, f"Resultados para la columna: {columna}\n\n")

        for valor, cantidad in conteo.items():
            resultado_text.insert(tk.END, f"{valor} : {cantidad} veces\n")


# Ventana principal
ventana = tk.Tk()
ventana.title("Contador de valores en Excel / CSV")
ventana.geometry("650x500")
ventana.configure(bg=BG_COLOR)

df = None

# Botón cargar archivo
# btn_cargar = tk.Button(ventana, text="Cargar archivo Excel o CSV", command=cargar_archivo)
btn_cargar = tk.Button(
    ventana,
    text="Cargar archivo Excel o CSV",
    command=cargar_archivo,
    bg=BTN_COLOR,
    fg=FG_COLOR,
    activebackground="#3c3c3c",
    activeforeground=FG_COLOR
)
btn_cargar.pack(pady=10)

# Selector de columna
# tk.Label(ventana, text="Seleccionar columna:").pack()
tk.Label(
    ventana,
    text="Seleccionar columna:",
    bg=BG_COLOR,
    fg=FG_COLOR
).pack()

# Combobox para columnas
style = ttk.Style()
style.theme_use("clam")

style.configure(
    "TCombobox",
    fieldbackground=TEXT_BG,
    background=BTN_COLOR,
    foreground=FG_COLOR
)
combo_columnas = ttk.Combobox(ventana, state="readonly")
combo_columnas.pack(pady=5)

# Botón analizar
btn_analizar = tk.Button(ventana, text="Analizar valores", command=analizar)
btn_analizar.pack(pady=10)

# Área de resultados
# resultado_text = tk.Text(ventana, height=20, width=80)
resultado_text = tk.Text(
    ventana,
    height=20,
    width=80,
    bg=TEXT_BG,
    fg=TEXT_FG,
    insertbackground="white"
)
resultado_text.pack(pady=10)

ventana.mainloop()