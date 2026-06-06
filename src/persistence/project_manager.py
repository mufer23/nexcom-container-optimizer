"""
Gestor de persistencia: Guardar y cargar proyectos
"""

import json
import os
from datetime import datetime
from src.core.container_data import ProyectoContenedor
from pathlib import Path


class ProjectManager:
    """
    Gestiona la persistencia de proyectos en disco
    """
    
    def __init__(self, carpeta_proyectos: str = "proyectos"):
        self.carpeta_proyectos = carpeta_proyectos
        self._crear_carpeta_si_no_existe()
    
    def _crear_carpeta_si_no_existe(self) -> None:
        """Crea la carpeta de proyectos si no existe"""
        Path(self.carpeta_proyectos).mkdir(parents=True, exist_ok=True)
    
    def guardar_proyecto(self, proyecto: ProyectoContenedor, nombre: str = None) -> str:
        """
        Guarda un proyecto en archivo JSON
        
        Args:
            proyecto: ProyectoContenedor a guardar
            nombre: Nombre del archivo (sin extensión)
        
        Returns:
            Ruta completa del archivo guardado
        """
        if not nombre:
            nombre = proyecto.nombre_proyecto
        
        # Asegurar que el nombre sea válido
        nombre = nombre.replace(' ', '_').replace('/', '_')
        
        ruta_archivo = os.path.join(self.carpeta_proyectos, f"{nombre}.json")
        
        # Evitar sobrescribir
        contador = 1
        base_nombre = nombre
        while os.path.exists(ruta_archivo):
            nombre = f"{base_nombre}_{contador}"
            ruta_archivo = os.path.join(self.carpeta_proyectos, f"{nombre}.json")
            contador += 1
        
        # Guardar JSON
        with open(ruta_archivo, 'w', encoding='utf-8') as f:
            f.write(proyecto.to_json())
        
        print(f"\u2705 Proyecto guardado: {ruta_archivo}")
        return ruta_archivo
    
    def cargar_proyecto(self, ruta_archivo: str) -> ProyectoContenedor:
        """
        Carga un proyecto desde archivo JSON
        
        Args:
            ruta_archivo: Ruta del archivo JSON
        
        Returns:
            ProyectoContenedor cargado
        """
        if not os.path.exists(ruta_archivo):
            raise FileNotFoundError(f"Archivo no encontrado: {ruta_archivo}")
        
        with open(ruta_archivo, 'r', encoding='utf-8') as f:
            json_str = f.read()
        
        proyecto = ProyectoContenedor.from_json(json_str)
        print(f"\u2705 Proyecto cargado: {ruta_archivo}")
        return proyecto
    
    def listar_proyectos(self) -> list:
        """
        Lista todos los proyectos guardados
        
        Returns:
            Lista de tuplas (nombre, ruta)
        """
        proyectos = []
        
        if not os.path.exists(self.carpeta_proyectos):
            return proyectos
        
        for archivo in os.listdir(self.carpeta_proyectos):
            if archivo.endswith('.json'):
                ruta = os.path.join(self.carpeta_proyectos, archivo)
                proyectos.append((archivo[:-5], ruta))  # Sin extensión
        
        return sorted(proyectos, key=lambda x: os.path.getmtime(x[1]), reverse=True)
    
    def eliminar_proyecto(self, ruta_archivo: str) -> bool:
        """
        Elimina un proyecto guardado
        
        Args:
            ruta_archivo: Ruta del archivo a eliminar
        
        Returns:
            True si se eliminó exitosamente
        """
        try:
            if os.path.exists(ruta_archivo):
                os.remove(ruta_archivo)
                print(f"\u2705 Proyecto eliminado: {ruta_archivo}")
                return True
            return False
        except Exception as e:
            print(f"\u274c Error al eliminar proyecto: {e}")
            return False
