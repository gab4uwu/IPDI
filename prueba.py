import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk


class EditorImagen:
    def __init__(self, root):
        self.root = root
        self.root.title("Prueba de Interfazz")
        
        self.imagen_original = None
        self.imagen_modificada = None
        
        #Botones
        frame_botones = tk.Frame(root)
        frame_botones.pack(pady=20)

        tk.Button(frame_botones, text="Abrir Imagen", command=self.abrir_imagen).grid(row=0, column=0, padx=5)
        tk.Button(frame_botones, text="Guardar Imagen", command=self.guardar_imagen).grid(row=0, column=1, padx=5)
        tk.Button(frame_botones, text="Restaurar Original", command=self.restaurar_original).grid(row=0, column=3, padx=5)

        frame_rgb = tk.Frame(root)
        frame_rgb.pack(pady=15)

        tk.Button(frame_rgb, text="Canal Rojo", command=self.mostrar_rojo).grid(row=0, column=0, padx=5)
        tk.Button(frame_rgb, text="Canal Verde", command=self.mostrar_verde).grid(row=0, column=1, padx=5)
        tk.Button(frame_rgb, text="Canal Azul", command=self.mostrar_azul).grid(row=0, column=2, padx=5)

        # Contenedor de imágenes
        frame_imagenes = tk.Frame(root)
        frame_imagenes.pack(pady=10)

        self.label_original = tk.Label(frame_imagenes, text="Original")
        self.label_original.grid(row=0, column=0, padx=10)

        self.label_modificada = tk.Label(frame_imagenes, text="Modificada")
        self.label_modificada.grid(row=0, column=1, padx=10)
        
    def restaurar_original(self):
        if self.imagen_original:
            self.imagen_modificada = self.imagen_original.copy()
            self.actualizar_vista()
        else:
            messagebox.showwarning("No hay imagen cargada")
    

    def abrir_imagen(self):
        ruta = filedialog.askopenfilename(filetypes=[("Imágenes", "*.jpg *.png *.jpeg *.bmp")])
        if ruta:
            self.imagen_original = Image.open(ruta)
            self.imagen_modificada = self.imagen_original.copy()
            self.actualizar_vista()

    def guardar_imagen(self):
        if self.imagen_modificada:
            ruta = filedialog.asksaveasfilename(defaultextension=".png",
                                                filetypes=[("PNG", "*.png"), ("JPEG", "*.jpg"), ("BMP", "*.bmp")])
            if ruta:
                self.imagen_modificada.save(ruta)
                messagebox.showinfo("Guardar", "Imagen guardada con exito")
        else:
            messagebox.showwarning("No hay imagen para guardarxd")

    def mostrar_rojo(self):
        if self.imagen_original:
            r, g, b = self.imagen_original.split()
            self.imagen_modificada = r
            self.actualizar_vista()
        else:
            messagebox.showwarning("abre una imagen")

    def mostrar_verde(self):
        if self.imagen_original:
            r, g, b = self.imagen_original.split()
            self.imagen_modificada = g
            self.actualizar_vista()
        else:
            messagebox.showwarning("abre una imagen")

    def mostrar_azul(self):
        if self.imagen_original:
            r, g, b = self.imagen_original.split()
            self.imagen_modificada = b
            self.actualizar_vista()
        else:
            messagebox.showwarning("abre una imagen")


    def actualizar_vista(self):
        if self.imagen_original:
            original = self.imagen_original
            modificada = self.imagen_modificada

            img_orig_tk = ImageTk.PhotoImage(original)
            img_mod_tk = ImageTk.PhotoImage(modificada)

            self.label_original.config(image=img_orig_tk)
            self.label_original.image = img_orig_tk

            self.label_modificada.config(image=img_mod_tk)
            self.label_modificada.image = img_mod_tk



if __name__ == "__main__":
    root = tk.Tk()
    app = EditorImagen(root)
    root.mainloop()
