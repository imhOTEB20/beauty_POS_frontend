"""
Módulo para cargar y aplicar estilos al dashboard
"""
import os
from pathlib import Path

class StyleLoader:
    """Clase para gestionar la carga de estilos QSS"""
    
    # Paleta de colores disponible para uso en código
    COLORS = {
        'primario': '#2C3E50',      # Azul Oscuro
        'secundario': '#3498DB',    # Azul Brillante
        'acento': '#E74C3C',        # Rojo
        'acento_2':'#21618C', 
        'fondo': '#ECF0F1',         # Gris Claro
        'texto': '#2C3E50',         # Azul Oscuro
        'complementario_1': '#FFFFFF',
        'complementario_2': '#27AE60',       # Verde
        'complementario_3': '#F39C12',       # Naranja
        'complementario_4': '#E74C3C',        # Rojo
        'complementario_5': '#3498DB',          # Azul
        'gris': '#95A5A6',
        'gris_oscuro': '#7F8C8D',
        'borde': '#BDC3C7'
    }
    
    def __init__(self, style_file='styles.qss', palette=COLORS):
        """
        Inicializar el cargador de estilos
        
        Args:
            style_file (str): Nombre del archivo QSS (debe estar en la misma carpeta o en 'styles/')
        """
        self.style_file = style_file
        self.palette = palette
        self.stylesheet = None
    
    def load_stylesheet(self):
        """
        Cargar el archivo QSS desde el sistema de archivos
        
        Returns:
            str: Contenido del archivo QSS o None si hay error
        """
        # Intentar cargar desde varias ubicaciones
        possible_paths = [
            Path(self.style_file),                          # Mismo directorio
            Path('styles') / self.style_file,               # Carpeta styles
            Path('views') / self.style_file,                # Carpeta views
            Path('resources') / self.style_file,            # Carpeta resources
            Path(__file__).parent / self.style_file,        # Directorio del módulo
        ]
        
        for path in possible_paths:
            if path.exists():
                try:
                    with open(path, "r", encoding='utf-8') as f:
                        self.stylesheet = f.read()
                    # reemplazar cada marcador por su valor
                    for key, value in self.palette.items():
                        self.stylesheet = self.stylesheet.replace(f"{{{{{key}}}}}", value)
                    return self.stylesheet

                except Exception as e:
                    print(f"✗ Error al leer {path}: {e}")
        
        print(f"✗ No se pudo encontrar el archivo de estilos: {self.style_file}")
        return None
    
    def apply_to_app(self, app):
        """
        Aplicar el stylesheet a toda la aplicación
        
        Args:
            app (QApplication): Instancia de la aplicación Qt
        """
        if self.stylesheet is None:
            self.load_stylesheet()
        
        if self.stylesheet:
            app.setStyleSheet(self.stylesheet)
            print("✓ Estilos aplicados a la aplicación")
        else:
            print("✗ No se pudieron aplicar los estilos")
    
    def apply_to_widget(self, widget):
        """
        Aplicar el stylesheet a un widget específico
        
        Args:
            widget (QWidget): Widget al que aplicar los estilos
        """
        if self.stylesheet is None:
            self.load_stylesheet()
        
        if self.stylesheet:
            widget.setStyleSheet(self.stylesheet)
            print(f"✓ Estilos aplicados al widget: {widget.objectName()}")
        else:
            print("✗ No se pudieron aplicar los estilos")
    
    @staticmethod
    def get_color(color_name):
        """
        Obtener un color de la paleta por nombre
        
        Args:
            color_name (str): Nombre del color
            
        Returns:
            str: Código hexadecimal del color
        """
        return StyleLoader.COLORS.get(color_name.lower(), '#000000')
    
    @staticmethod
    def set_widget_color(widget, bg_color=None, text_color=None):
        """
        Establecer colores personalizados a un widget específico
        
        Args:
            widget (QWidget): Widget a modificar
            bg_color (str): Color de fondo (hex o nombre de la paleta)
            text_color (str): Color del texto (hex o nombre de la paleta)
        """
        style = []
        
        if bg_color:
            # Si es un nombre de la paleta, obtener el hex
            if not bg_color.startswith('#'):
                bg_color = StyleLoader.get_color(bg_color)
            style.append(f"background-color: {bg_color};")
        
        if text_color:
            # Si es un nombre de la paleta, obtener el hex
            if not text_color.startswith('#'):
                text_color = StyleLoader.get_color(text_color)
            style.append(f"color: {text_color};")
        
        if style:
            widget.setStyleSheet(' '.join(style))


def apply_styles_to_dashboard(app_or_widget):
    """
    Función de conveniencia para aplicar estilos rápidamente
    
    Args:
        app_or_widget: QApplication o QWidget
        
    Example:
        # Para toda la aplicación
        apply_styles_to_dashboard(app)
        
        # Para un widget específico
        apply_styles_to_dashboard(main_window)
    """
    loader = StyleLoader()
    
    # Detectar si es QApplication o QWidget
    if hasattr(app_or_widget, 'setStyleSheet'):
        loader.apply_to_widget(app_or_widget)
    else:
        loader.apply_to_app(app_or_widget)
