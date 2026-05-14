# C:\Users\dvict\AppData\Local\Packages\PythonSoftwareFoundation.Python.3.11_qbz5n2kfra8p0\LocalCache\local-packages\Python311\Scripts\pyqt6-tools.exe designer
import sys
from PyQt6.QtWidgets import QApplication, QMainWindow, QFileDialog, QHeaderView, QTableWidgetItem, QMessageBox
from PyQt6.QtCore import QPropertyAnimation, QEasingCurve
from PyQt6.QtGui import QPixmap
from PyQt6 import uic
from fpdf import FPDF # <-- ¡NUEVO! Importamos la librería de PDFs

# =========================================================================
# --- DESCOMENTA LA SIGUIENTE LÍNEA PARA CONECTAR A LA BASE DE DATOS ---
# from backend.database import ConexionDB
# =========================================================================

class VentanaPrincipal(QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi("interfaz.ui", self)
        
        self.ruta_foto_actual = "" 
        
        # 1. Configuración Inicial
        self.stackedWidget.setCurrentWidget(self.pagina_alumnos)
        self.panel_registro.setMaximumWidth(0)
        self.panel_materia.setMaximumWidth(0)
        
        # --- ESTIRAR COLUMNAS DE LAS TABLAS ---
        self.tabla_kardex.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        # ¡NUEVO! Estiramos también la nueva tabla de selección
        self.tabla_seleccion_kardex.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        
        # =========================================================
        # --- CARGAR DATOS FALSOS DE PRUEBA ---
        self.cargar_datos_prueba()
        # =========================================================
        
        # 2. Conectar menú lateral
        self.btn_alumnos.clicked.connect(self.mostrar_alumnos)
        self.btn_avance.clicked.connect(self.mostrar_avance)
        # ¡ACTUALIZADO! Ahora el menú lleva a la pantalla de selección
        self.btn_kardex.clicked.connect(self.mostrar_seleccion_kardex) 
        
        # 3. Conectar botones de acción (Alumnos)
        self.btn_guardar_alumno.clicked.connect(self.guardar_alumno)
        self.btn_nuevo_alumno.clicked.connect(self.animar_panel_registro)
        self.btn_seleccionar_foto.clicked.connect(self.seleccionar_foto)

        # 4. Conectar botones de acción (Materias)
        self.btn_guardar_materia.clicked.connect(self.guardar_materia)
        self.btn_agregar_materia.clicked.connect(self.animar_panel_materia)

        # 5. Conectar botones de acción (Kárdex)
        self.btn_pdf.clicked.connect(self.generar_pdf_kardex)
        self.btn_regresar.clicked.connect(self.mostrar_seleccion_kardex)
        
        # ¡NUEVO! Conectar el buscador para que filtre mientras escribes
        self.txt_buscar_seleccion_kardex.textChanged.connect(self.filtrar_alumnos)
        
        # ¡ACTUALIZADO! Al hacer doble clic, ahora procesamos los datos antes de cambiar de pantalla
        self.tabla_seleccion_kardex.cellDoubleClicked.connect(self.cargar_kardex_alumno)
    
    # =========================================================
    # MÉTODOS DE IMÁGENES
    # =========================================================
    def seleccionar_foto(self):
        archivo, _ = QFileDialog.getOpenFileName(
            self, "Seleccionar Foto del Alumno", "", "Imágenes (*.png *.jpg *.jpeg)"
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
    
    # ¡NUEVO FLUJO DE KÁRDEX!
    def mostrar_seleccion_kardex(self):
        self.stackedWidget.setCurrentWidget(self.pagina_seleccion_kardex)

    def mostrar_detalle_kardex(self):
        self.stackedWidget.setCurrentWidget(self.pagina_kardex_detalle)

    # ---------------------------------------------------------
    # MÉTODOS DE LÓGICA (GUARDAR DATOS)
    # ---------------------------------------------------------
    def guardar_alumno(self):
        nombres = self.txt_nombres.text()
        apellido_paterno = self.txt_apellido_paterno.text()
        apellido_materno = self.txt_apellido_materno.text()
        carrera = self.txt_carrera.text() 
        
        print("\n--- NUEVO ALUMNO REGISTRADO (FRONTEND) ---")
        print(f"Nombre: {nombres} {apellido_paterno} {apellido_materno}")
        
        self.txt_nombres.clear()
        self.txt_apellido_paterno.clear()
        self.txt_apellido_materno.clear()
        self.txt_carrera.clear()
        self.lbl_foto_alumno.clear() 
        self.ruta_foto_actual = ""   
        
        self.animar_panel_registro()

    def guardar_materia(self):
        nombre = self.txt_nombre_materia.text()
        semestre = self.txt_semestre_materia.text()
        creditos = self.txt_creditos_materia.text()
        calificacion = self.txt_calificacion_materia.text()
        
        print("\n--- NUEVA MATERIA REGISTRADA ---")
        print(f"Materia: {nombre}")
        
        self.txt_nombre_materia.clear()
        self.txt_semestre_materia.clear()
        self.txt_creditos_materia.clear()
        self.txt_calificacion_materia.clear()
        
        self.animar_panel_materia()

    # ---------------------------------------------------------
    # MÉTODOS DE KÁRDEX
    # ---------------------------------------------------------
    def filtrar_alumnos(self, texto):
        """ Filtra la tabla ocultando las filas que no coincidan con la búsqueda """
        texto = texto.lower() # Convertimos a minúsculas para ignorar mayúsculas al buscar
        
        for fila in range(self.tabla_seleccion_kardex.rowCount()):
            item_control = self.tabla_seleccion_kardex.item(fila, 0)
            item_nombre = self.tabla_seleccion_kardex.item(fila, 1)
            
            if item_control and item_nombre:
                # Revisa si el texto escrito está en el número de control o en el nombre
                coincide = texto in item_control.text().lower() or texto in item_nombre.text().lower()
                # Oculta la fila si NO coincide
                self.tabla_seleccion_kardex.setRowHidden(fila, not coincide)

    def cargar_kardex_alumno(self, fila, columna):
        """ Toma los datos del alumno seleccionado, calcula estadísticas y muestra el Kárdex """
        
        # 1. Obtener el nombre del alumno al que le dimos doble clic
        item_nombre = self.tabla_seleccion_kardex.item(fila, 1)
        nombre_alumno = item_nombre.text()
        
        # 2. Actualizar el título dinámicamente
        self.lbl_titulo_kardex.setText(f"Kárdex Académico - {nombre_alumno}")
        
        # 3. Lógica para la tabla de materias y cálculos de estadísticas
        # (Ahorita usamos las falsas, después tu compañero las traerá de MySQL)
        materias = [
            ("Fundamentos de Programación", 95, "Aprobada"),
            ("Cálculo Diferencial", 85, "Aprobada"),
            ("Física General", 60, "Reprobada")
        ]
        
        self.tabla_kardex.setRowCount(len(materias))
        
        aprobadas = 0
        reprobadas = 0
        suma_calificaciones = 0
        creditos_totales = 0
        
        # Llenamos la tabla y hacemos cálculos al mismo tiempo
        for f, materia in enumerate(materias):
            self.tabla_kardex.setItem(f, 0, QTableWidgetItem(materia[0]))
            self.tabla_kardex.setItem(f, 1, QTableWidgetItem(str(materia[1])))
            self.tabla_kardex.setItem(f, 2, QTableWidgetItem(materia[2]))
            
            suma_calificaciones += materia[1]
            if materia[2] == "Aprobada":
                aprobadas += 1
                creditos_totales += 5 # Simulamos que cada materia vale 5 créditos
            else:
                reprobadas += 1
                
        # Calculamos el promedio
        promedio = suma_calificaciones / len(materias) if materias else 0
        
        # 4. Actualizamos el texto de CADA etiqueta por separado
        self.lbl_promedio.setText(f"Promedio general: {promedio:.2f}")
        self.lbl_creditos.setText(f"Créditos cursados: {creditos_totales} / 190")
        self.lbl_aprobadas.setText(f"Materias aprobadas: {aprobadas}")
        self.lbl_reprobadas.setText(f"Materias reprobadas: {reprobadas}")
        
        # 5. Finalmente, pasamos a la pantalla de detalle
        self.mostrar_detalle_kardex()
    
    def generar_pdf_kardex(self):
        # 1. Obtener el nombre del alumno limpiando el título
        titulo_completo = self.lbl_titulo_kardex.text()
        nombre_alumno = titulo_completo.replace("Kárdex Académico - ", "")

        # Verificamos que no intenten imprimir el Kárdex fantasma
        if nombre_alumno == "Nombre del alumno" or nombre_alumno == "":
            QMessageBox.warning(self, "Error", "Primero debes buscar y seleccionar a un alumno.")
            return

        print("\n📄 --- GENERANDO ARCHIVO PDF ---")
        
        # 2. Crear el documento PDF
        pdf = FPDF()
        pdf.add_page()

        # 3. Título del documento
        pdf.set_font("Arial", 'B', 16)
        pdf.cell(200, 10, txt="Reporte de Kárdex Académico", ln=True, align='C')
        pdf.set_font("Arial", 'B', 12)
        pdf.cell(200, 10, txt=f"Alumno: {nombre_alumno}", ln=True, align='C')
        pdf.ln(10) # Salto de línea para dar espacio

        # 4. Imprimir las estadísticas
        pdf.set_font("Arial", '', 11)
        pdf.cell(200, 8, txt=self.lbl_promedio.text(), ln=True)
        pdf.cell(200, 8, txt=self.lbl_creditos.text(), ln=True)
        pdf.cell(200, 8, txt=self.lbl_aprobadas.text(), ln=True)
        pdf.cell(200, 8, txt=self.lbl_reprobadas.text(), ln=True)
        pdf.ln(10)

        # 5. Dibujar los encabezados de la tabla
        pdf.set_font("Arial", 'B', 11)
        pdf.cell(100, 10, "Materia", border=1)
        pdf.cell(40, 10, "Calificación", border=1, align='C')
        pdf.cell(45, 10, "Estatus", border=1, align='C')
        pdf.ln(10)

        # 6. Leer la tabla de la pantalla fila por fila y dibujarla en el PDF
        pdf.set_font("Arial", '', 10)
        for fila in range(self.tabla_kardex.rowCount()):
            # Leemos las 3 columnas de la interfaz
            materia = self.tabla_kardex.item(fila, 0).text()
            calif = self.tabla_kardex.item(fila, 1).text()
            estatus = self.tabla_kardex.item(fila, 2).text()

            # Las escribimos en el PDF
            pdf.cell(100, 10, materia, border=1)
            pdf.cell(40, 10, calif, border=1, align='C')
            pdf.cell(45, 10, estatus, border=1, align='C')
            pdf.ln(10)

        # 7. Preguntar al usuario DÓNDE guardar el PDF
        # Sugerimos un nombre por defecto
        nombre_sugerido = f"Kardex_{nombre_alumno.replace(' ', '_')}.pdf"
        
        # Abrimos la ventana de "Guardar como..."
        ruta_guardado, _ = QFileDialog.getSaveFileName(
            self, 
            "Guardar Kárdex como...", 
            nombre_sugerido, 
            "Archivos PDF (*.pdf)"
        )

        # Si el usuario cerró la ventana o le dio a "Cancelar", detenemos todo
        if not ruta_guardado:
            return

        # 8. Guardar el PDF en la ruta elegida
        try:
            # Ahora usamos la ruta completa que el usuario eligió
            pdf.output(ruta_guardado)
            print(f"✅ PDF guardado en: {ruta_guardado}")
            
            # Mostrar un mensaje de éxito
            QMessageBox.information(self, "Éxito", f"El Kárdex se guardó correctamente")
            
        except Exception as e:
            print(f"❌ Error al guardar el PDF: {e}")
            QMessageBox.critical(self, "Error", f"Ocurrió un error al guardar el archivo:\n{e}")
    
    # =========================================================
    # DATOS FALSOS (MOCK DATA PARA PRUEBAS VISUALES)
    # =========================================================
    def cargar_datos_prueba(self):
        # 1. Llenar la tabla de selección de alumnos
        alumnos_falsos = [
            ("24001001", "Ana Martínez López", "Ingeniería en Sistemas"),
            ("24001002", "Carlos Ruiz Gómez", "Ingeniería Electromecánica"),
            ("24001003", "Laura Silva Díaz", "Licenciatura en Administración")
        ]
        
        # Le decimos a la tabla cuántas filas necesitamos
        self.tabla_seleccion_kardex.setRowCount(len(alumnos_falsos))
        
        # Llenamos celda por celda
        for fila, alumno in enumerate(alumnos_falsos):
            self.tabla_seleccion_kardex.setItem(fila, 0, QTableWidgetItem(alumno[0]))
            self.tabla_seleccion_kardex.setItem(fila, 1, QTableWidgetItem(alumno[1]))
            self.tabla_seleccion_kardex.setItem(fila, 2, QTableWidgetItem(alumno[2]))

        # 2. Llenar la tabla del detalle del Kárdex (Simulando las materias de Ana)
        materias_falsas = [
            ("Fundamentos de Programación", "95", "Aprobada"),
            ("Cálculo Diferencial", "85", "Aprobada"),
            ("Física General", "60", "Reprobada")
        ]
        
        self.tabla_kardex.setRowCount(len(materias_falsas))
        
        for fila, materia in enumerate(materias_falsas):
            self.tabla_kardex.setItem(fila, 0, QTableWidgetItem(materia[0]))
            self.tabla_kardex.setItem(fila, 1, QTableWidgetItem(materia[1]))
            self.tabla_kardex.setItem(fila, 2, QTableWidgetItem(materia[2]))
    # =========================================================
    # =========================================================

if __name__ == '__main__':
    app = QApplication(sys.argv)
    mi_ventana = VentanaPrincipal()
    mi_ventana.showMaximized()
    sys.exit(app.exec())