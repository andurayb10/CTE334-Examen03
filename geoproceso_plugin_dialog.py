# -*- coding: utf-8 -*-
import os
 
from qgis.PyQt import uic
from qgis.PyQt import QtWidgets
 
FORM_CLASS, _ = uic.loadUiType(os.path.join(
    os.path.dirname(__file__), 'geoproceso_plugin_dialog_base.ui'))
 
 
class GeoprocesoPluginDialog(QtWidgets.QDialog, FORM_CLASS):
    def __init__(self, parent=None):
        """Constructor."""
        super(GeoprocesoPluginDialog, self).__init__(parent)
        self.setupUi(self)