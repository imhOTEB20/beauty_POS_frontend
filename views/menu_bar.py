from PySide6.QtWidgets import (QApplication, QFormLayout, QHBoxLayout, QLabel,
    QLineEdit, QMainWindow, QMenu, QMenuBar, QDialog,
    QSizePolicy, QStackedWidget, QStatusBar, QVBoxLayout,
    QWidget)

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)

from PySide6.QtGui import (QAction, QBrush, QColor, QConicalGradient,
    QCursor, QFont, QFontDatabase, QGradient,
    QIcon, QImage, QKeySequence, QLinearGradient,
    QPainter, QPalette, QPixmap, QRadialGradient,
    QTransform)

from views.abrir_caja_dialog import ConfigDialog

class MenuBar(QMenuBar):
    def __init__(self, parent):
        super().__init__(parent)
        self.setObjectName(u"menubar")
        # ELIMINADO: setGeometry - ahora es responsive
        # self.setGeometry(QRect(0, 0, 1261, 33))
        self.setDefaultUp(False)
        
        # Configurar política de tamaño para que sea responsive
        self.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        
        self.__config_widget()

    def __config_widget(self):
        self.__config_menu_archivo()
        self.__config_menu_articulo()
        self.__config_menu_ventas()
        self.__config_menu_compras()
        self.__config_menu_cliente()
        self.__config_menu_proveedores()
        self.__config_menu_listados()
        self.__config_menu_informes()
        self.__config_menu_herramientas()
        self.__config_menu_caja()
        self.__config_menu_ayuda()

    def __config_menu_archivo(self):
        menu_archivo = QMenu(self)
        menu_archivo.setObjectName(u"menuArchivo")
        #Acciones para menu archivo
        action_crear_copia_de_seguridad = QAction(self.parent())
        action_crear_copia_de_seguridad.setObjectName(u"actionCrear_copia_de_seguridad")
        configuracion_de_impresion = QAction(self.parent())
        configuracion_de_impresion.setObjectName(u"configuracion_de_impresion")
        action_cerrar_Sesion = QAction(self.parent())
        action_cerrar_Sesion.setObjectName(u"actionCerrar_Sesion")
        action_salir = QAction(self.parent())
        action_salir.setObjectName(u"actionSalir")

        self.addAction(menu_archivo.menuAction())
        menu_archivo.addAction(action_crear_copia_de_seguridad)
        menu_archivo.addAction(configuracion_de_impresion)
        menu_archivo.addSeparator()
        menu_archivo.addAction(action_cerrar_Sesion)
        menu_archivo.addAction(action_salir)

        #Configuracion de traduccion ui
        configuracion_de_impresion.setText(QCoreApplication.translate("MainWindow", u"Configuracion de impresion", None))
        action_crear_copia_de_seguridad.setText(QCoreApplication.translate("MainWindow", u"Crear copia de seguridad", None))
        action_cerrar_Sesion.setText(QCoreApplication.translate("MainWindow", u"Cerrar Sesion", None))
        action_salir.setText(QCoreApplication.translate("MainWindow", u"Salir", None))
        menu_archivo.setTitle(QCoreApplication.translate("MainWindow", u"Archivo", None))

    def __config_menu_articulo(self):
        menu_articulo = QMenu(self)
        menu_articulo.setObjectName(u"menuArt_culo")
        #Acciones para menu Articulo
        action_administrador_de_articulos = QAction(self.parent())
        action_administrador_de_articulos.setObjectName(u"actionAdministrador_de_articulos")
        action_administrador_de_rubros = QAction(self.parent())
        action_administrador_de_rubros.setObjectName(u"actionAdministrador_de_rubros")
        action_reposicion_rapida_de_stock = QAction(self.parent())
        action_reposicion_rapida_de_stock.setObjectName(u"actionReposicion_rapida_de_stock")
        action_actualizacion_masiva_de_precios = QAction(self.parent())
        action_actualizacion_masiva_de_precios.setObjectName(u"actionActualizacion_masiva_de_precios")

        self.addAction(menu_articulo.menuAction())
        menu_articulo.addAction(action_administrador_de_rubros)
        menu_articulo.addAction(action_administrador_de_articulos)
        menu_articulo.addAction(action_reposicion_rapida_de_stock)
        menu_articulo.addAction(action_actualizacion_masiva_de_precios)
        #Configuracion de traducion ui
        action_administrador_de_articulos.setText(QCoreApplication.translate("MainWindow", u"Administrador de articulos", None))
        action_administrador_de_rubros.setText(QCoreApplication.translate("MainWindow", u"Administrador de rubros", None))
        action_reposicion_rapida_de_stock.setText(QCoreApplication.translate("MainWindow", u"Reposicion rapida de stock", None))
        action_actualizacion_masiva_de_precios.setText(QCoreApplication.translate("MainWindow", u"Actualizacion masiva de precios", None))
        menu_articulo.setTitle(QCoreApplication.translate("MainWindow", u"Art\u00edculo", None))

    def __config_menu_ventas(self):
        menu_ventas = QMenu(self)
        menu_ventas.setObjectName(u"menuVentas")
        #Acciones para menu Ventas
        action_administrador_de_ventas = QAction(self.parent())
        action_administrador_de_ventas.setObjectName(u"actionAdministrador_de_ventas")
        action_notas_de_credito = QAction(self.parent())
        action_notas_de_credito.setObjectName(u"actionNotas_de_credito")
        action_presupuesto = QAction(self.parent())
        action_presupuesto.setObjectName(u"actionPresupuesto")

        self.addAction(menu_ventas.menuAction())
        menu_ventas.addAction(action_administrador_de_ventas)
        menu_ventas.addAction(action_notas_de_credito)
        menu_ventas.addAction(action_presupuesto)
        #Configuracion de traducion ui
        action_administrador_de_ventas.setText(QCoreApplication.translate("MainWindow", u"Administrador de ventas", None))
        action_notas_de_credito.setText(QCoreApplication.translate("MainWindow", u"Notas de credito", None))
        action_presupuesto.setText(QCoreApplication.translate("MainWindow", u"Presupuesto", None))
        menu_ventas.setTitle(QCoreApplication.translate("MainWindow", u"Ventas", None))

    def __config_menu_compras(self):
        menu_compras = QMenu(self)
        menu_compras.setObjectName(u"menuCompras")
        #Acciones para menu Compras
        action_administrador_de_compras = QAction(self.parent())
        action_administrador_de_compras.setObjectName(u"actionAdministrador_de_compras")

        self.addAction(menu_compras.menuAction())
        menu_compras.addAction(action_administrador_de_compras)
        #Configuracion de traducion ui
        action_administrador_de_compras.setText(QCoreApplication.translate("MainWindow", u"Administrador de compras", None))
        menu_compras.setTitle(QCoreApplication.translate("MainWindow", u"Compras", None))

    def __config_menu_cliente(self):
        menu_clientes = QMenu(self)
        menu_clientes.setObjectName(u"menuClientes")
        #Acciones de menu Clientes
        action_administrador_de_clientes = QAction(self.parent())
        action_administrador_de_clientes.setObjectName(u"actionAdministrador_de_clientes")
        action_cuentras_corrientes_de_clientes = QAction(self.parent())
        action_cuentras_corrientes_de_clientes.setObjectName(u"actionCuentras_corrientes_de_clientes")
        action_resumen_de_cuentas_corrientes = QAction(self.parent())
        action_resumen_de_cuentas_corrientes.setObjectName(u"actionResumen_de_cuentas_corrientes")
        
        self.addAction(menu_clientes.menuAction())        
        menu_clientes.addAction(action_administrador_de_clientes)
        menu_clientes.addSeparator()
        menu_clientes.addAction(action_cuentras_corrientes_de_clientes)
        menu_clientes.addAction(action_resumen_de_cuentas_corrientes)
        #Configuracion de traducion ui
        action_administrador_de_clientes.setText(QCoreApplication.translate("MainWindow", u"Administrador de clientes", None))
        action_cuentras_corrientes_de_clientes.setText(QCoreApplication.translate("MainWindow", u"Cuentras corrientes de clientes", None))
        action_resumen_de_cuentas_corrientes.setText(QCoreApplication.translate("MainWindow", u"Resumen de cuentas corrientes", None))
        menu_clientes.setTitle(QCoreApplication.translate("MainWindow", u"Clientes", None))

    def __config_menu_proveedores(self):
        menu_proveedores = QMenu(self)
        menu_proveedores.setObjectName(u"menuProveedores")
        #Acciones de menu Proveedores
        action_administrador_de_proveedores = QAction(self.parent())
        action_administrador_de_proveedores.setObjectName(u"actionAdministrador_de_proveedores")
        action_cuentas_corrientes_de_proveedores = QAction(self.parent())
        action_cuentas_corrientes_de_proveedores.setObjectName(u"actionCuentas_corrientes_de_proveedores")
        
        self.addAction(menu_proveedores.menuAction())
        menu_proveedores.addAction(action_administrador_de_proveedores)
        menu_proveedores.addAction(action_cuentas_corrientes_de_proveedores)
        #Configuracion de traducion ui
        action_administrador_de_proveedores.setText(QCoreApplication.translate("MainWindow", u"Administrador de proveedores", None))
        action_cuentas_corrientes_de_proveedores.setText(QCoreApplication.translate("MainWindow", u"Cuentas corrientes de proveedores", None))
        menu_proveedores.setTitle(QCoreApplication.translate("MainWindow", u"Proveedores", None))

    def __config_menu_listados(self):
        menu_listados = QMenu(self)
        menu_listados.setObjectName(u"menuListados")
        #Acciones menu Listado
        action_lista_de_precios = QAction(self.parent())
        action_lista_de_precios.setObjectName(u"actionLista_de_precios")
        action_listado_de_reposicion = QAction(self.parent())
        action_listado_de_reposicion.setObjectName(u"actionListado_de_reposicion")
        action_stock_valorizado = QAction(self.parent())
        action_stock_valorizado.setObjectName(u"actionStock_valorizado")
        
        self.addAction(menu_listados.menuAction())
        menu_listados.addAction(action_lista_de_precios)
        menu_listados.addAction(action_listado_de_reposicion)
        menu_listados.addAction(action_stock_valorizado)
        #Configuracion de traducion ui
        action_lista_de_precios.setText(QCoreApplication.translate("MainWindow", u"Lista de precios", None))
        action_listado_de_reposicion.setText(QCoreApplication.translate("MainWindow", u"Listado de reposicion", None))
        action_stock_valorizado.setText(QCoreApplication.translate("MainWindow", u"Stock valorizado", None))
        menu_listados.setTitle(QCoreApplication.translate("MainWindow", u"Listados", None))

    def __config_menu_informes(self):
        menu_informes = QMenu(self)
        menu_informes.setObjectName(u"menuInformes")
        #Listado de menu Informes
        action_ventas_por_fecha = QAction(self.parent())
        action_ventas_por_fecha.setObjectName(u"actionVentas_por_fecha")
        action_ventas_con_detalles_por_fecha = QAction(self.parent())
        action_ventas_con_detalles_por_fecha.setObjectName(u"actionVentas_con_detalles_por_fecha")
        action_ventas_por_rubro = QAction(self.parent())
        action_ventas_por_rubro.setObjectName(u"actionVentas_por_rubro")
        action_ventas_por_articulo = QAction(self.parent())
        action_ventas_por_articulo.setObjectName(u"actionVentas_por_articulo")
        action_ventas_por_medio_de_pago = QAction(self.parent())
        action_ventas_por_medio_de_pago.setObjectName(u"actionVentas_por_medio_de_pago")
        
        self.addAction(menu_informes.menuAction())
        menu_informes.addAction(action_ventas_por_fecha)
        menu_informes.addAction(action_ventas_con_detalles_por_fecha)
        menu_informes.addAction(action_ventas_por_rubro)
        menu_informes.addAction(action_ventas_por_articulo)
        menu_informes.addAction(action_ventas_por_medio_de_pago)
        #Configuracion de traducion ui
        action_ventas_por_fecha.setText(QCoreApplication.translate("MainWindow", u"Ventas por fecha", None))
        action_ventas_con_detalles_por_fecha.setText(QCoreApplication.translate("MainWindow", u"Ventas con detalle por fecha", None))
        action_ventas_por_rubro.setText(QCoreApplication.translate("MainWindow", u"Ventas por rubro", None))
        action_ventas_por_articulo.setText(QCoreApplication.translate("MainWindow", u"Ventas por articulo", None))
        action_ventas_por_medio_de_pago.setText(QCoreApplication.translate("MainWindow", u"Ventas por medio de pago", None))
        menu_informes.setTitle(QCoreApplication.translate("MainWindow", u"Informes", None))

    def __config_menu_herramientas(self):
        menu_herramientas = QMenu(self)
        menu_herramientas.setObjectName(u"menuHerramientas")
        #Acciones de menu Herramientas
        action_generar_etiquetas_por_fecha = QAction(self.parent())
        action_generar_etiquetas_por_fecha.setObjectName(u"actionGenerar_etiquetas_por_fecha")
        action_generar_etiquetas_por_codigo = QAction(self.parent())
        action_generar_etiquetas_por_codigo.setObjectName(u"actionGenerar_etiquetas_por_codigo")
        action_generar_codigo_de_barras = QAction(self.parent())
        action_generar_codigo_de_barras.setObjectName(u"actionGenerar_codigo_de_barras")

        self.addAction(menu_herramientas.menuAction())
        menu_herramientas.addAction(action_generar_etiquetas_por_fecha)
        menu_herramientas.addAction(action_generar_etiquetas_por_codigo)
        menu_herramientas.addAction(action_generar_codigo_de_barras)
        #Configuracion de traducion ui
        action_generar_etiquetas_por_fecha.setText(QCoreApplication.translate("MainWindow", u"Generar etiquetas por fecha", None))
        action_generar_etiquetas_por_codigo.setText(QCoreApplication.translate("MainWindow", u"Generar etiquetas por codigo", None))
        action_generar_codigo_de_barras.setText(QCoreApplication.translate("MainWindow", u"Generar codigo de barras", None))
        menu_herramientas.setTitle(QCoreApplication.translate("MainWindow", u"Herramientas", None))

    def __config_menu_caja(self):
        menu_caja = QMenu(self)
        menu_caja.setObjectName(u"menuCaja")
        #Acciones de menu Caja
        action_nuevo_ingreso = QAction(self.parent())
        action_nuevo_ingreso.setObjectName(u"actionNuevo_ingreso")
        action_nuevo_egreso = QAction(self.parent())
        action_nuevo_egreso.setObjectName(u"actionNuevo_egreso")
        action_movimiento_de_caja = QAction(self.parent())
        action_movimiento_de_caja.setObjectName(u"actionMovimiento_de_caja")
        action_abrir_caja = QAction(self.parent())
        action_abrir_caja.setObjectName(u"actionAbrir_caja")
        action_abrir_caja.triggered.connect(self.abri_caja_dialog)
        action_cerrar_caja = QAction(self.parent())
        action_cerrar_caja.setObjectName(u"actionCerrar_caja")
        
        self.addAction(menu_caja.menuAction())
        menu_caja.addAction(action_nuevo_ingreso)
        menu_caja.addAction(action_nuevo_egreso)
        menu_caja.addSeparator()
        menu_caja.addAction(action_movimiento_de_caja)
        menu_caja.addSeparator()
        menu_caja.addAction(action_abrir_caja)
        menu_caja.addAction(action_cerrar_caja)
        #Configuracion de traducion ui
        action_nuevo_ingreso.setText(QCoreApplication.translate("MainWindow", u"Nuevo ingreso", None))
        action_nuevo_egreso.setText(QCoreApplication.translate("MainWindow", u"Nuevo egreso", None))
        action_movimiento_de_caja.setText(QCoreApplication.translate("MainWindow", u"Movimientos de caja", None))
        action_abrir_caja.setText(QCoreApplication.translate("MainWindow", u"Abrir caja", None))
        action_cerrar_caja.setText(QCoreApplication.translate("MainWindow", u"Cerrar caja", None))
        menu_caja.setTitle(QCoreApplication.translate("MainWindow", u"Caja", None))

    def __config_menu_ayuda(self):
        menu_ayuda = QMenu(self)
        menu_ayuda.setObjectName(u"menuAyuda")
        #Acciones de menu Ayuda
        self.action_acerca_de = QAction(self.parent())
        self.action_acerca_de.setObjectName(u"actionacerca_de")
        
        self.addAction(menu_ayuda.menuAction())
        menu_ayuda.addAction(self.action_acerca_de)
        #Configuracion de traducion ui
        self.action_acerca_de.setText(QCoreApplication.translate("MainWindow", u"acerca de", None))
        menu_ayuda.setTitle(QCoreApplication.translate("MainWindow", u"Ayuda", None))

    def abri_caja_dialog(self):
        dialogo = ConfigDialog(self)
        dialogo.exec()