"""
本代码由[Tkinter布局助手]生成
官网:https://www.pytk.net
QQ交流群:905019785
在线反馈:https://support.qq.com/product/618914
"""

import random
from tkinter import *
from tkinter.ttk import *
from ttkbootstrap import *
from pytkUI.widgets import *
from ui.controller.ext_tabs_controller import MyExtTabs
from ui.tab_frames.tab_dc_content import ConnectDUTTab
class WinGUI(Window):
    def __init__(self):
        super().__init__(themename="cosmo", hdpi=False)
        self.__win()
        self.ext_tabs_mainWindow = self.__ext_tabs_mainWindow(self)
        self.tab_frames = [
            self.ext_tabs_mainWindow_0,
            self.ext_tabs_mainWindow_1,
            self.ext_tabs_mainWindow_2,
            self.ext_tabs_mainWindow_3,
            self.ext_tabs_mainWindow_4,
            self.ext_tabs_mainWindow_5
        ]
    def __win(self):
        self.title("Smart Flasher")
        # 设置窗口大小、居中
        width = 700
        height = 500
        screenwidth = self.winfo_screenwidth()
        screenheight = self.winfo_screenheight()
        geometry = '%dx%d+%d+%d' % (width, height, (screenwidth - width) / 2, (screenheight - height) / 2)
        self.geometry(geometry)
        
        self.minsize(width=width, height=height)
        
    def scrollbar_autohide(self,vbar, hbar, widget):
        """自动隐藏滚动条"""
        def show():
            if vbar: vbar.lift(widget)
            if hbar: hbar.lift(widget)
        def hide():
            if vbar: vbar.lower(widget)
            if hbar: hbar.lower(widget)
        hide()
        widget.bind("<Enter>", lambda e: show())
        if vbar: vbar.bind("<Enter>", lambda e: show())
        if vbar: vbar.bind("<Leave>", lambda e: hide())
        if hbar: hbar.bind("<Enter>", lambda e: show())
        if hbar: hbar.bind("<Leave>", lambda e: hide())
        widget.bind("<Leave>", lambda e: hide())
    
    def v_scrollbar(self,vbar, widget, x, y, w, h, pw, ph):
        widget.configure(yscrollcommand=vbar.set)
        vbar.config(command=widget.yview)
        vbar.place(relx=(w + x) / pw, rely=y / ph, relheight=h / ph, anchor='ne')
    def h_scrollbar(self,hbar, widget, x, y, w, h, pw, ph):
        widget.configure(xscrollcommand=hbar.set)
        hbar.config(command=widget.xview)
        hbar.place(relx=x / pw, rely=(y + h) / ph, relwidth=w / pw, anchor='sw')
    def create_bar(self,master, widget,is_vbar,is_hbar, x, y, w, h, pw, ph):
        vbar, hbar = None, None
        if is_vbar:
            vbar = Scrollbar(master)
            self.v_scrollbar(vbar, widget, x, y, w, h, pw, ph)
        if is_hbar:
            hbar = Scrollbar(master, orient="horizontal")
            self.h_scrollbar(hbar, widget, x, y, w, h, pw, ph)
        self.scrollbar_autohide(vbar, hbar, widget)
    def new_style(self,widget):
        ctl = widget.cget('style')
        ctl = "".join(random.sample('0123456789',5)) + "." + ctl
        widget.configure(style=ctl)
        return ctl
    def __tk_frame_mainWindow_0(self,parent):
        frame = Frame(parent)
        return frame
    def __tk_frame_mainWindow_1(self,parent):
        frame = Frame(parent)
        return frame
    def __tk_frame_mainWindow_2(self,parent):
        frame = Frame(parent)
        return frame
    def __tk_frame_mainWindow_3(self,parent):
        frame = Frame(parent)
        return frame
    def __tk_frame_mainWindow_4(self,parent):
        frame = Frame(parent)
        return frame
    def __tk_frame_mainWindow_5(self,parent):
        frame = Frame(parent)
        return frame
    def __ext_tabs_mainWindow(self,parent):
        frame = MyExtTabs(parent)
        self.ext_tabs_mainWindow_0 = self.__tk_frame_mainWindow_0(frame)
        self.ext_tabs_mainWindow_1 = self.__tk_frame_mainWindow_1(frame)
        self.ext_tabs_mainWindow_2 = self.__tk_frame_mainWindow_2(frame)
        self.ext_tabs_mainWindow_3 = self.__tk_frame_mainWindow_3(frame)
        self.ext_tabs_mainWindow_4 = self.__tk_frame_mainWindow_4(frame)
        self.ext_tabs_mainWindow_5 = self.__tk_frame_mainWindow_5(frame)
        tabs = [
            TabItem("1-circle", "Connect DUT",  self.ext_tabs_mainWindow_0),
            TabItem("2-circle", "Upload Images",  self.ext_tabs_mainWindow_1),
            TabItem("3-circle", "Start TFTP",  self.ext_tabs_mainWindow_2),
            TabItem("5-circle", "Start TFTP Client",  self.ext_tabs_mainWindow_3),
            TabItem("6-circle", "Flashing",  self.ext_tabs_mainWindow_4),
            TabItem("6-circle", "RTFD",  self.ext_tabs_mainWindow_5),
        ]
        frame.init(tabs=tabs)
        frame.place(relx=0.0000, rely=0.0000, relwidth=1.0000, relheight=0.9960)
        return frame
    # def __ext_icon_mainWindow_search(self,parent):
    #     icon = Icon(parent,icon_name="search", size=68, color="#000000")# ui/controller/ext_tabs_controller.py
    #     icon.place(relx=0.4529, rely=0.1606, relwidth=0.1086, relheight=0.1526)
    #     return icon
    # def __tk_progressbar_mainWindow(self,parent):
    #     progressbar = Progressbar(parent, orient=HORIZONTAL,bootstyle="info")
    #     progressbar.place(relx=0.1643, rely=0.3715, relwidth=0.6729, relheight=0.0602)
    #     return progressbar
    # def __tk_label_mainWindow_result(self,parent):
    #     label = Label(parent,anchor="center",style='TLabel')
    #     label.place(relx=0.1629, rely=0.6104, relwidth=0.6757, relheight=0.1265)
    #     return label
    # def __tk_label_mainWindow_title(self,parent):
    #     label = Label(parent,text="Connect The DUT Via ETH",anchor="center", bootstyle="default")
    #     label.place(relx=0.1871, rely=0.0100, relwidth=0.5743, relheight=0.0602)
    #     return label
    # def __ext_icon_mainWindow_check(self,parent):
    #     icon = Icon(parent,icon_name='check-circle',size=68,color="#2DF51B")
    #     icon.place(relx=0.4529, rely=0.1606, relwidth=0.1086, relheight=0.1526)
    #     return icon
    # def __tk_label_mainWindow_scan_res(self,parent):
    #     label = Label(parent,anchor="center")
    #     label.place(relx=0.3614, rely=0.4839, relwidth=0.2771, relheight=0.0602)
    #     return label
    # def __tk_label_mainWindow_scan_result_show (self,parent):
    #     label = Label(parent,text="Interface Name: XXX IP Address:XXX.XXX.XXX",anchor="center", bootstyle="default")
    #     label.place(relx=0.1657, rely=0.7369, relwidth=0.6657, relheight=0.0602)
    #     return label
    #
    # # def __tk_label_mainWindow_suc(self,parent):
    # #     label = Label(parent,text="Done!",anchor="center", bootstyle="success")
    # #     label.place(relx=0.3614, rely=0.4839, relwidth=0.2771, relheight=0.0602)
    # #     return label
    # def __tk_button_restartOrReset(self,parent):
    #     btn = Button(parent, text="", takefocus=False,bootstyle="default")
    #     btn.place(relx=0.4214, rely=0.8173, relwidth=0.1671, relheight=0.0763)
    #     return btn
