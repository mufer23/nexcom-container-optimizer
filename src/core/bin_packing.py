"""
Algoritmo de empaquetado 3D mejorado con rotación de cajas
Implementa técnicas de bin packing para maximizar utilización del espacio
"""

from typing import List, Tuple, Optional
from src.core.container_data import Caja, CajaUbicada, ProyectoContenedor
from src.core.collision import DetectorColisiones
import itertools


class Orientacion:
    """
    Define las 6 orientaciones posibles de una caja (L x W x H)
    Cada orientación es una permutación de dimensiones
    """
    
    # Todas las 6 rotaciones posibles de una caja rectangular
    ROTACIONES = [
        (0, 1, 2),  # Original: L, W, H
        (0, 2, 1),  # Rotación 90° en Z: L, H, W
        (1, 0, 2),  # Rotación 90° en X: W, L, H
        (1, 2, 0),  # Rotación: W, H, L
        (2, 0, 1),  # Rotación: H, L, W
        (2, 1, 0),  # Rotación: H, W, L
    ]
    
    @staticmethod
    def aplicar_rotacion(dims: Tuple[float, float, float], rotacion_idx: int) -> Tuple[float, float, float]:
        """Aplica rotación a las dimensiones"""
        if rotacion_idx < 0 or rotacion_idx >= len(Orientacion.ROTACIONES):
            rotacion_idx = 0
        
        indices = Orientacion.ROTACIONES[rotacion_idx]
        return (dims[indices[0]], dims[indices[1]], dims[indices[2]])


class BinPacking3D:
    """
    Algoritmo de empaquetado 3D optimizado:
    - Llena por capas (X, Z, Y)
    - Permite rotaciones de cajas
    - Escanea espacios residuales
    - Usa spatial hashing para evitar colisiones
    """
    
    def __init__(self, proyecto: ProyectoContenedor, tolerance: float = 0.1):
        self.proyecto = proyecto
        self.tolerance = tolerance
        self.detector_colisiones = DetectorColisiones(tolerance=tolerance)
        
        # Dimensiones del contenedor en unidades OpenGL
        self.scale = 0.008
        self.cont_dims = (
            proyecto.datos_contenedor['long'] * self.scale,
            proyecto.datos_contenedor['alto'] * self.scale,
            proyecto.datos_contenedor['ancho'] * self.scale
        )
        
        # Puntos de inicio
        self.start_pos = (
            -self.cont_dims[0] / 2,
            -self.cont_dims[1] / 2,
            -self.cont_dims[2] / 2
        )
    
    def empacar_lotes(self) -> None:
        """
        Empacar todos los lotes de cajas del proyecto
        Estrategia: 
        1. Ordenar cajas por volumen (mayor primero)
        2. Intentar ubicar cada caja
        3. Escanear espacios residuales
        """
        self.proyecto.limpiar_ubicaciones()
        self.detector_colisiones.limpiar_grid()
        
        # Preparar lista de cajas individuales (expandir cantidad)
        cajas_individuales = []
        for lote in self.proyecto.cajas_lotes:
            for i in range(lote.cantidad):
                cajas_individuales.append(lote)
        
        # Ordenar por volumen descendente (First Fit Decreasing)
        cajas_individuales.sort(key=lambda c: c.volumen(), reverse=True)
        
        # Intentar empacar cada caja
        cajas_no_empacadas = []
        for caja in cajas_individuales:
            ubicada = self._buscar_ubicacion(caja)
            if ubicada:
                self.proyecto.ubicar_caja(ubicada)
                self.detector_colisiones.agregar_caja_al_grid(ubicada)
            else:
                cajas_no_empacadas.append(caja)
        
        if cajas_no_empacadas:
            print(f"Atención: {len(cajas_no_empacadas)} cajas no pudieron ser empacadas")
    
    def _buscar_ubicacion(self, caja: Caja) -> Optional[CajaUbicada]:
        """
        Busca la mejor ubicación para una caja
        Intenta todas las rotaciones en orden de prioridad
        """
        
        # Intenta cada rotación
        for rot_idx in range(len(Orientacion.ROTACIONES)):
            dims_rotadas = Orientacion.aplicar_rotacion(
                (caja.largo * self.scale, caja.alto * self.scale, caja.ancho * self.scale),
                rot_idx
            )
            
            # Buscar posición válida
            pos = self._buscar_posicion_valida(dims_rotadas, caja)
            
            if pos:
                caja_ubicada = CajaUbicada(
                    caja_id=f"{caja.proveedor}_{id(caja)}",
                    posicion=pos,
                    dimensiones=dims_rotadas,
                    rotacion=rot_idx,
                    proveedor=caja.proveedor,
                    color=caja.color
                )
                
                # Validar sin colisiones
                if self.detector_colisiones.puede_ubicarse_rapido(caja_ubicada):
                    return caja_ubicada
        
        return None
    
    def _buscar_posicion_valida(self, dims: Tuple[float, float, float], caja: Caja) -> Optional[Tuple[float, float, float]]:
        """
        Búsqueda inteligente de posición
        Prioridad: X (largo), Z (ancho), Y (alto)
        """
        dx, dy, dz = dims[0] / 2, dims[1] / 2, dims[2] / 2
        
        # Paso de escaneo adaptativo
        step_x = max(dims[0] / 2, 0.5 * self.scale)
        step_z = max(dims[2] / 2, 0.5 * self.scale)
        step_y = max(dims[1] / 2, 0.5 * self.scale)
        
        # Escaneo: desde fondo a puerta (X), ancho (Z), alto (Y)
        curr_x = self.start_pos[0] + dx
        while curr_x + dx <= self.cont_dims[0] / 2:
            curr_z = self.start_pos[2] + dz
            while curr_z + dz <= self.cont_dims[2] / 2:
                curr_y = self.start_pos[1] + dy
                while curr_y + dy <= self.cont_dims[1] / 2:
                    pos = (curr_x, curr_y, curr_z)
                    
                    # Crear caja temporal para verificar
                    caja_temp = CajaUbicada(
                        caja_id="temp",
                        posicion=pos,
                        dimensiones=dims,
                        rotacion=0,
                        proveedor=caja.proveedor,
                        color=caja.color
                    )
                    
                    # Verificar colisiones contra cajas ya ubicadas
                    if self.detector_colisiones.puede_ubicarse(caja_temp, self.proyecto.cajas_ubicadas):
                        return pos
                    
                    curr_y += step_y
                curr_z += step_z
            curr_x += step_x
        
        return None
    
    def optimizar_distribucion(self) -> dict:
        """
        Ejecuta el empaquetado y retorna estadísticas
        """
        self.empacar_lotes()
        return self.proyecto.estadisticas()
