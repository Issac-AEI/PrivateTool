import sys
import time

from core.network import get_connected_physical_wired_interface, set_static_ip
from ui.mainWindow import WinGUI
from loguru import logger
from tkinter import messagebox
from pytkUI.widgets import *

interfaces = None

class Controller:
    ui: WinGUI

    def __init__(self):
        self.icon_components = {}

    def init(self, ui):
        """初始化控制器"""
        self.ui = ui

        # 创建第一个标签页内容
        from ui.tab_frames.tab_dc_content import ConnectDUTTab
        tab1 = ConnectDUTTab(self.ui.tab_frames[0], controller=self)
        self.ui.tab1 = tab1

        # 图标组件
        self.icon_components = {
            'search': tab1.components["icon_search"],
            'check': tab1.components["icon_check"]
        }

        # UI初始设置
        self.ui.ext_tabs_mainWindow.nav.configure(width=200)
        tab1.components["progressbar"].configure(bootstyle="info-striped", mode='determinate', maximum=100)
        tab1.components["label_scan_res"].configure(text="Scanning···", bootstyle='info')
        tab1.components["progressbar"].start()

        self.set_icon_visibility('search', visible=True)
        tab1.components["button_restartOrReset"].configure(state='disabled', text='Waiting')
        tab1.components["label_scan_result_show"].configure(text="")

        # 禁用除第一个外的所有标签页
        for i in range(1, len(self.ui.tab_frames)):
            self.ui.ext_tabs_mainWindow.disable_tab(i)

        # 初始化扫描
        self.ui.after(5000, self.update_interface_scan_res)

    # 实现缺失的方法
    def get_interfaces(self):
        """获取网络接口信息"""
        try:
            interfaces = get_connected_physical_wired_interface()
            logger.info(f"找到网络接口: {interfaces}")
            return interfaces
        except Exception as e:
            logger.error(f"获取网络接口失败: {str(e)}")
            return []

    def check_ip_253(self):
        """检查IP是否已配置为1.253"""
        global interfaces
        if not interfaces:
            return False

        for iface in interfaces:
            ip_list = iface.get('IP')
            if ip_list and isinstance(ip_list, list) and '192.168.1.253' in ip_list:
                return True
        return False


    def set_icon_visibility(self, target_icon: str, visible: bool):
        """控制图标显示/隐藏"""
        for icon_widget in self.icon_components.values():
            icon_widget.place_forget()

        if visible and target_icon in self.icon_components:
            target_widget = self.icon_components[target_icon]
            target_widget.place(relx=0.4529, rely=0.1606, relwidth=0.1086, relheight=0.1526)

    def update_interface_scan_res(self):
        global interfaces
        interfaces = self.get_interfaces()
        tab1 = self.ui.tab1

        tab1.components["progressbar"].stop()
        tab1.components["progressbar"].configure(value=100)
        tab1.components["label_scan_res"].configure(text="Done!", bootstyle='success')

        if interfaces:
            self.__handle_interface_found()
        else:
            self.__handle_interface_not_found()

    def __handle_interface_found(self):
        global interfaces
        tab1 = self.ui.tab1

        tab1.components["label_result"].configure(text=f"找到{len(interfaces)}个接口", bootstyle='success inverse')
        #tab1.components["label_scan_result_show"].configure(text=f"接口名称: {interfaces[0].get('ConnectionName')} IP地址: {interfaces[0].get('IP')}")
        tab1.components["label_scan_res"].configure(text="Done!", bootstyle='success')
        self.set_icon_visibility('search', visible=False)
        self.set_icon_visibility('check', visible=True)

        if len(interfaces) > 1:
            messagebox.showerror('警告', '检测到多个网络接口，请选择指定接口！')
            return sys.exit(0)

        tab1.components["button_restartOrReset"].configure(state='normal', text='Set IP')

    def __handle_interface_not_found(self):
        tab1 = self.ui.tab1

        tab1.components["label_result"].configure(text="没有找到网络接口", bootstyle='danger inverse')
        self.set_icon_visibility('search', visible=False)
        self.set_icon_visibility('check', visible=True)
        tab1.components["button_restartOrReset"].configure(state='normal', text='Restart')

    def _handle_button_restartOrReset(self, event):
        global interfaces
        tab1 = self.ui.tab1

        # 检查IP是否已为1.253
        res = self.check_ip_253()
        if res:
            messagebox.askyesno("提示", f"当前{interfaces[0].get('ConnectionName')},地址已被配置为1.253，无需重置,点击确认继续")
            self.ui.ext_tabs_mainWindow.enable_tab(1)
            self.ui.ext_tabs_mainWindow.show_tab(1)
            return

        btn_text = tab1.components["button_restartOrReset"].cget('text')

        if btn_text == "Set IP":
            result = messagebox.askokcancel('确认',
                f'检测到\n{interfaces[0]["ConnectionName"]} -- {interfaces[0]["IP"]}\n是否重置IP地址？')
            if not result:
                return

            if not interfaces or not isinstance(interfaces, list) or not interfaces[0].get('ConnectionName'):
                logger.error("未找到有效的网络接口或接口名称")
                messagebox.showerror("错误", "未找到有效的网络接口或接口名称")
                return

            res = set_static_ip(iface_name=interfaces[0]['ConnectionName'])
            if not res.get('success'):
                logger.error(f"设置IP地址失败: {res.get('message')}")
                messagebox.showerror("错误", f"设置IP地址失败: {res.get('message')}")
            else:
                logger.info(f"设置IP地址成功: {res.get('message')}")
                messagebox.showinfo("成功", f"设置IP地址成功: {res.get('message')}")
                self.update_interface_scan_res()
                self.ui.ext_tabs_mainWindow.enable_tab(1)

        elif btn_text == "Restart":
            tab1.components["label_result"].configure(text='', bootstyle='default')
            tab1.components["progressbar"].configure(value=0)
            tab1.components["progressbar"].start()
            tab1.components["label_scan_res"].configure(text="Scanning···", bootstyle='info')
            self.set_icon_visibility('search', visible=True)
            self.ui.after(5000, self.update_interface_scan_res)