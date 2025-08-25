from pytkUI.widgets import *
from pytkUI.boot_utils import get_color
class MyExtTabs(ExtTabs):
    def __init__(self, master=None, **kw):
        super().__init__(master, **kw)
        self.disabled_tabs = []  # 存储被禁用的标签页索引
        self.current_tab = 0  # 当前选中的标签页

    def show_tab(self, index: int):
        """显示指定索引的标签页"""
        if not self.nav or index < 0 or index >= len(self.nav.nav_items):
            return

        # 检查标签页是否被禁用
        if index in self.disabled_tabs:
            return

        # 保存当前选中的标签页索引
        self.current_tab = index

        # 重置所有标签页样式
        self.__reset_all_tabs_style()

        # 设置选中标签页样式
        menu_item = self.nav.nav_items[index]
        self.nav.selected_menu = menu_item.nav_menu
        menu_item.nav_menu.configure(bootstyle=self.nav.selected_color)
        menu_item.icon.configure(background=get_color(self.nav.selected_color))
        menu_item.label.configure(background=get_color(self.nav.selected_color),
                                  foreground=get_color(self.nav.selected_font_color or ""))

        # 触发选中事件
        self.on_selected(menu_item.tab_item)

    def disable_tab(self, index: int):
        if 0 <= index < len(self.nav.nav_items):
            if index not in self.disabled_tabs:
                self.disabled_tabs.append(index)
        """禁用指定索引的标签页"""
        # if 0 <= index < len(self.nav.nav_items):
        #     if index not in self.disabled_tabs:
        #         self.disabled_tabs.append(index)
        #
        #     # 将标签页文本和图标变灰
        #     menu_item = self.nav.nav_items[index]
        #     menu_item.nav_menu.configure(bootstyle="secondary")
        #     menu_item.label.configure(foreground="#999999")
        #
        #     # 如果禁用的是当前选中的标签页，切换到第一个可用标签页
        #     if index == self.current_tab:
        #         for i in range(len(self.nav.nav_items)):
        #             if i not in self.disabled_tabs:
        #                 self.show_tab(i)
        #                 break

    def enable_tab(self, index: int):
        if index in self.disabled_tabs:
            self.disabled_tabs.remove(index)
        """启用指定索引的标签页"""
        # if index in self.disabled_tabs:
        #     self.disabled_tabs.remove(index)
        #
        #     # 恢复标签页默认样式
        #     menu_item = self.nav.nav_items[index]
        #     menu_item.nav_menu.configure(bootstyle="default")
        #     menu_item.label.configure(foreground="")
        #
        #     # 重新应用当前选中的标签页样式
        #     self.__reset_all_tabs_style()
        #
        #     # 如果当前没有选中的标签页，选中这个刚启用的标签页
        #     if self.current_tab in self.disabled_tabs:
        #         self.show_tab(index)

    def __reset_all_tabs_style(self):
        pass
        """重置所有标签页样式"""
        # for i, item in enumerate(self.nav.nav_items):
        #     if i in self.disabled_tabs:
        #         item.nav_menu.configure(bootstyle="secondary")
        #         item.label.configure(foreground="#999999")
        #     else:
        #         item.nav_menu.configure(bootstyle="default")
        #         item.icon.configure(background="")
        #         item.label.configure(background="", foreground="")

        # 恢复当前选中标签页的样式
        # if hasattr(self, 'current_tab') and self.current_tab not in self.disabled_tabs:
        #     menu_item = self.nav.nav_items[self.current_tab]
        #     menu_item.nav_menu.configure(bootstyle=self.nav.selected_color)
        #     menu_item.icon.configure(background=get_color(self.nav.selected_color))
        #     menu_item.label.configure(background=get_color(self.nav.selected_color),
        #                               foreground=get_color(self.nav.selected_font_color or ""))