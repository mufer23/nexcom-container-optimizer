"""
Gestión de datos de contenedores y cajas
"""

from dataclasses import dataclass, asdict
from typing import List, Dict, Tuple
from src.utils.constants import CONTENEDORES
import json
from datetime import datetime


@dataclass
class Caja:
    """Representación de una caja individual"""
    id: str
    largo: float  # cm
    ancho: float  # cm
    alto: float   # cm
    peso: float   # kg
    cantidad: int
    proveedor: str
    color: Tuple[float, float, float]  # RGB normalizado
    
    def volumen(self) -> float:
        """Calcula volumen en m³"""
        return (self.largo * self.ancho * self.alto) / 1_000_000
    
    def volumen_total(self) -> float:
        """Volumen total de todas las cajas"""
        return self.volumen() * self.cantidad
    
    def peso_total(self) -> float:
        """Peso total de todas las cajas"""
        return self.peso * self.cantidad


@dataclass
class CajaUbicada:
    """Caja con posición y orientación en el contenedor"""
    caja_id: str
    posicion: Tuple[float, float, float]  # Centro (x, y, z)
    dimensiones: Tuple[float, float, float]  # (largo, ancho, alto) después de rotación
    rotacion: int  # 0-5 representa 6 orientaciones posibles
    proveedor: str
    color: Tuple[float, float, float]
    
    def to_dict(self) -> dict:
        return {
            'caja_id': self.caja_id,
            'posicion': self.posicion,
            'dimensiones': self.dimensiones,
            'rotacion': self.rotacion,
            'proveedor': self.proveedor,
            'color': self.color
        }


class ProyectoContenedor:
    """Gestión completa de un proyecto de contenedor"""
    
    def __init__(self, tipo_contenedor: str):
        self.tipo_contenedor = tipo_contenedor
        self.datos_contenedor = CONTENEDORES[tipo_contenedor]
        self.cajas_lotes: List[Caja] = []  # Lotes de cajas ingresadas
        self.cajas_ubicadas: List[CajaUbicada] = []  # Cajas con posición
        self.fecha_creacion = datetime.now().isoformat()
        self.nombre_proyecto = f"Proyecto_{tipo_contenedor}_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
    
    def agregar_lote(self, caja: Caja) -> None:
        """Agrega un lote de cajas al proyecto"""
        self.cajas_lotes.append(caja)
    
    def ubicar_caja(self, caja_ubicada: CajaUbicada) -> None:
        """Registra una caja ubicada en el contenedor"""
        self.cajas_ubicadas.append(caja_ubicada)
    
    def limpiar_ubicaciones(self) -> None:
        """Limpia todas las cajas ubicadas (reinicia simulación)"""
        self.cajas_ubicadas.clear()
    
    def estadisticas(self) -> Dict:
        """Calcula estadísticas del proyecto"""
        cbm_total = self.datos_contenedor['cbm']
        
        # Calcular CBM ocupado
        cbm_ocupado = sum(
            (dim[0] * dim[1] * dim[2]) / 1_000_000 
            for caja in self.cajas_ubicadas 
            for dim in [caja.dimensiones]  # Por cada caja ubicada
        ) * len([c for c in self.cajas_ubicadas if c.caja_id])  # Ajuste por cantidad
        
        # Contar cajas por proveedor
        proveedores_count = {}
        for caja in self.cajas_ubicadas:
            proveedores_count[caja.proveedor] = proveedores_count.get(caja.proveedor, 0) + 1
        
        peso_total = sum(caja.peso for caja in self.cajas_lotes for _ in range(caja.cantidad))
        
        return {
            'contenedor': self.tipo_contenedor,
            'cbm_total': cbm_total,
            'cbm_ocupado': min(cbm_ocupado, cbm_total),  # No puede exceder total
            'cbm_disponible': max(0, cbm_total - cbm_ocupado),
            'utilizacion_porcentaje': (cbm_ocupado / cbm_total * 100) if cbm_total > 0 else 0,
            'cajas_totales_ubicadas': len(self.cajas_ubicadas),
            'proveedores': proveedores_count,
            'peso_total_kg': peso_total,
            'fecha_creacion': self.fecha_creacion
        }
    
    def to_dict(self) -> dict:
        """Serializa el proyecto a diccionario"""
        return {
            'nombre': self.nombre_proyecto,
            'tipo_contenedor': self.tipo_contenedor,
            'fecha_creacion': self.fecha_creacion,
            'cajas_lotes': [asdict(c) for c in self.cajas_lotes],
            'cajas_ubicadas': [c.to_dict() for c in self.cajas_ubicadas],
            'estadisticas': self.estadisticas()
        }
    
    def to_json(self) -> str:
        """Exporta el proyecto a JSON"""
        return json.dumps(self.to_dict(), indent=2, ensure_ascii=False)
    
    @staticmethod
    def from_json(json_str: str) -> 'ProyectoContenedor':
        """Carga un proyecto desde JSON"""
        data = json.loads(json_str)
        proyecto = ProyectoContenedor(data['tipo_contenedor'])
        proyecto.nombre_proyecto = data['nombre']
        proyecto.fecha_creacion = data['fecha_creacion']
        
        # Reconstruir cajas ubicadas
        for caja_data in data['cajas_ubicadas']:
            caja_ubicada = CajaUbicada(
                caja_id=caja_data['caja_id'],
                posicion=tuple(caja_data['posicion']),
                dimensiones=tuple(caja_data['dimensiones']),
                rotacion=caja_data['rotacion'],
                proveedor=caja_data['proveedor'],
                color=tuple(caja_data['color'])
            )
            proyecto.cajas_ubicadas.append(caja_ubicada)
        
        return proyecto
