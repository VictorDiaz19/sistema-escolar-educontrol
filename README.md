# 🎓 EduControl - Sistema de Gestión Escolar

Aplicación de escritorio moderna y fluida desarrollada en Python para la administración de alumnos, seguimiento de avance reticular y generación de Kárdex. 

Este proyecto destaca por alejarse del diseño tradicional de las aplicaciones de escritorio, implementando una interfaz de usuario (UI) moderna, modo oscuro nativo y animaciones fluidas.

## ✨ Características Principales de la Interfaz
- **Diseño Moderno (QSS):** Implementación de Hojas de Estilo (Qt Style Sheets) para un look & feel profesional, con modo oscuro en la navegación y paleta de colores limpia.
- **Paneles Animados:** Formularios de registro ocultos que se deslizan suavemente mediante `QPropertyAnimation`, optimizando el espacio en pantalla para las tablas de datos.
- **Navegación Fluida:** Uso de `QStackedWidget` para transiciones instantáneas entre los módulos de Alumnos, Avance Reticular y Kárdex.
- **Totalmente Responsivo:** Diseñado con Layouts avanzados para que la aplicación se adapte perfectamente a cualquier tamaño de monitor sin romperse.

## 🛠️ Tecnologías Utilizadas
- **Lenguaje:** Python 3
- **Interfaz Gráfica:** PyQt6 / Qt Designer
- **Base de Datos:** MySQL (En fase de integración)

## 🚀 Próximos Pasos (En desarrollo)
- [ ] Conexión del backend con la base de datos MySQL.
- [ ] Inyección de datos dinámicos en las tablas (`QTableWidget`).
- [ ] Empaquetado final de la aplicación en un archivo `.exe` para su distribución.

---
*Desarrollado con UI/UX en mente para facilitar la gestión administrativa escolar.*