from ui.tab_frames.tab_base import TabBase
from pytkUI.widgets import *
from tkinter import *
from tkinter.ttk import *
from ttkbootstrap import *
from pytkUI.widgets import *

class ConnectDUTTab(TabBase):

    def init_components(self):
        self.components["icon_search"] = self.__ext_icon_mainWindow_search()
        self.components["progressbar"] = self.__tk_progressbar_mainWindow()
        self.components["label_result"] = self.__tk_label_mainWindow_result()
        self.components["label_title"] = self.__tk_label_mainWindow_title()
        self.components["icon_check"] = self.__ext_icon_mainWindow_check()
        self.components["label_scan_res"] = self.__tk_label_mainWindow_scan_res()
        self.components["label_scan_result_show"] = self.__tk_label_mainWindow_scan_result_show()
        self.components['button_restartOrReset'] = self.__tk_button_restartOrReset()

        if self.controller:
            self.components["button_restartOrReset"].bind('<Button-1>', self.controller._handle_button_restartOrReset)

    def __ext_icon_mainWindow_search(self):
        icon = Icon(self.parent, icon_name="search", size=68, color="#000000")
        icon.place(relx=0.4529, rely=0.1606, relwidth=0.1086, relheight=0.1526)
        return icon

    def __tk_progressbar_mainWindow(self):
        progressbar = Progressbar(self.parent, orient=HORIZONTAL,bootstyle="info")
        progressbar.place(relx=0.1643, rely=0.3715, relwidth=0.6729, relheight=0.0602)
        return progressbar

    def __tk_label_mainWindow_result(self):
        label = Label(self.parent,anchor="center",style='TLabel')
        label.place(relx=0.1629, rely=0.6104, relwidth=0.6757, relheight=0.1265)
        return label

    def __tk_label_mainWindow_title(self):
        label = Label(self.parent,text="Connect The DUT Via ETH",anchor="center", bootstyle="default")
        label.place(relx=0.1871, rely=0.0100, relwidth=0.5743, relheight=0.0602)
        return label

    def __ext_icon_mainWindow_check(self):
        icon = Icon(self.parent, icon_name='check-circle', size=68, color="#2DF51B")
        icon.place(relx=0.4529, rely=0.1606, relwidth=0.1086, relheight=0.1526)
        return icon

    def __tk_label_mainWindow_scan_res(self):
        label = Label(self.parent,anchor="center")
        label.place(relx=0.3614, rely=0.4839, relwidth=0.2771, relheight=0.0602)
        return label

    def __tk_label_mainWindow_scan_result_show (self):
        label = Label(self.parent,text="Interface Name: XXX IP Address:XXX.XXX.XXX",anchor="center", bootstyle="default")
        label.place(relx=0.1657, rely=0.7369, relwidth=0.6657, relheight=0.0602)
        return label

    def __tk_button_restartOrReset(self):
        btn = Button(self.parent, text="", takefocus=False, bootstyle="default")
        btn.place(relx=0.4214, rely=0.8173, relwidth=0.1671, relheight=0.0763)
        return btn