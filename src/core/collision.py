"""
Sistema de detección de colisiones con spatial hashing para O(1) búsqueda
"""

from typing import List, Tuple, Dict, Set
from src.core.container_data import CajaUbicada
import math


class SpatialHashGrid:
    """Grid 3D para búsqueda rápida de colisiones"""
    
    def __init__(self, cell_size: float = 10.0):
        """
        Args:
            cell_size: Tamaño de cada celda en cm
        """
        self.cell_size = cell_size
        self.grid: Dict[Tuple[int, int, int], Set[int]] = {}  # cell -> set of box indices
        self.boxes: List[CajaUbicada] = []
    
    def _get_cell_coords(self, pos: Tuple[float, float, float]) -> Tuple[int, int, int]:
        """Convierte coordenada 3D a celda del grid"""
        return (
            int(math.floor(pos[0] / self.cell_size)),
            int(math.floor(pos[1] / self.cell_size)),
            int(math.floor(pos[2] / self.cell_size))
        )
    
    def _get_cells_for_box(self, caja: CajaUbicada) -> Set[Tuple[int, int, int]]:
        """Obtiene todas las celdas ocupadas por una caja"""
        dx, dy, dz = caja.dimensiones[0]/2, caja.dimensiones[1]/2, caja.dimensiones[2]/2
        px, py, pz = caja.posicion
        
        # Extremos de la caja
        min_cell = self._get_cell_coords((px - dx, py - dy, pz - dz))
        max_cell = self._get_cell_coords((px + dx, py + dy, pz + dz))
        
        cells = set()
        for x in range(min_cell[0], max_cell[0] + 1):
            for y in range(min_cell[1], max_cell[1] + 1):
                for z in range(min_cell[2], max_cell[2] + 1):
                    cells.add((x, y, z))
        return cells
    
    def agregar_caja(self, caja: CajaUbicada) -> None:
        """Agrega una caja al grid spatial"""
        box_idx = len(self.boxes)
        self.boxes.append(caja)
        
        # Registrar en todas las celdas ocupadas
        for cell in self._get_cells_for_box(caja):
            if cell not in self.grid:
                self.grid[cell] = set()
            self.grid[cell].add(box_idx)
    
    def obtener_candidatos_colision(self, caja: CajaUbicada) -> List[CajaUbicada]:
        """Obtiene cajas que podrían colisionar con la dada"""
        candidatos_idx = set()
        
        for cell in self._get_cells_for_box(caja):
            if cell in self.grid:
                candidatos_idx.update(self.grid[cell])
        
        return [self.boxes[i] for i in candidatos_idx]
    
    def limpiar(self) -> None:
        """Limpia el grid"""
        self.grid.clear()
        self.boxes.clear()


class DetectorColisiones:
    """Detecta colisiones entre cajas usando AABB (Axis-Aligned Bounding Box)"""
    
    def __init__(self, tolerance: float = 0.001):
        """
        Args:
            tolerance: Margen de tolerancia en cm para permitir pequeños gaps
        """
        self.tolerance = tolerance
        self.spatial_hash = SpatialHashGrid(cell_size=20.0)
    
    def hay_colision(self, caja1: CajaUbicada, caja2: CajaUbicada) -> bool:
        """Verifica si dos cajas se solapan (colisionan)"""
        # Extraer datos
        p1, d1 = caja1.posicion, caja1.dimensiones
        p2, d2 = caja2.posicion, caja2.dimensiones
        
        # Semi-dimensiones
        dx1, dy1, dz1 = d1[0]/2, d1[1]/2, d1[2]/2
        dx2, dy2, dz2 = d2[0]/2, d2[1]/2, d2[2]/2
        
        # AABB test
        collision = (
            abs(p1[0] - p2[0]) < (dx1 + dx2) - self.tolerance and
            abs(p1[1] - p2[1]) < (dy1 + dy2) - self.tolerance and
            abs(p1[2] - p2[2]) < (dz1 + dz2) - self.tolerance
        )
        
        return collision
    
    def puede_ubicarse(self, nueva_caja: CajaUbicada, cajas_existentes: List[CajaUbicada]) -> bool:
        """Verifica si una caja puede ubicarse sin colisiones"""
        for caja_existente in cajas_existentes:
            if self.hay_colision(nueva_caja, caja_existente):
                return False
        return True
    
    def puede_ubicarse_rapido(self, nueva_caja: CajaUbicada) -> bool:
        """Verifica colisiones usando spatial hash (O(1))"""
        candidatos = self.spatial_hash.obtener_candidatos_colision(nueva_caja)
        
        for candidato in candidatos:
            if self.hay_colision(nueva_caja, candidato):
                return False
        return True
    
    def agregar_caja_al_grid(self, caja: CajaUbicada) -> None:
        """Agrega caja al grid spatial para búsquedas rápidas"""
        self.spatial_hash.agregar_caja(caja)
    
    def limpiar_grid(self) -> None:
        """Limpia el grid spatial"""
        self.spatial_hash.limpiar()
