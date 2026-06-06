"""
Generador de reportes de carga de contenedor
"""

from src.core.container_data import ProyectoContenedor
from datetime import datetime
import json


class ReportGenerator:
    """
    Genera reportes de utilización de contenedores
    """
    
    @staticmethod
    def generar_reporte_texto(proyecto: ProyectoContenedor) -> str:
        """
        Genera un reporte en texto plano
        """
        stats = proyecto.estadisticas()
        
        reporte = []
        reporte.append("="*80)
        reporte.append("REPORTE DE CARGA DE CONTENEDOR - NEXCOM LOGISTICS")
        reporte.append("="*80)
        reporte.append("")
        
        # Header
        reporte.append(f"Nombre Proyecto:      {proyecto.nombre_proyecto}")
        reporte.append(f"Tipo Contenedor:      {stats['contenedor']}")
        reporte.append(f"Fecha Creación:       {stats['fecha_creacion']}")
        reporte.append("")
        
        # Estádísticas de volumen
        reporte.append("-" * 80)
        reporte.append("ESTÁDÍSTICAS DE VOLUMEN (CBM)")
        reporte.append("-" * 80)
        reporte.append(f"CBM Total Contenedor:  {stats['cbm_total']:.2f} m³")
        reporte.append(f"CBM Ocupado:           {stats['cbm_ocupado']:.2f} m³")
        reporte.append(f"CBM Disponible:        {stats['cbm_disponible']:.2f} m³")
        reporte.append(f"Utilización:          {stats['utilizacion_porcentaje']:.1f}%")
        reporte.append("")
        
        # Información de cajas
        reporte.append("-" * 80)
        reporte.append("INFORMACIÓN DE CARGA")
        reporte.append("-" * 80)
        reporte.append(f"Total Cajas Ubicadas:  {stats['cajas_totales_ubicadas']}")
        reporte.append(f"Peso Total:            {stats['peso_total_kg']:.2f} kg")
        reporte.append("")
        
        # Detalles por proveedor
        if stats['proveedores']:
            reporte.append("-" * 80)
            reporte.append("DETALLES POR PROVEEDOR")
            reporte.append("-" * 80)
            for proveedor, cantidad in stats['proveedores'].items():
                reporte.append(f"  {proveedor:.<40} {cantidad:>8} cajas")
            reporte.append("")
        
        reporte.append("="*80)
        reporte.append(f"Reporte generado: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        reporte.append("="*80)
        
        return "\n".join(reporte)
    
    @staticmethod
    def generar_reporte_json(proyecto: ProyectoContenedor) -> str:
        """
        Genera un reporte en formato JSON
        """
        return proyecto.to_json()
    
    @staticmethod
    def imprimir_reporte(proyecto: ProyectoContenedor) -> None:
        """
        Imprime el reporte en consola
        """
        print(ReportGenerator.generar_reporte_texto(proyecto))
