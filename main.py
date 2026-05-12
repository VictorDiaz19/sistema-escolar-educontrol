# C:\Users\dvict\AppData\Local\Packages\PythonSoftwareFoundation.Python.3.11_qbz5n2kfra8p0\LocalCache\local-packages\Python311\Scripts\pyqt6-tools.exe designer
import sys
from PyQt6.QtWidgets import QApplication, QMainWindow, QFileDialog, QHeaderView # <-- Agregamos QHeaderView
from PyQt6.QtWidgets import QApplication, QMainWindow, QFileDialog
from PyQt6.QtCore import QPropertyAnimation, QEasingCurve
from PyQt6.QtGui import QPixmap
from PyQt6 import uic

# =========================================================================
# --- DESCOMENTA LA SIGUIENTE LÍNEA PARA CONECTAR A LA BASE DE DATOS ---
# from backend.database import ConexionDB
# =========================================================================

class VentanaPrincipal(QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi("interfaz.ui", self)
        
        # Variable para guardar la ruta de la foto en la computadora
        self.ruta_foto_actual = "" 
        
        # 1. Configuración Inicial
        self.stackedWidget.setCurrentWidget(self.pagina_alumnos)
        self.panel_registro.setMaximumWidth(0)
        self.panel_materia.setMaximumWidth(0)
        
        # --- ESTIRAR COLUMNAS DE LA TABLA KÁRDEX ---
        self.tabla_kardex.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        
        # 2. Conectar menú lateral
        self.btn_alumnos.clicked.connect(self.mostrar_alumnos)
        self.btn_avance.clicked.connect(self.mostrar_avance)
        self.btn_kardex.clicked.connect(self.mostrar_kardex)
        
        # 3. Conectar botones de acción (Alumnos)
        self.btn_guardar_alumno.clicked.connect(self.guardar_alumno)
        self.btn_nuevo_alumno.clicked.connect(self.animar_panel_registro)
        self.btn_seleccionar_foto.clicked.connect(self.seleccionar_foto)

        # 4. Conectar botones de acción (Materias)
        self.btn_guardar_materia.clicked.connect(self.guardar_materia)
        self.btn_agregar_materia.clicked.connect(self.animar_panel_materia)
    
    # =========================================================
    # MÉTODOS DE IMÁGENES
    # =========================================================
    def seleccionar_foto(self):
        archivo, _ = QFileDialog.getOpenFileName(
            self, 
            "Seleccionar Foto del Alumno", 
            "", 
            "Imágenes (*.png *.jpg *.jpeg)"
        )
        
        if archivo:
            self.ruta_foto_actual = archivo 
            pixmap = QPixmap(archivo) 
            self.lbl_foto_alumno.setPixmap(pixmap) 

    # =========================================================
    # MÉTODOS DE ANIMACIÓN
    # =========================================================
    def animar_panel_registro(self):
        ancho_actual = self.panel_registro.width()
        ancho_final = 350 if ancho_actual == 0 else 0
            
        self.animacion_alumnos = QPropertyAnimation(self.panel_registro, b"maximumWidth")
        self.animacion_alumnos.setDuration(350)
        self.animacion_alumnos.setStartValue(ancho_actual)
        self.animacion_alumnos.setEndValue(ancho_final)
        self.animacion_alumnos.setEasingCurve(QEasingCurve.Type.InOutQuart)
        self.animacion_alumnos.start()

    def animar_panel_materia(self):
        ancho_actual = self.panel_materia.width()
        ancho_final = 350 if ancho_actual == 0 else 0
            
        self.animacion_materias = QPropertyAnimation(self.panel_materia, b"maximumWidth")
        self.animacion_materias.setDuration(350)
        self.animacion_materias.setStartValue(ancho_actual)
        self.animacion_materias.setEndValue(ancho_final)
        self.animacion_materias.setEasingCurve(QEasingCurve.Type.InOutQuart)
        self.animacion_materias.start()

    # ---------------------------------------------------------
    # MÉTODOS DE NAVEGACIÓN
    # ---------------------------------------------------------
    def mostrar_alumnos(self):
        self.stackedWidget.setCurrentWidget(self.pagina_alumnos)
    
    def mostrar_avance(self):
        self.stackedWidget.setCurrentWidget(self.pagina_avance)
    
    def mostrar_kardex(self):
        self.stackedWidget.setCurrentWidget(self.pagina_kardex)

    # ---------------------------------------------------------
    # MÉTODOS DE LÓGICA (GUARDAR DATOS)
    # ---------------------------------------------------------
    def guardar_alumno(self):
        num_control = self.txt_num_control.text()
        nombres = self.txt_nombres.text()
        apellidos = self.txt_apellidos.text()
        carrera = self.txt_carrera.text() # Agregamos la carrera que faltaba extraer
        
        print("\n--- NUEVO ALUMNO REGISTRADO (FRONTEND) ---")
        print(f"No. de Control: {num_control}")
        print(f"Nombre: {nombres} {apellidos}")
        print(f"Carrera: {carrera}")
        print(f"Ruta de la foto: {self.ruta_foto_actual}") 
        
        # =========================================================================
        # --- DESCOMENTA ESTE BLOQUE PARA GUARDAR EN MYSQL ---
        # db = ConexionDB()
        # exito = db.registrar_alumno(num_control, nombres, apellidos, carrera, self.ruta_foto_actual)
        # if exito:
        #     print("✅ Alumno enviado a MySQL exitosamente.")
        # else:
        #     print("❌ Fallo al intentar guardar en MySQL.")
        # =========================================================================

        # Limpiamos todo para el siguiente alumno
        self.txt_num_control.clear()
        self.txt_nombres.clear()
        self.txt_apellidos.clear()
        self.txt_carrera.clear()
        self.lbl_foto_alumno.clear() 
        self.ruta_foto_actual = ""   
        
        self.animar_panel_registro()

    def guardar_materia(self):
        nombre = self.txt_nombre_materia.text()
        semestre = self.txt_semestre_materia.text()
        creditos = self.txt_creditos_materia.text()
        calificacion = self.txt_calificacion_materia.text()
        
        print("\n--- NUEVA MATERIA REGISTRADA (FRONTEND) ---")
        print(f"Materia: {nombre}")
        print(f"Semestre: {semestre} | Créditos: {creditos}")
        print(f"Calificación: {calificacion}")
        print("--------------------------------")
        
        # =========================================================================
        # --- DESCOMENTA ESTE BLOQUE PARA GUARDAR EN MYSQL ---
        # db = ConexionDB()
        # # Asumiendo que tu compañero crea la función registrar_materia en database.py:
        # exito = db.registrar_materia(nombre, semestre, creditos, calificacion)
        # if exito:
        #     print("✅ Materia enviada a MySQL exitosamente.")
        # =========================================================================
        
        self.txt_nombre_materia.clear()
        self.txt_semestre_materia.clear()
        self.txt_creditos_materia.clear()
        self.txt_calificacion_materia.clear()
        
        self.animar_panel_materia()

if __name__ == '__main__':
    app = QApplication(sys.argv)
    mi_ventana = VentanaPrincipal()
    mi_ventana.show()
    sys.exit(app.exec())