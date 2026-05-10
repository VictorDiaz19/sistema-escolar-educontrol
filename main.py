# C:\Users\dvict\AppData\Local\Packages\PythonSoftwareFoundation.Python.3.11_qbz5n2kfra8p0\LocalCache\local-packages\Python311\Scripts\pyqt6-tools.exe designer
import sys
from PyQt6.QtWidgets import QApplication, QMainWindow
from PyQt6.QtCore import QPropertyAnimation, QEasingCurve
from PyQt6 import uic

class VentanaPrincipal(QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi("interfaz.ui", self)
        
        # 1. Configuración Inicial (Ocultar paneles al arrancar)
        self.stackedWidget.setCurrentWidget(self.pagina_alumnos)
        self.panel_registro.setMaximumWidth(0) # Panel de Alumnos
        self.panel_materia.setMaximumWidth(0)  # Panel de Materias (¡NUEVO!)
        
        # 2. Conectar menú lateral
        self.btn_alumnos.clicked.connect(self.mostrar_alumnos)
        self.btn_avance.clicked.connect(self.mostrar_avance)
        self.btn_kardex.clicked.connect(self.mostrar_kardex)
        
        # 3. Conectar botones de acción (Alumnos)
        self.btn_guardar_alumno.clicked.connect(self.guardar_alumno)
        self.btn_nuevo_alumno.clicked.connect(self.animar_panel_registro)

        # 4. Conectar botones de acción (Materias) (¡NUEVO!)
        self.btn_guardar_materia.clicked.connect(self.guardar_materia)
        self.btn_agregar_materia.clicked.connect(self.animar_panel_materia)
    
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
        """ Animación idéntica, pero apuntando al panel_materia """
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
        
        print("\n--- NUEVO ALUMNO REGISTRADO ---")
        print(f"No. de Control: {num_control}")
        print(f"Nombre: {nombres} {apellidos}")
        
        self.txt_num_control.clear()
        self.txt_nombres.clear()
        self.txt_apellidos.clear()
        
        # Cerramos el panel al terminar de guardar
        self.animar_panel_registro()

    def guardar_materia(self):
        """ Extrae datos de la materia, imprime y cierra el panel """
        nombre = self.txt_nombre_materia.text()
        semestre = self.txt_semestre_materia.text()
        creditos = self.txt_creditos_materia.text()
        calificacion = self.txt_calificacion_materia.text()
        
        print("\n--- NUEVA MATERIA REGISTRADA ---")
        print(f"Materia: {nombre}")
        print(f"Semestre: {semestre} | Créditos: {creditos}")
        print(f"Calificación: {calificacion}")
        print("--------------------------------")
        
        # Limpiamos las cajas
        self.txt_nombre_materia.clear()
        self.txt_semestre_materia.clear()
        self.txt_creditos_materia.clear()
        self.txt_calificacion_materia.clear()
        
        # Cerramos el panel al terminar de guardar
        self.animar_panel_materia()

if __name__ == '__main__':
    app = QApplication(sys.argv)
    mi_ventana = VentanaPrincipal()
    mi_ventana.show()
    sys.exit(app.exec())