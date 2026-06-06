# NEXCOM Container Optimizer v2.0

## 📦 Sistema de Optimización Logística de Contenedores 3D

**NEXCOM Container Optimizer** es una aplicación de visualización y optimización de carga de contenedores con enfoque en **maximizar el aprovechamiento del espacio** mediante algoritmos avanzados de empaquetado 3D.

### ✨ Características Principales

- 🎯 **Algoritmo 3D Bin Packing mejorado** con rotación de cajas (6 orientaciones)
- 🎨 **Renderizado realista** de contenedores con estructura acanalada interna y externa
- 💾 **Persistencia de datos** - Guardar y cargar proyectos en JSON
- 📊 **Reportes en tiempo real** con estadísticas de CBM, peso y utilización
- 🔍 **Visualización tipo radiografía** con cajas semi-transparentes por proveedor
- ⚡ **Optimizado para 1000+ cajas** usando estructuras de datos espaciales

### 📋 Requisitos

```bash
Python 3.8+
PyQt6
PyOpenGL
NumPy
```

### 🚀 Instalación Rápida

```bash
git clone https://github.com/mufer23/nexcom-container-optimizer.git
cd nexcom-container-optimizer
pip install -r requirements.txt
python src/main.py
```

### 📁 Estructura del Proyecto

```
nexcom-container-optimizer/
├── src/
│   ├── main.py                 # Punto de entrada principal
│   ├── ui/
│   │   ├── main_window.py      # Ventana principal y layout
│   │   ├── sidebar.py          # Panel de controles
│   │   └── styles.py           # Estilos CSS/QSS
│   ├── graphics/
│   │   ├── renderer.py         # Renderizador OpenGL
│   │   ├── container_3d.py     # Geometría del contenedor
│   │   └── box_renderer.py     # Renderizado de cajas
│   ├── core/
│   │   ├── bin_packing.py      # Algoritmo de empaquetado 3D
│   │   ├── collision.py        # Detección de colisiones (spatial hash)
│   │   └── container_data.py   # Datos de contenedores estándar
│   ├── persistence/
│   │   ├── project_manager.py  # Guardar/cargar proyectos
│   │   └── report_generator.py # Generación de reportes PDF
│   └── utils/
│       └── constants.py        # Constantes globales
├── tests/
│   ├── test_bin_packing.py
│   └── test_collision.py
├── requirements.txt
├── .gitignore
└── README.md
```

### 🎮 Uso Básico

1. **Seleccionar tipo de contenedor** (20', 40', 40' HC)
2. **Ingresar dimensiones de cajas** (largo, ancho, alto en cm)
3. **Asignar cantidad y proveedor** (código de color)
4. **Ejecutar simulación** (se calcula automáticamente mejor posicionamiento)
5. **Visualizar en 3D** (rotar, hacer zoom, inspeccionar carga)
6. **Guardar proyecto** (JSON con metadata completa)

### 📊 Estadísticas en Tiempo Real

- **CBM Total:** Capacidad del contenedor
- **CBM Ocupado:** Volumen utilizado por cajas
- **CBM Disponible:** Espacio libre
- **Utilización %:** Porcentaje de aprovechamiento
- **Peso Total:** Suma de todas las cajas
- **Detalles por proveedor:** Cantidad, volumen, peso

### 🔧 Versiones

| Versión | Estado | Cambios |
|---------|--------|---------|
| 2.0 | 🟢 Desarrollo | Algoritmo mejorado, renderizado realista, persistencia |
| 1.0 | 🔵 Estable | Versión inicial básica |

### 📚 Documentación Técnica

Ver `/docs` para:
- Algoritmo de empaquetado 3D (explicación detallada)
- Guía de desarrollador
- API de extensión

### 🤝 Contribuciones

Este proyecto fue inicialmente desarrollado por **Fernando Mufer** (especialista en costos logísticos).

Para reportar bugs o sugerir mejoras: [Issues](https://github.com/mufer23/nexcom-container-optimizer/issues)

### 📄 Licencia

MIT License - Ver LICENSE.md

---

**Desarrollado con ❤️ para optimizar la logística mundial**
