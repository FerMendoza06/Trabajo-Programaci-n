import requests
from bs4 import BeautifulSoup
import tkinter as tk
from tkinter import ttk
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

# ------------------------------------------------------------
# FUNCIÓN PARA LEER AMAZON + PRODUCTOS MANUALES
# ------------------------------------------------------------
def leer_amazon(url):
    headers = {
        "User-Agent": "Mozilla/5.0",
        "Accept-Language": "es-MX,es;q=0.9"
    }

    try:
        r = requests.get(url, headers=headers)
        soup = BeautifulSoup(r.text, "html.parser")
    except:
        soup = None

    productos = []
    ofertas = []

    # -------------------- PRODUCTOS MANUALES --------------------
    manuales = [
        ("Audífonos inalámbricos AirPods 4 de Apple", 2247.00),
        ("Samsung Galaxy Fold7 JetBlack 512GB", 27999.00),
        ("HONEYWHALE M2 Pro Scooter Eléctrico", 4899.00),
        ("AOC 16T20 Monitor Portátil 15.6\"", 891.18),
        ("Xiaomi Smartphone M5s 256GB/8GB", 2039.00),
        ("OPPO Find X9 Pro 5G 16GB/512GB", 24999.00),
        ("Bose S1 Pro+ Altavoz Bluetooth", 13598.00),
        ("DREAME L10s Pro Ultra Heat Robot Aspirador", 10999.00),
        ("Amazon Fire TV Stick 4K Plus", 799.00),
        ("Televisión Amazon Fire TV Serie 2 32\"", 2799.00),
    ]

    for titulo, precio in manuales:
        productos.append((titulo, precio))
        if precio < 1000:
            ofertas.append((titulo, precio))

    # -------------------- SCRAPING AMAZON (OPCIONAL) --------------------
    if soup:
        items = soup.find_all("div", {"data-component-type": "s-search-result"})

        for item in items:
            titulo = item.h2.text.strip() if item.h2 else "Sin título"

            precio_entero = item.find("span", class_="a-price-whole")
            precio_decimal = item.find("span", class_="a-price-fraction")

            if precio_entero:
                precio = float(precio_entero.text.replace(",", "")) + float(precio_decimal.text)/100
            else:
                continue

            oferta = item.find("span", class_="a-text-price")
            if oferta:
                ofertas.append((titulo, precio))

            productos.append((titulo, precio))

    return productos, ofertas


# ------------------------------------------------------------
# FUNCIÓN PARA GRAFICAR EN TKINTER
# ------------------------------------------------------------
def crear_grafica(productos):
    fig, ax = plt.subplots(figsize=(14, 7))

    precios = [p[1] for p in productos]
    nombres = [p[0] for p in productos]
    indices = list(range(1, len(productos) + 1))

    ax.scatter(indices, precios)
    ax.set_xlabel("Producto")
    ax.set_ylabel("Precio (MXN)")
    ax.set_title("Productos vs Precio")

    # Mostrar nombres completos inclinados
    ax.set_xticks(indices)
    ax.set_xticklabels(nombres, rotation=45, ha='right', fontsize=10)

    # Etiquetas de precio encima de cada punto
    for i, (nombre, precio) in enumerate(productos):
        ax.text(i+1, precio, f"${precio:.2f}", fontsize=8, ha="center", va="bottom")

    return fig


# ------------------------------------------------------------
# INTERFAZ PRINCIPAL + TABLAS SEPARADAS
# ------------------------------------------------------------
def interfaz(url):
    productos, ofertas = leer_amazon(url)

    # Ventana principal (solo gráfica)
    ventana = tk.Tk()
    ventana.title("Gráfica de Productos - Amazon México")

    fig = crear_grafica(productos)
    canvas = FigureCanvasTkAgg(fig, master=ventana)
    canvas.draw()
    canvas.get_tk_widget().pack(pady=10)

    # ----------- TABLA SOLO OFERTAS (<$1000) -----------
    def abrir_tabla_ofertas():
        tabla_win = tk.Toplevel()
        tabla_win.title("Productos en Oferta (< $1000)")

        ttk.Label(tabla_win, text="Productos en Oferta (< $1000):", font=("Arial", 14)).pack(pady=5)

        lista = tk.Listbox(tabla_win, width=90, height=15)
        lista.pack(pady=5)

        for titulo, precio in ofertas:
            lista.insert(tk.END, f"{titulo} - ${precio:.2f}")

    btn_tabla = tk.Button(ventana, text="Ver Tabla de Ofertas", font=("Arial", 12), command=abrir_tabla_ofertas)
    btn_tabla.pack(pady=5)

    # ----------- TABLA CON TODOS LOS PRODUCTOS -----------
    def abrir_tabla_todos():
        tabla_all = tk.Toplevel()
        tabla_all.title("Todos los Productos")

        ttk.Label(tabla_all, text="Lista Completa de Productos:", font=("Arial", 14)).pack(pady=5)

        lista_all = tk.Listbox(tabla_all, width=90, height=20)
        lista_all.pack(pady=5)

        for titulo, precio in productos:
            lista_all.insert(tk.END, f"{titulo} - ${precio:.2f}")

    btn_tabla_todos = tk.Button(ventana, text="Ver Todos los Productos", font=("Arial", 12), command=abrir_tabla_todos)
    btn_tabla_todos.pack(pady=5)

    ventana.mainloop()


# ------------------------------------------------------------
# LLAMADA PRINCIPAL
# ------------------------------------------------------------
url = "https://www.amazon.com.mx/s?k=laptops"
interfaz(url)
