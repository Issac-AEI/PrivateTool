# main.py

# 导入布局文件
from ui.mainWindow import Win as MainWin

# 导入窗口控制器
from ui.controller.controller import Controller as MainUIController


app = MainWin(MainUIController())


if __name__ == "__main__":
    try:
        print("启动应用程序...")
        app.mainloop()
    except Exception as e:
        print(f"运行应用程序时出错: {e}")