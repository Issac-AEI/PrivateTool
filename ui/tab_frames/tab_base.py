from tkinter import *
from tkinter.ttk import *
from ttkbootstrap import *

class TabBase:

    def __init__(self, parent_frame, controller=None):
        """
        Base class for tab frames in the application.
        :param parent_frame:
        :param controller:
        """

        self.parent = parent_frame
        self.controller = controller
        self.components = {}
        self.init_components()

    def init_components(self):
        """
        Initialize UI components for the tab.
        :return:
        """
        pass

    def get_component(self, name):
        """
        Get a component by its name.
        :param name: Name of the component.
        :return: Component instance or None if not found.
        """
        return self.components.get(name)