class Win(WinGUI):
    def __init__(self, controller):
        self.ctl = controller
        super().__init__()
        self.__event_bind()
        self.config(menu=self.create_menu())
        self.ctl.init(self)  # 先初始化控制器
        self.__style_config()

    def create_menu(self):
        menu = Menu(self,tearoff=False)
        menu.add_cascade(label="About Me",menu=self.menu_mdieirux(menu))
        return menu
    def menu_mdieirux(self,parent):
        menu = Menu(parent,tearoff=False)
        menu.add_command(label="isun@acitiontec.com",command=None)
        return menu
    def __event_bind(self):
        pass

    def __style_config(self):
        sty = Style()
        # 恢复字体配置
        sty.configure('TLabel', font=("微软雅黑", -15, "bold"))

        # 为标签页中的组件配置样式
        if hasattr(self, 'tab1') and self.tab1:
            tab1 = self.tab1
            sty.configure(self.new_style(tab1.components["label_result"]), font=("微软雅黑", -14, "bold"))
            sty.configure(self.new_style(tab1.components["label_title"]), font=("微软雅黑", -20, "bold"))
            sty.configure(self.new_style(tab1.components["label_scan_res"]), font=("微软雅黑", -15, "bold"))
            sty.configure(self.new_style(tab1.components["button_restartOrReset"]), font=("微软雅黑", -15, "bold"))
            sty.configure(self.new_style(tab1.components["label_scan_result_show"]), font=("微软雅黑", -11))

        pass

