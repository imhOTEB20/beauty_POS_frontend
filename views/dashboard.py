# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'dashboard_con_scroll_area.ui'
## MODULARIZADO Y CORREGIDO
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt, QEvent)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform, QStandardItemModel, QStandardItem)
from PySide6.QtWidgets import (QApplication, QComboBox, QDateEdit, QCalendarWidget, QFrame,
    QGridLayout, QHeaderView, QLCDNumber, QLabel,
    QLineEdit, QPushButton, QScrollArea, QSizePolicy,
    QSpinBox, QStackedWidget, QTableView, QTextEdit,
    QVBoxLayout, QHBoxLayout, QWidget)

from views.menu_bar import MenuBar

class Ui_MainWindow(object):
    def setupUi(self, MainWindow, credenciales):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")

        self.credenciales = credenciales
        self.MainWindow = MainWindow  # Guardar referencia
        
        MainWindow.resize(1278, 879)
        
        # Configurar fonts reutilizables
        self._setup_fonts()
        
        # Layout principal para la ventana
        self._setup_main_layout(MainWindow)
        
        # MenuBar - ahora se integra en el layout
        self._setup_menu_bar(MainWindow)
        
        # ScrollArea principal
        self._setup_scroll_area()
        
        # Widget contenedor principal
        self._setup_main_container()
        
        # Stacked Widget para páginas
        self._setup_stacked_widget()
        
        # Página abierta (principal)
        self._setup_page_open()
        
        # Página cerrada
        self._setup_page_close()
        
        # Datos de caja (footer)
        self._setup_datos_caja()
        
        # Finalizar configuración
        self.scrollArea.setWidget(self.scrollAreaWidget)
        
        # IMPORTANTE: Establecer el centralWidget en MainWindow
        if hasattr(MainWindow, 'setCentralWidget'):
            MainWindow.setCentralWidget(self.centralWidget)
        else:
            # Si no es QMainWindow, usar setLayout
            MainWindow.setLayout(self.mainLayout)
        
        self.retranslateUi(MainWindow)
        self.page_conteiner.setCurrentIndex(0)
        QMetaObject.connectSlotsByName(MainWindow)

    def _setup_fonts(self):
        """Configurar fonts reutilizables"""
        self.font_10 = QFont()
        self.font_10.setPointSize(10)
        
        self.font_12 = QFont()
        self.font_12.setPointSize(12)
        
        self.font_14 = QFont()
        self.font_14.setPointSize(14)
        
        self.font_16_bold = QFont()
        self.font_16_bold.setPointSize(16)
        self.font_16_bold.setBold(True)
        
        self.font_20 = QFont()
        self.font_20.setPointSize(20)

    def _setup_main_layout(self, MainWindow):
        """Configurar layout principal de la ventana"""
        self.centralWidget = QWidget(MainWindow)
        self.centralWidget.setObjectName(u"centralWidget")
        
        # Layout vertical principal que ocupará toda la ventana
        self.mainLayout = QVBoxLayout(self.centralWidget)
        self.mainLayout.setObjectName(u"mainLayout")
        self.mainLayout.setContentsMargins(0, 0, 0, 0)
        self.mainLayout.setSpacing(0)

    def _setup_menu_bar(self, MainWindow):
        """Configurar MenuBar de forma responsive"""
        # Crear el MenuBar sin geometry fija
        self.menuBar = MenuBar(MainWindow)
        self.menuBar.setObjectName(u"menubar")
        
        # Si es QMainWindow, usar setMenuBar
        if hasattr(MainWindow, 'setMenuBar'):
            MainWindow.setMenuBar(self.menuBar)
        else:
            # Si no, agregarlo al layout principal
            self.mainLayout.addWidget(self.menuBar)

    def _setup_scroll_area(self):
        """Configurar ScrollArea principal"""
        self.scrollArea = QScrollArea(self.centralWidget)
        self.scrollArea.setObjectName(u"scrollArea")
        self.scrollArea.setWidgetResizable(True)
        self.scrollArea.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAsNeeded)
        self.scrollArea.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAsNeeded)
        
        # Agregar al layout principal
        self.mainLayout.addWidget(self.scrollArea)

    def _setup_main_container(self):
        """Configurar widget contenedor principal"""
        self.scrollAreaWidget = QWidget()
        self.scrollAreaWidget.setObjectName(u"scrollAreaWidget")
        # IMPORTANTE: Establecer tamaño mínimo fijo para el contenido
        # Esto asegura que siempre mantenga este tamaño y aparezcan scrolls si la ventana es más pequeña
        self.scrollAreaWidget.setMinimumSize(QSize(1271, 880))
        
        self.v_principal_layout = QVBoxLayout(self.scrollAreaWidget)
        self.v_principal_layout.setObjectName(u"v_principal_layout")
        self.v_principal_layout.setContentsMargins(0, 0, 0, 0)
        self.v_principal_layout.setSpacing(0)

    def _setup_stacked_widget(self):
        """Configurar StackedWidget para páginas"""
        self.page_conteiner = QStackedWidget(self.scrollAreaWidget)
        self.page_conteiner.setObjectName(u"page_conteiner")
        self.v_principal_layout.addWidget(self.page_conteiner)

    def _setup_page_open(self):
        """Configurar página principal (caja abierta) - RESPONSIVE"""
        self.page_open_2 = QWidget()
        self.page_open_2.setObjectName(u"page_open_2")
        
        # Layout horizontal principal para distribuir contenido
        self.page_open_layout = QHBoxLayout(self.page_open_2)
        self.page_open_layout.setObjectName(u"page_open_layout")
        self.page_open_layout.setContentsMargins(0, 0, 0, 0)
        self.page_open_layout.setSpacing(0)
        
        # Columna izquierda (sector productos y datos)
        self._setup_columna_izquierda()
        
        # Columna derecha (totales y logo)
        self._setup_columna_derecha()
        
        self.page_conteiner.addWidget(self.page_open_2)

    def _setup_columna_izquierda(self):
        """Configurar columna izquierda con productos, comprobante y cliente"""
        self.columna_izquierda = QWidget()
        self.columna_izquierda.setObjectName(u"columna_izquierda")
        self.columna_izquierda.setMinimumWidth(900)
        
        self.layout_columna_izq = QVBoxLayout(self.columna_izquierda)
        self.layout_columna_izq.setObjectName(u"layout_columna_izq")
        self.layout_columna_izq.setContentsMargins(0, 0, 0, 0)
        self.layout_columna_izq.setSpacing(10)
        
        # Agregar secciones
        self._setup_sector_producto_responsive()
        self._setup_comprobante_frame_responsive()
        self._setup_cliente_frame_responsive()
        
        # Agregar al layout principal
        self.page_open_layout.addWidget(self.columna_izquierda, stretch=2)

    def _setup_columna_derecha(self):
        """Configurar columna derecha con totales, departamentos y logo"""
        self.columna_derecha = QWidget()
        self.columna_derecha.setObjectName(u"columna_derecha")
        self.columna_derecha.setMinimumWidth(351)
        self.columna_derecha.setMaximumWidth(400)
        
        self.layout_columna_der = QVBoxLayout(self.columna_derecha)
        self.layout_columna_der.setObjectName(u"layout_columna_der")
        self.layout_columna_der.setContentsMargins(10, 0, 0, 0)
        self.layout_columna_der.setSpacing(10)
        
        # Agregar secciones
        self._setup_totales_frame_responsive()
        self._setup_departamento_frame_responsive()
        self._setup_logo_frame_responsive()
        
        # Agregar stretch al final
        self.layout_columna_der.addStretch()
        
        # Agregar al layout principal
        self.page_open_layout.addWidget(self.columna_derecha, stretch=1)

    def _setup_sector_producto_responsive(self):
        """Sector de productos - VERSIÓN RESPONSIVE"""
        self.sector_producto_widget_2 = QWidget()
        self.sector_producto_widget_2.setObjectName(u"sector_producto_widget_2")
        
        layout = QVBoxLayout(self.sector_producto_widget_2)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(5)
        
        # Controles superiores (lector, cantidad, búsqueda)
        controles_widget = QWidget()
        controles_layout = QHBoxLayout(controles_widget)
        controles_layout.setContentsMargins(0, 0, 0, 0)
        
        self._setup_lector_barras_frame()
        self._setup_cantidades_frame()
        self._setup_listado_precios_frame()
        
        controles_layout.addWidget(self.lector_barras_frame_2)
        controles_layout.addWidget(self.cantidades_frame_2)
        controles_layout.addWidget(self.listado_precios_frame_2)
        controles_layout.addStretch()
        
        layout.addWidget(controles_widget)
        
        # Tabla de productos
        self._setup_tabla_productos()
        layout.addWidget(self.tabla_productos_2, stretch=1)
        
        # Botones de tabla
        self._setup_botones_tabla()
        layout.addWidget(self.botones_tabla_frame_2)
        
        self.layout_columna_izq.addWidget(self.sector_producto_widget_2, stretch=2)

    def _setup_totales_frame_responsive(self):
        """Frame de totales - VERSIÓN RESPONSIVE"""
        self.totales_frame_2 = QFrame()
        self.totales_frame_2.setObjectName(u"totales_frame_2")
        self.totales_frame_2.setFrameShape(QFrame.Shape.StyledPanel)
        self.totales_frame_2.setFrameShadow(QFrame.Shadow.Raised)
        
        layout = QVBoxLayout(self.totales_frame_2)
        layout.setContentsMargins(10, 10, 10, 10)
        layout.setSpacing(5)
        
        # Subtotal, Descuento/Recargo, Total
        self._setup_subtotal_frame()
        layout.addWidget(self.subtotal_frame_2)
        
        self._setup_descuento_recargo_frame()
        layout.addWidget(self.descuento_recargo_frame_2)
        
        self._setup_total_frame()
        layout.addWidget(self.total_frame_2)
        
        # Botones de acción
        self._setup_botones_accion()
        layout.addWidget(self.boton_cobrar_2)
        
        botones_row = QWidget()
        botones_row_layout = QHBoxLayout(botones_row)
        botones_row_layout.setContentsMargins(0, 0, 0, 0)
        botones_row_layout.addWidget(self.boton_nueva_venta_2)
        botones_row_layout.addWidget(self.boton_ver_precio_2)
        layout.addWidget(botones_row)
        
        self.layout_columna_der.addWidget(self.totales_frame_2)

    def _setup_departamento_frame_responsive(self):
        """Frame de departamento - VERSIÓN RESPONSIVE"""
        self.departamento_frame_2 = QFrame()
        self.departamento_frame_2.setObjectName(u"departamento_frame_2")
        self.departamento_frame_2.setFrameShape(QFrame.Shape.StyledPanel)
        self.departamento_frame_2.setFrameShadow(QFrame.Shadow.Raised)
        
        layout = QVBoxLayout(self.departamento_frame_2)
        layout.setContentsMargins(10, 10, 10, 10)
        
        self.l_departamento_2 = QLabel()
        self.l_departamento_2.setObjectName(u"l_departamento_2")
        self.l_departamento_2.setFont(self.font_12)
        self.l_departamento_2.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(self.l_departamento_2)
        
        self.area_botones_departamento_2 = QScrollArea()
        self.area_botones_departamento_2.setObjectName(u"area_botones_departamento_2")
        self.area_botones_departamento_2.setWidgetResizable(True)
        self.area_botones_departamento_2.setMinimumHeight(180)
        
        self.scrollAreaWidgetContents_4 = QWidget()
        self.scrollAreaWidgetContents_4.setObjectName(u"scrollAreaWidgetContents_4")
        self.area_botones_departamento_2.setWidget(self.scrollAreaWidgetContents_4)
        
        layout.addWidget(self.area_botones_departamento_2)
        
        self.layout_columna_der.addWidget(self.departamento_frame_2)

    def _setup_logo_frame_responsive(self):
        """Frame del logo - VERSIÓN RESPONSIVE"""
        self.logo_frame_2 = QFrame()
        self.logo_frame_2.setObjectName(u"logo_frame_2")
        self.logo_frame_2.setFrameShape(QFrame.Shape.StyledPanel)
        self.logo_frame_2.setFrameShadow(QFrame.Shadow.Raised)
        self.logo_frame_2.setMinimumHeight(200)
        
        layout = QVBoxLayout(self.logo_frame_2)
        layout.setContentsMargins(10, 10, 10, 10)
        
        self.label_4 = QLabel()
        self.label_4.setObjectName(u"label_4")
        self.label_4.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(self.label_4, stretch=1)
        
        self.label_3 = QLabel()
        self.label_3.setObjectName(u"label_3")
        self.label_3.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(self.label_3)
        
        self.layout_columna_der.addWidget(self.logo_frame_2)

    def _setup_comprobante_frame_responsive(self):
        """Frame de comprobante - VERSIÓN RESPONSIVE"""
        self.comprobante_frame_2 = QFrame()
        self.comprobante_frame_2.setObjectName(u"comprobante_frame_2")
        self.comprobante_frame_2.setFrameShape(QFrame.Shape.StyledPanel)
        self.comprobante_frame_2.setFrameShadow(QFrame.Shadow.Raised)
        
        layout = QVBoxLayout(self.comprobante_frame_2)
        layout.setContentsMargins(10, 10, 10, 10)
        layout.setSpacing(5)
        
        # Título
        self.l_titulo_comprobante_3 = QLabel()
        self.l_titulo_comprobante_3.setObjectName(u"l_titulo_comprobante_3")
        self.l_titulo_comprobante_3.setFont(self.font_12)
        layout.addWidget(self.l_titulo_comprobante_3)
        
        # Datos del comprobante
        self._setup_datos_comprobante_frame()
        layout.addWidget(self.datos_comprobante_frame_2)
        
        # Observaciones
        self._setup_observaciones_frame()
        layout.addWidget(self.observaciones_frame_2)
        
        self.layout_columna_izq.addWidget(self.comprobante_frame_2)

    def _setup_cliente_frame_responsive(self):
        """Frame de cliente - VERSIÓN RESPONSIVE"""
        self.cliente_frame_2 = QFrame()
        self.cliente_frame_2.setObjectName(u"cliente_frame_2")
        self.cliente_frame_2.setFrameShape(QFrame.Shape.StyledPanel)
        self.cliente_frame_2.setFrameShadow(QFrame.Shadow.Raised)
        
        layout = QVBoxLayout(self.cliente_frame_2)
        layout.setContentsMargins(10, 10, 10, 10)
        
        # Título
        self.l_titulo_comprobante_4 = QLabel()
        self.l_titulo_comprobante_4.setObjectName(u"l_titulo_comprobante_4")
        self.l_titulo_comprobante_4.setFont(self.font_12)
        layout.addWidget(self.l_titulo_comprobante_4)
        
        # Formulario de cliente
        self._setup_form_cliente()
        layout.addWidget(self.gridLayoutWidget_2)
        
        self.layout_columna_izq.addWidget(self.cliente_frame_2)

    def _setup_totales_widget(self):
        """Configurar widget de totales (panel derecho)"""
        self.totales_widget_2 = QWidget(self.page_open_2)
        self.totales_widget_2.setObjectName(u"totales_widget_2")
        self.totales_widget_2.setGeometry(QRect(920, 0, 351, 591))
        
        # Frame de totales
        self._setup_totales_frame()
        
        # Frame de departamentos
        self._setup_departamento_frame()

    def _setup_totales_frame(self):
        """Configurar frame de totales y botones de acción"""
        self.totales_frame_2 = QFrame(self.totales_widget_2)
        self.totales_frame_2.setObjectName(u"totales_frame_2")
        self.totales_frame_2.setGeometry(QRect(0, 0, 351, 281))
        self.totales_frame_2.setFrameShape(QFrame.Shape.StyledPanel)
        self.totales_frame_2.setFrameShadow(QFrame.Shadow.Raised)
        
        # Subtotal
        self._setup_subtotal_frame()
        
        # Descuento/Recargo
        self._setup_descuento_recargo_frame()
        
        # Total
        self._setup_total_frame()
        
        # Botones de acción
        self._setup_botones_accion()

    def _setup_subtotal_frame(self):
        """Frame de subtotal"""
        self.subtotal_frame_2 = QFrame()
        self.subtotal_frame_2.setObjectName(u"subtotal_frame_2")
        self.subtotal_frame_2.setFrameShape(QFrame.Shape.StyledPanel)
        self.subtotal_frame_2.setFrameShadow(QFrame.Shadow.Raised)
        
        layout = QHBoxLayout(self.subtotal_frame_2)
        layout.setContentsMargins(5, 5, 5, 5)
        
        self.l_subtotal_2 = QLabel()
        self.l_subtotal_2.setObjectName(u"l_subtotal_2")
        self.l_subtotal_2.setFont(self.font_12)
        layout.addWidget(self.l_subtotal_2)
        
        layout.addStretch()
        
        self.l_subtotal_result_2 = QLabel()
        self.l_subtotal_result_2.setObjectName(u"l_subtotal_result_2")
        self.l_subtotal_result_2.setFont(self.font_12)
        self.l_subtotal_result_2.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignVCenter)
        layout.addWidget(self.l_subtotal_result_2)

    def _setup_descuento_recargo_frame(self):
        """Frame de descuento/recargo"""
        self.descuento_recargo_frame_2 = QFrame()
        self.descuento_recargo_frame_2.setObjectName(u"descuento_recargo_frame_2")
        self.descuento_recargo_frame_2.setFrameShape(QFrame.Shape.StyledPanel)
        self.descuento_recargo_frame_2.setFrameShadow(QFrame.Shadow.Raised)
        
        layout = QHBoxLayout(self.descuento_recargo_frame_2)
        layout.setContentsMargins(5, 5, 5, 5)
        
        self.l_descuento_recargo_2 = QLabel()
        self.l_descuento_recargo_2.setObjectName(u"l_descuento_recargo_2")
        self.l_descuento_recargo_2.setFont(self.font_10)
        layout.addWidget(self.l_descuento_recargo_2)
        
        layout.addStretch()
        
        self.l_des_rec_result_2 = QLabel()
        self.l_des_rec_result_2.setObjectName(u"l_des_rec_result_2")
        self.l_des_rec_result_2.setFont(self.font_12)
        self.l_des_rec_result_2.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignVCenter)
        layout.addWidget(self.l_des_rec_result_2)

    def _setup_total_frame(self):
        """Frame de total con LCD"""
        self.total_frame_2 = QFrame()
        self.total_frame_2.setObjectName(u"total_frame_2")
        self.total_frame_2.setFrameShape(QFrame.Shape.StyledPanel)
        self.total_frame_2.setFrameShadow(QFrame.Shadow.Raised)
        self.total_frame_2.setMinimumHeight(65)
        
        layout = QHBoxLayout(self.total_frame_2)
        layout.setContentsMargins(5, 5, 5, 5)
        
        self.l_total_2 = QLabel()
        self.l_total_2.setObjectName(u"l_total_2")
        self.l_total_2.setFont(self.font_16_bold)
        layout.addWidget(self.l_total_2)
        
        self.total_result_2 = QLCDNumber()
        self.total_result_2.setObjectName(u"total_result_2")
        self.total_result_2.setSmallDecimalPoint(True)
        self.total_result_2.setDigitCount(8)
        self.total_result_2.setSegmentStyle(QLCDNumber.SegmentStyle.Filled)
        self.total_result_2.setProperty(u"value", 0.000000000000000)
        self.total_result_2.setProperty(u"intValue", 0)
        layout.addWidget(self.total_result_2, stretch=1)

    def _setup_botones_accion(self):
        """Botones principales de acción"""
        self.boton_cobrar_2 = QPushButton()
        self.boton_cobrar_2.setObjectName(u"boton_cobrar_2")
        self.boton_cobrar_2.setFont(self.font_12)
        self.boton_cobrar_2.setMinimumHeight(50)
        
        self.boton_nueva_venta_2 = QPushButton()
        self.boton_nueva_venta_2.setObjectName(u"boton_nueva_venta_2")
        self.boton_nueva_venta_2.setFont(self.font_10)
        self.boton_nueva_venta_2.setMinimumHeight(40)
        
        self.boton_ver_precio_2 = QPushButton()
        self.boton_ver_precio_2.setObjectName(u"boton_ver_precio_2")
        self.boton_ver_precio_2.setFont(self.font_10)
        self.boton_ver_precio_2.setMinimumHeight(40)

    def _setup_departamento_frame(self):
        """Frame de selección de departamento"""
        self.departamento_frame_2 = QFrame(self.totales_widget_2)
        self.departamento_frame_2.setObjectName(u"departamento_frame_2")
        self.departamento_frame_2.setGeometry(QRect(0, 290, 351, 221))
        self.departamento_frame_2.setFrameShape(QFrame.Shape.StyledPanel)
        self.departamento_frame_2.setFrameShadow(QFrame.Shadow.Raised)
        
        self.l_departamento_2 = QLabel(self.departamento_frame_2)
        self.l_departamento_2.setObjectName(u"l_departamento_2")
        self.l_departamento_2.setGeometry(QRect(0, 5, 351, 21))
        self.l_departamento_2.setFont(self.font_12)
        self.l_departamento_2.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        self.area_botones_departamento_2 = QScrollArea(self.departamento_frame_2)
        self.area_botones_departamento_2.setObjectName(u"area_botones_departamento_2")
        self.area_botones_departamento_2.setGeometry(QRect(10, 30, 331, 181))
        self.area_botones_departamento_2.setWidgetResizable(True)
        
        self.scrollAreaWidgetContents_4 = QWidget()
        self.scrollAreaWidgetContents_4.setObjectName(u"scrollAreaWidgetContents_4")
        self.scrollAreaWidgetContents_4.setGeometry(QRect(0, 0, 329, 179))
        self.area_botones_departamento_2.setWidget(self.scrollAreaWidgetContents_4)

    def _setup_logo_frame(self):
        """Frame con logo de la tienda"""
        self.logo_frame_2 = QFrame(self.page_open_2)
        self.logo_frame_2.setObjectName(u"logo_frame_2")
        self.logo_frame_2.setGeometry(QRect(920, 520, 351, 271))
        self.logo_frame_2.setFrameShape(QFrame.Shape.StyledPanel)
        self.logo_frame_2.setFrameShadow(QFrame.Shadow.Raised)
        
        self.label_3 = QLabel(self.logo_frame_2)
        self.label_3.setObjectName(u"label_3")
        self.label_3.setGeometry(QRect(10, 230, 331, 31))
        self.label_3.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        self.label_4 = QLabel(self.logo_frame_2)
        self.label_4.setObjectName(u"label_4")
        self.label_4.setGeometry(QRect(10, 10, 331, 211))
        self.label_4.setAlignment(Qt.AlignmentFlag.AlignCenter)

    def _setup_sector_producto(self):
        """Sector de productos (tabla y controles)"""
        self.sector_producto_widget_2 = QWidget(self.page_open_2)
        self.sector_producto_widget_2.setObjectName(u"sector_producto_widget_2")
        self.sector_producto_widget_2.setGeometry(QRect(0, 0, 911, 481))
        
        # Lector de código de barras
        self._setup_lector_barras_frame()
        
        # Cantidades
        self._setup_cantidades_frame()
        
        # Listado de precios
        self._setup_listado_precios_frame()
        
        # Tabla de productos
        self._setup_tabla_productos()
        
        # Botones de la tabla
        self._setup_botones_tabla()

    def _setup_lector_barras_frame(self):
        """Frame lector de código de barras"""
        self.lector_barras_frame_2 = QFrame()
        self.lector_barras_frame_2.setObjectName(u"lector_barras_frame_2")
        self.lector_barras_frame_2.setFrameShape(QFrame.Shape.StyledPanel)
        self.lector_barras_frame_2.setFrameShadow(QFrame.Shadow.Raised)
        self.lector_barras_frame_2.setMinimumWidth(200)
        
        layout = QVBoxLayout(self.lector_barras_frame_2)
        layout.setContentsMargins(10, 10, 10, 10)
        
        self.l_lector_codigo_2 = QLabel()
        self.l_lector_codigo_2.setObjectName(u"l_lector_codigo_2")
        self.l_lector_codigo_2.setFont(self.font_12)
        layout.addWidget(self.l_lector_codigo_2)
        
        self.lector_codigo_2 = QLineEdit()
        self.lector_codigo_2.setObjectName(u"lector_codigo_2")
        layout.addWidget(self.lector_codigo_2)

    def _setup_cantidades_frame(self):
        """Frame de control de cantidades"""
        self.cantidades_frame_2 = QFrame()
        self.cantidades_frame_2.setObjectName(u"cantidades_frame_2")
        self.cantidades_frame_2.setFrameShape(QFrame.Shape.StyledPanel)
        self.cantidades_frame_2.setFrameShadow(QFrame.Shadow.Raised)
        self.cantidades_frame_2.setMinimumWidth(110)
        self.cantidades_frame_2.setMaximumWidth(130)
        
        layout = QVBoxLayout(self.cantidades_frame_2)
        layout.setContentsMargins(10, 10, 10, 10)
        
        self.l_cantidad_2 = QLabel()
        self.l_cantidad_2.setObjectName(u"l_cantidad_2")
        self.l_cantidad_2.setFont(self.font_12)
        layout.addWidget(self.l_cantidad_2)
        
        self.spin_cantidad_2 = QSpinBox()
        self.spin_cantidad_2.setObjectName(u"spin_cantidad_2")
        self.spin_cantidad_2.setMinimum(1)
        self.spin_cantidad_2.setMaximum(1000)
        layout.addWidget(self.spin_cantidad_2)

    def _setup_listado_precios_frame(self):
        """Frame de listado de precios"""
        self.listado_precios_frame_2 = QFrame()
        self.listado_precios_frame_2.setObjectName(u"listado_precios_frame_2")
        self.listado_precios_frame_2.setFrameShape(QFrame.Shape.StyledPanel)
        self.listado_precios_frame_2.setFrameShadow(QFrame.Shadow.Raised)
        self.listado_precios_frame_2.setMinimumWidth(250)
        
        layout = QVBoxLayout(self.listado_precios_frame_2)
        layout.setContentsMargins(10, 10, 10, 10)
        layout.setSpacing(5)
        
        self.boton_buscar_2 = QPushButton()
        self.boton_buscar_2.setObjectName(u"boton_buscar_2")
        self.boton_buscar_2.setFont(self.font_12)
        layout.addWidget(self.boton_buscar_2)
        
        combo_widget = QWidget()
        combo_layout = QHBoxLayout(combo_widget)
        combo_layout.setContentsMargins(0, 0, 0, 0)
        
        self.l_listado_2 = QLabel()
        self.l_listado_2.setObjectName(u"l_listado_2")
        self.l_listado_2.setFont(self.font_12)
        combo_layout.addWidget(self.l_listado_2)
        
        self.combo_listado_2 = QComboBox()
        self.combo_listado_2.setObjectName(u"combo_listado_2")
        self.combo_listado_2.setFont(self.font_12)
        combo_layout.addWidget(self.combo_listado_2, stretch=1)
        
        layout.addWidget(combo_widget)

    def _setup_tabla_productos(self):
        """Tabla de productos con modelo y configuración de columnas"""
        self.tabla_productos_2 = QTableView()
        self.tabla_productos_2.setObjectName(u"tabla_productos_2")
        self.tabla_productos_2.setMinimumHeight(300)
        
        # Crear modelo para la tabla
        self.model_productos = QStandardItemModel(0, 6)
        self.model_productos.setHorizontalHeaderLabels([
            '#', 
            'Código', 
            'Descripción', 
            'Cantidad', 
            'Precio Unitario', 
            'Importe'
        ])
        
        # Establecer el modelo
        self.tabla_productos_2.setModel(self.model_productos)
        
        # Configurar el header horizontal
        header = self.tabla_productos_2.horizontalHeader()
        
        # Configurar anchos de columnas
        # Columna 0: # (número de línea) - ancho fijo pequeño
        header.setSectionResizeMode(0, QHeaderView.ResizeMode.Fixed)
        self.tabla_productos_2.setColumnWidth(0, 50)
        
        # Columna 1: Código - ancho fijo mediano
        header.setSectionResizeMode(1, QHeaderView.ResizeMode.Fixed)
        self.tabla_productos_2.setColumnWidth(1, 120)
        
        # Columna 2: Descripción - se expande para ocupar espacio disponible
        header.setSectionResizeMode(2, QHeaderView.ResizeMode.Stretch)
        
        # Columna 3: Cantidad - ancho fijo pequeño
        header.setSectionResizeMode(3, QHeaderView.ResizeMode.Fixed)
        self.tabla_productos_2.setColumnWidth(3, 80)
        
        # Columna 4: Precio Unitario - ancho fijo mediano
        header.setSectionResizeMode(4, QHeaderView.ResizeMode.Fixed)
        self.tabla_productos_2.setColumnWidth(4, 120)
        
        # Columna 5: Importe - ancho fijo mediano
        header.setSectionResizeMode(5, QHeaderView.ResizeMode.Fixed)
        self.tabla_productos_2.setColumnWidth(5, 120)
        
        # Configuraciones adicionales de la tabla
        self.tabla_productos_2.setSelectionBehavior(QTableView.SelectionBehavior.SelectRows)
        self.tabla_productos_2.setSelectionMode(QTableView.SelectionMode.SingleSelection)
        self.tabla_productos_2.setAlternatingRowColors(True)
        self.tabla_productos_2.verticalHeader().setVisible(False)
        
        # Configurar altura de filas
        self.tabla_productos_2.verticalHeader().setDefaultSectionSize(30)

    def _setup_botones_tabla(self):
        """Botones de acción para la tabla"""
        self.botones_tabla_frame_2 = QFrame()
        self.botones_tabla_frame_2.setObjectName(u"botones_tabla_frame_2")
        self.botones_tabla_frame_2.setFrameShape(QFrame.Shape.StyledPanel)
        self.botones_tabla_frame_2.setFrameShadow(QFrame.Shadow.Raised)
        self.botones_tabla_frame_2.setMinimumHeight(45)
        self.botones_tabla_frame_2.setMaximumHeight(50)
        
        layout = QHBoxLayout(self.botones_tabla_frame_2)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(10)
        
        self.boton_quitar_2 = QPushButton()
        self.boton_quitar_2.setObjectName(u"boton_quitar_2")
        self.boton_quitar_2.setFont(self.font_12)
        layout.addWidget(self.boton_quitar_2)
        
        self.boton_descuento_2 = QPushButton()
        self.boton_descuento_2.setObjectName(u"boton_descuento_2")
        self.boton_descuento_2.setFont(self.font_12)
        layout.addWidget(self.boton_descuento_2)
        
        self.boton_recargo_2 = QPushButton()
        self.boton_recargo_2.setObjectName(u"boton_recargo_2")
        self.boton_recargo_2.setFont(self.font_12)
        layout.addWidget(self.boton_recargo_2)
        
        layout.addStretch()
        
        self.boton_cambiar_cantidad_2 = QPushButton()
        self.boton_cambiar_cantidad_2.setObjectName(u"boton_cambiar_cantidad_2")
        self.boton_cambiar_cantidad_2.setFont(self.font_12)
        layout.addWidget(self.boton_cambiar_cantidad_2)
        
        self.boton_cambiar_precio_2 = QPushButton()
        self.boton_cambiar_precio_2.setObjectName(u"boton_cambiar_precio_2")
        self.boton_cambiar_precio_2.setFont(self.font_12)
        layout.addWidget(self.boton_cambiar_precio_2)

    def _setup_comprobante_frame(self):
        """Frame de datos del comprobante"""
        self.comprobante_frame_2 = QFrame(self.page_open_2)
        self.comprobante_frame_2.setObjectName(u"comprobante_frame_2")
        self.comprobante_frame_2.setGeometry(QRect(0, 490, 911, 141))
        self.comprobante_frame_2.setFrameShape(QFrame.Shape.StyledPanel)
        self.comprobante_frame_2.setFrameShadow(QFrame.Shadow.Raised)
        
        # Título
        self.l_titulo_comprobante_3 = QLabel(self.comprobante_frame_2)
        self.l_titulo_comprobante_3.setObjectName(u"l_titulo_comprobante_3")
        self.l_titulo_comprobante_3.setGeometry(QRect(8, 0, 171, 31))
        self.l_titulo_comprobante_3.setFont(self.font_12)
        
        # Datos del comprobante
        self._setup_datos_comprobante_frame()
        
        # Observaciones
        self._setup_observaciones_frame()

    def _setup_datos_comprobante_frame(self):
        """Frame con fecha, tipo y número de comprobante"""
        self.datos_comprobante_frame_2 = QFrame()
        self.datos_comprobante_frame_2.setObjectName(u"datos_comprobante_frame_2")
        self.datos_comprobante_frame_2.setFrameShape(QFrame.Shape.StyledPanel)
        self.datos_comprobante_frame_2.setFrameShadow(QFrame.Shadow.Raised)
        
        layout = QHBoxLayout(self.datos_comprobante_frame_2)
        layout.setContentsMargins(5, 5, 5, 5)
        layout.setSpacing(10)
        
        # Fecha
        self.l_fecha_comprobante_2 = QLabel()
        self.l_fecha_comprobante_2.setObjectName(u"l_fecha_comprobante_2")
        self.l_fecha_comprobante_2.setFont(self.font_10)
        layout.addWidget(self.l_fecha_comprobante_2)
        
        self.fecha_comprobante_2 = QDateEdit()
        self.fecha_comprobante_2.setObjectName(u"fecha_comprobante_2")
        # Configurar el DateEdit correctamente
        self.fecha_comprobante_2.setCalendarPopup(True)  # Habilitar calendario desplegable
        self.fecha_comprobante_2.setDate(QDate.currentDate())  # Fecha actual por defecto
        self.fecha_comprobante_2.setDisplayFormat("dd/MM/yyyy")  # Formato de fecha
        self.fecha_comprobante_2.setButtonSymbols(QDateEdit.ButtonSymbols.PlusMinus)
        #calendario personalizado
        calendar = QCalendarWidget()
        calendar.setGridVisible(True)              # opcional, muestra cuadrícula
        calendar.setMinimumSize(400, 300)         # ancho y alto mínimo
        self.fecha_comprobante_2.setCalendarWidget(calendar)


        layout.addWidget(self.fecha_comprobante_2)
        
        # Tipo
        self.l_tipo_comprobante_2 = QLabel()
        self.l_tipo_comprobante_2.setObjectName(u"l_tipo_comprobante_2")
        self.l_tipo_comprobante_2.setFont(self.font_10)
        layout.addWidget(self.l_tipo_comprobante_2)
        
        self.combo_tipo_comprobante_2 = QComboBox()
        self.combo_tipo_comprobante_2.setObjectName(u"combo_tipo_comprobante_2")
        layout.addWidget(self.combo_tipo_comprobante_2)
        
        # Número
        self.l_nro_comprobante_2 = QLabel()
        self.l_nro_comprobante_2.setObjectName(u"l_nro_comprobante_2")
        self.l_nro_comprobante_2.setFont(self.font_10)
        layout.addWidget(self.l_nro_comprobante_2)
        
        layout.addStretch()

    def _setup_observaciones_frame(self):
        """Frame de observaciones"""
        self.observaciones_frame_2 = QFrame()
        self.observaciones_frame_2.setObjectName(u"observaciones_frame_2")
        self.observaciones_frame_2.setFrameShape(QFrame.Shape.StyledPanel)
        self.observaciones_frame_2.setFrameShadow(QFrame.Shadow.Raised)
        self.observaciones_frame_2.setMinimumHeight(80)
        
        layout = QHBoxLayout(self.observaciones_frame_2)
        layout.setContentsMargins(5, 5, 5, 5)
        
        self.l_observaciones_2 = QLabel()
        self.l_observaciones_2.setObjectName(u"l_observaciones_2")
        self.l_observaciones_2.setFont(self.font_10)
        self.l_observaciones_2.setAlignment(Qt.AlignmentFlag.AlignTop)
        layout.addWidget(self.l_observaciones_2)
        
        self.text_observaciones_2 = QTextEdit()
        self.text_observaciones_2.setObjectName(u"text_observaciones_2")
        layout.addWidget(self.text_observaciones_2, stretch=1)

    def _setup_cliente_frame(self):
        """Frame de datos del cliente"""
        self.cliente_frame_2 = QFrame(self.page_open_2)
        self.cliente_frame_2.setObjectName(u"cliente_frame_2")
        self.cliente_frame_2.setGeometry(QRect(0, 640, 911, 151))
        self.cliente_frame_2.setFrameShape(QFrame.Shape.StyledPanel)
        self.cliente_frame_2.setFrameShadow(QFrame.Shadow.Raised)
        
        # Título
        self.l_titulo_comprobante_4 = QLabel(self.cliente_frame_2)
        self.l_titulo_comprobante_4.setObjectName(u"l_titulo_comprobante_4")
        self.l_titulo_comprobante_4.setGeometry(QRect(10, 0, 171, 31))
        self.l_titulo_comprobante_4.setFont(self.font_12)
        
        # Grid layout con datos del cliente
        self._setup_form_cliente()

    def _setup_form_cliente(self):
        """Formulario de datos del cliente"""
        self.gridLayoutWidget_2 = QWidget()
        self.gridLayoutWidget_2.setObjectName(u"gridLayoutWidget_2")
        
        self.layout_form_cliente_2 = QGridLayout(self.gridLayoutWidget_2)
        self.layout_form_cliente_2.setObjectName(u"layout_form_cliente_2")
        self.layout_form_cliente_2.setContentsMargins(0, 0, 0, 0)
        self.layout_form_cliente_2.setSpacing(10)
        
        # Fila 0: Teléfono y Nombre
        self.l_telefono_2 = QLabel()
        self.l_telefono_2.setObjectName(u"l_telefono_2")
        self.l_telefono_2.setFont(self.font_10)
        self.layout_form_cliente_2.addWidget(self.l_telefono_2, 0, 0, 1, 1)
        
        self.telefono_2 = QLineEdit()
        self.telefono_2.setObjectName(u"telefono_2")
        self.layout_form_cliente_2.addWidget(self.telefono_2, 0, 1, 1, 1)
        
        self.l_nombre_cliente_2 = QLabel()
        self.l_nombre_cliente_2.setObjectName(u"l_nombre_cliente_2")
        self.l_nombre_cliente_2.setFont(self.font_10)
        self.layout_form_cliente_2.addWidget(self.l_nombre_cliente_2, 0, 2, 1, 1)
        
        self.nombre_cliente_2 = QLineEdit()
        self.nombre_cliente_2.setObjectName(u"nombre_cliente_2")
        self.layout_form_cliente_2.addWidget(self.nombre_cliente_2, 0, 3, 1, 1)
        
        # Fila 1: Condición IVA y Domicilio
        self.l_condicion_iva_2 = QLabel()
        self.l_condicion_iva_2.setObjectName(u"l_condicion_iva_2")
        self.l_condicion_iva_2.setFont(self.font_10)
        self.layout_form_cliente_2.addWidget(self.l_condicion_iva_2, 1, 0, 1, 1)
        
        self.condicion_iva_2 = QLineEdit()
        self.condicion_iva_2.setObjectName(u"condicion_iva_2")
        self.layout_form_cliente_2.addWidget(self.condicion_iva_2, 1, 1, 1, 1)
        
        self.l_domicilio_2 = QLabel()
        self.l_domicilio_2.setObjectName(u"l_domicilio_2")
        self.l_domicilio_2.setFont(self.font_10)
        self.layout_form_cliente_2.addWidget(self.l_domicilio_2, 1, 2, 1, 1)
        
        self.domicilio_cliente_2 = QLineEdit()
        self.domicilio_cliente_2.setObjectName(u"domicilio_cliente_2")
        self.layout_form_cliente_2.addWidget(self.domicilio_cliente_2, 1, 3, 1, 1)
        
        # Fila 2: Botón cambiar cliente y Localidad
        self.pushButton_2 = QPushButton()
        self.pushButton_2.setObjectName(u"pushButton_2")
        self.pushButton_2.setFont(self.font_12)
        self.layout_form_cliente_2.addWidget(self.pushButton_2, 2, 1, 1, 1)
        
        self.l_localidad_2 = QLabel()
        self.l_localidad_2.setObjectName(u"l_localidad_2")
        self.l_localidad_2.setFont(self.font_10)
        self.layout_form_cliente_2.addWidget(self.l_localidad_2, 2, 2, 1, 1)
        
        self.localidad_cliente_2 = QLineEdit()
        self.localidad_cliente_2.setObjectName(u"localidad_cliente_2")
        self.layout_form_cliente_2.addWidget(self.localidad_cliente_2, 2, 3, 1, 1)

    def _setup_page_close(self):
        """Configurar página de caja cerrada"""
        self.page_close_2 = QWidget()
        self.page_close_2.setObjectName(u"page_close_2")
        
        self.l_caja_cerrada_2 = QLabel(self.page_close_2)
        self.l_caja_cerrada_2.setObjectName(u"l_caja_cerrada_2")
        self.l_caja_cerrada_2.setGeometry(QRect(530, 360, 151, 51))
        self.l_caja_cerrada_2.setFont(self.font_20)
        
        self.page_conteiner.addWidget(self.page_close_2)

    def _setup_datos_caja(self):
        """Configurar widget de datos de caja (footer)"""
        self.datos_caja = QWidget(self.scrollAreaWidget)
        self.datos_caja.setObjectName(u"datos_caja")
        self.datos_caja.setMinimumHeight(40)
        self.datos_caja.setMaximumHeight(45)
        
        layout = QHBoxLayout(self.datos_caja)
        layout.setContentsMargins(10, 5, 10, 5)
        layout.setSpacing(10)
        
        self.l_caja_2 = QLabel()
        self.l_caja_2.setObjectName(u"l_caja_2")
        self.l_caja_2.setFont(self.font_14)
        layout.addWidget(self.l_caja_2)
        
        self.caja_selected_2 = QLineEdit()
        self.caja_selected_2.setObjectName(u"caja_selected_2")
        self.caja_selected_2.setMaximumWidth(60)
        layout.addWidget(self.caja_selected_2)
        
        self.l_cajero_2 = QLabel()
        self.l_cajero_2.setObjectName(u"l_cajero_2")
        self.l_cajero_2.setFont(self.font_14)
        layout.addWidget(self.l_cajero_2)
        
        self.cajero_selected_2 = QLineEdit()
        self.cajero_selected_2.setObjectName(u"cajero_selected_2")
        self.cajero_selected_2.setMaximumWidth(200)
        layout.addWidget(self.cajero_selected_2)
        
        layout.addStretch()
        
        self.v_principal_layout.addWidget(self.datos_caja)

    def retranslateUi(self, MainWindow):
        """Traducir y establecer textos de la UI"""
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"Form", None))
        
        # Textos del panel de totales
        self.l_subtotal_2.setText(QCoreApplication.translate("MainWindow", u"Subtotal", None))
        self.l_subtotal_result_2.setText(QCoreApplication.translate("MainWindow", u"0.00", None))
        self.l_descuento_recargo_2.setText(QCoreApplication.translate("MainWindow", u"Descuento/Recargo", None))
        self.l_des_rec_result_2.setText(QCoreApplication.translate("MainWindow", u"0.00", None))
        self.l_total_2.setText(QCoreApplication.translate("MainWindow", u"TOTAL", None))
        
        # Botones principales
        self.boton_cobrar_2.setText(QCoreApplication.translate("MainWindow", u"COBRAR", None))
        self.boton_nueva_venta_2.setText(QCoreApplication.translate("MainWindow", u"Nueva venta", None))
        self.boton_ver_precio_2.setText(QCoreApplication.translate("MainWindow", u"Ver precio", None))
        
        # Departamentos
        self.l_departamento_2.setText(QCoreApplication.translate("MainWindow", u"SELECCIONAR DEPARTAMENTO", None))
        
        # Logo
        self.label_3.setText(QCoreApplication.translate("MainWindow", u"Nombre tienda", None))
        self.label_4.setText(QCoreApplication.translate("MainWindow", u"LOGO", None))
        
        # Sector productos
        self.l_lector_codigo_2.setText(QCoreApplication.translate("MainWindow", u"Codigo de barras", None))
        self.l_cantidad_2.setText(QCoreApplication.translate("MainWindow", u"Cantidad", None))
        self.boton_buscar_2.setText(QCoreApplication.translate("MainWindow", u"Buscar producto por nombre", None))
        self.l_listado_2.setText(QCoreApplication.translate("MainWindow", u"Listado", None))
        
        # Botones de tabla
        self.boton_quitar_2.setText(QCoreApplication.translate("MainWindow", u"Quitar", None))
        self.boton_descuento_2.setText(QCoreApplication.translate("MainWindow", u"Descuento", None))
        self.boton_recargo_2.setText(QCoreApplication.translate("MainWindow", u"Recargo", None))
        self.boton_cambiar_precio_2.setText(QCoreApplication.translate("MainWindow", u"Cambiar Precio", None))
        self.boton_cambiar_cantidad_2.setText(QCoreApplication.translate("MainWindow", u"Cambiar cantidad", None))
        
        # Comprobante
        self.l_titulo_comprobante_3.setText(QCoreApplication.translate("MainWindow", u"Datos del comprobante", None))
        self.l_fecha_comprobante_2.setText(QCoreApplication.translate("MainWindow", u"Fecha", None))
        self.l_tipo_comprobante_2.setText(QCoreApplication.translate("MainWindow", u"Tipo", None))
        self.l_nro_comprobante_2.setText(QCoreApplication.translate("MainWindow", u"Nro", None))
        self.l_observaciones_2.setText(QCoreApplication.translate("MainWindow", u"Observaciones", None))
        
        # Cliente
        self.l_titulo_comprobante_4.setText(QCoreApplication.translate("MainWindow", u"Datos del cliente", None))
        self.l_condicion_iva_2.setText(QCoreApplication.translate("MainWindow", u"Condicion IVA", None))
        self.l_domicilio_2.setText(QCoreApplication.translate("MainWindow", u"Domicilio", None))
        self.l_localidad_2.setText(QCoreApplication.translate("MainWindow", u"Localidad", None))
        self.l_nombre_cliente_2.setText(QCoreApplication.translate("MainWindow", u"Sr/a", None))
        self.l_telefono_2.setText(QCoreApplication.translate("MainWindow", u"Telefono", None))
        self.pushButton_2.setText(QCoreApplication.translate("MainWindow", u"Cambiar cliente", None))
        
        # Caja cerrada
        self.l_caja_cerrada_2.setText(QCoreApplication.translate("MainWindow", u"caja cerrada", None))
        
        # Datos caja
        self.l_caja_2.setText(QCoreApplication.translate("MainWindow", u"Caja", None))
        self.l_cajero_2.setText(QCoreApplication.translate("MainWindow", u"Cajero", None))
    
    # ========== MÉTODOS AUXILIARES PARA LA TABLA ==========
    
    def agregar_producto_tabla(self, codigo, descripcion, cantidad, precio_unitario):
        """
        Agregar un producto a la tabla
        
        Args:
            codigo (str): Código del producto
            descripcion (str): Descripción del producto
            cantidad (int/float): Cantidad
            precio_unitario (float): Precio unitario
        """
        row_count = self.model_productos.rowCount()
        importe = float(cantidad) * float(precio_unitario)
        
        # Crear items para cada columna
        item_numero = QStandardItem(str(row_count + 1))
        item_numero.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
        
        item_codigo = QStandardItem(str(codigo))
        item_codigo.setTextAlignment(Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter)
        
        item_descripcion = QStandardItem(str(descripcion))
        item_descripcion.setTextAlignment(Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter)
        
        item_cantidad = QStandardItem(str(cantidad))
        item_cantidad.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
        
        item_precio = QStandardItem(f"${precio_unitario:,.2f}")
        item_precio.setTextAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)
        
        item_importe = QStandardItem(f"${importe:,.2f}")
        item_importe.setTextAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)
        
        # Agregar fila
        self.model_productos.appendRow([
            item_numero,
            item_codigo,
            item_descripcion,
            item_cantidad,
            item_precio,
            item_importe
        ])
        
        # Actualizar numeración de todas las filas
        self._actualizar_numeracion_tabla()
    
    def quitar_producto_tabla(self, row_index):
        """
        Quitar un producto de la tabla
        
        Args:
            row_index (int): Índice de la fila a eliminar
        """
        if 0 <= row_index < self.model_productos.rowCount():
            self.model_productos.removeRow(row_index)
            self._actualizar_numeracion_tabla()
    
    def quitar_producto_seleccionado(self):
        """Quitar el producto seleccionado en la tabla"""
        indexes = self.tabla_productos_2.selectedIndexes()
        if indexes:
            row = indexes[0].row()
            self.quitar_producto_tabla(row)
    
    def limpiar_tabla(self):
        """Limpiar todos los productos de la tabla"""
        self.model_productos.removeRows(0, self.model_productos.rowCount())
    
    def obtener_producto_seleccionado(self):
        """
        Obtener datos del producto seleccionado
        
        Returns:
            dict: Diccionario con los datos del producto o None si no hay selección
        """
        indexes = self.tabla_productos_2.selectedIndexes()
        if not indexes:
            return None
        
        row = indexes[0].row()
        return {
            'numero': self.model_productos.item(row, 0).text(),
            'codigo': self.model_productos.item(row, 1).text(),
            'descripcion': self.model_productos.item(row, 2).text(),
            'cantidad': self.model_productos.item(row, 3).text(),
            'precio_unitario': self.model_productos.item(row, 4).text(),
            'importe': self.model_productos.item(row, 5).text()
        }
    
    def modificar_cantidad_seleccionado(self, nueva_cantidad):
        """
        Modificar la cantidad del producto seleccionado
        
        Args:
            nueva_cantidad (int/float): Nueva cantidad
        """
        indexes = self.tabla_productos_2.selectedIndexes()
        if not indexes:
            return
        
        row = indexes[0].row()
        precio_texto = self.model_productos.item(row, 4).text()
        precio_unitario = float(precio_texto)
        importe = float(nueva_cantidad) * precio_unitario
        
        # Actualizar cantidad
        item_cantidad = QStandardItem(str(nueva_cantidad))
        item_cantidad.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
        self.model_productos.setItem(row, 3, item_cantidad)
        
        # Actualizar importe
        item_importe = QStandardItem(f"${importe:,.2f}")
        item_importe.setTextAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)
        self.model_productos.setItem(row, 5, item_importe)
    
    def modificar_precio_seleccionado(self, nuevo_precio):
        """
        Modificar el precio unitario del producto seleccionado
        
        Args:
            nuevo_precio (float): Nuevo precio unitario
        """
        indexes = self.tabla_productos_2.selectedIndexes()
        if not indexes:
            return
        
        row = indexes[0].row()
        cantidad_texto = self.model_productos.item(row, 3).text()
        cantidad = float(cantidad_texto)
        importe = cantidad * float(nuevo_precio)
        
        # Actualizar precio
        item_precio = QStandardItem(f"${nuevo_precio:,.2f}")
        item_precio.setTextAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)
        self.model_productos.setItem(row, 4, item_precio)
        
        # Actualizar importe
        item_importe = QStandardItem(f"${importe:,.2f}")
        item_importe.setTextAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)
        self.model_productos.setItem(row, 5, item_importe)
    
    def obtener_total_tabla(self):
        """
        Calcular el total de todos los productos en la tabla
        
        Returns:
            float: Total de la tabla
        """
        total = 0.0
        for row in range(self.model_productos.rowCount()):
            importe_texto = self.model_productos.item(row, 5).text()
            importe = float(importe_texto)
            total += importe
        return total
    
    def _actualizar_numeracion_tabla(self):
        """Actualizar la numeración de todas las filas (método privado)"""
        for row in range(self.model_productos.rowCount()):
            item = QStandardItem(str(row + 1))
            item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
            self.model_productos.setItem(row, 0, item)