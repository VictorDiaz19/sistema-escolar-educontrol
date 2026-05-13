# database.py
# --- ARCHIVO PARA EL BACKEND (MYSQL) ---
# Aquí se manejará toda la lógica de conexión a la base de datos.

import mysql.connector
from mysql.connector import Error

class ConexionDB:
    def __init__(self):
        """ Configura las credenciales de tu base de datos aquí """
        self.host = 'localhost'
        self.user = 'root'
        self.password = 'tu_contraseña' # Cambiar por la real
        self.database = 'educontrol_db' # Cambiar por el nombre real de la BD
        self.conexion = None

    def conectar(self):
        """ Intenta establecer la conexión con MySQL """
        try:
            self.conexion = mysql.connector.connect(
                host=self.host,
                user=self.user,
                password=self.password,
                database=self.database
            )
            if self.conexion.is_connected():
                print("✅ Conexión exitosa a la base de datos")
                return True
        except Error as e:
            print(f"❌ Error al conectar a MySQL: {e}")
            return False

    def desconectar(self):
        """ Cierra la conexión de forma segura """
        if self.conexion and self.conexion.is_connected():
            self.conexion.close()
            print("🔒 Conexión cerrada")

    # ==========================================
    # MÉTODOS PARA ALUMNOS
    # ==========================================
    def registrar_alumno(self, nombres, apellido_paterno, apellido_materno, carrera, ruta_foto):
        """
        Guarda un nuevo alumno en la base de datos.
        El número de control se genera automáticamente en MySQL.
        Devuelve True si tuvo éxito, False si falló.
        """
        if not self.conectar():
            return False

        try:
            cursor = self.conexion.cursor()
            # Consulta SQL actualizada: sin num_control y con apellidos separados
            sql = """INSERT INTO alumnos (nombres, apellido_paterno, apellido_materno, carrera, foto) 
                     VALUES (%s, %s, %s, %s, %s)"""
            valores = (nombres, apellido_paterno, apellido_materno, carrera, ruta_foto)
            
            cursor.execute(sql, valores)
            self.conexion.commit() # Confirma el guardado
            print("💾 Alumno guardado en MySQL correctamente.")
            return True
        
        except Error as e:
            print(f"❌ Error al guardar alumno: {e}")
            return False
            
        finally:
            self.desconectar()

    def obtener_alumnos(self):
        """
        Obtiene todos los alumnos para mostrarlos en la tabla de PyQt6.
        Devuelve una lista de tuplas con los datos.
        """
        if not self.conectar():
            return []
            
        try:
            cursor = self.conexion.cursor()
            cursor.execute("SELECT * FROM alumnos")
            resultados = cursor.fetchall()
            return resultados
            
        except Error as e:
            print(f"❌ Error al obtener alumnos: {e}")
            return []
            
        finally:
            self.desconectar()
            
    # Aquí tu compañero agregará los métodos para:
    # - registrar_materia()
    # - obtener_avance_alumno()
    # - generar_kardex()
    # etc...