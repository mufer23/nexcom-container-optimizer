"""
Constantes globales de la aplicación
"""

# Contenedores estándar ISO (medidas internas en cm)
CONTENEDORES = {
    "20' Standard": {
        "long": 589.8,
        "ancho": 235.2,
        "alto": 239.3,
        "cbm": 33.20,
        "tara": 2200,  # kg
        "max_carga": 28800  # kg
    },
    "40' Standard": {
        "long": 1203.2,
        "ancho": 235.2,
        "alto": 239.3,
        "cbm": 67.70,
        "tara": 3850,
        "max_carga": 28650
    },
    "40' High Cube": {
        "long": 1203.2,
        "ancho": 235.2,
        "alto": 269.8,
        "cbm": 76.30,
        "tara": 3970,
        "max_carga": 28530
    }
}

# Configuración de renderizado
RENDER_CONFIG = {
    "scale_factor": 0.008,  # Factor para convertir cm a unidades OpenGL
    "corrugation_step": 0.12,  # Paso del acanalado
    "alpha_box": 0.85,  # Transparencia de cajas
    "alpha_container": 0.05,  # Transparencia del contenedor
    "line_width": 1.5,  # Grosor de líneas
}

# Colores predefinidos (RGB normalizado 0-1)
COLORES_PREDEFINIDOS = {
    "azul": (0.2, 0.5, 1.0),
    "rojo": (1.0, 0.3, 0.3),
    "verde": (0.3, 0.8, 0.3),
    "amarillo": (1.0, 1.0, 0.2),
    "naranja": (1.0, 0.6, 0.2),
    "purpura": (0.8, 0.3, 1.0),
    "cian": (0.2, 0.9, 1.0),
    "gris": (0.6, 0.6, 0.6),
}

# Configuración de física de empaquetado
PACKING_CONFIG = {
    "tolerance": 0.001,  # Tolerancia para detección de colisiones (cm)
    "allow_rotation": True,  # Permitir rotación de cajas
    "gravity_simulation": False,  # Simulación de gravedad
}

# Configuración de interfaz
UI_CONFIG = {
    "sidebar_width": 380,
    "window_min_width": 1400,
    "window_min_height": 900,
    "theme_color": "#1a4d8c",
    "accent_color": "#27ae60",
}
