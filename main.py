import sys
import os
from PyQt5.QtWidgets import QApplication
from main_ui import MainWindow

def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()

"""
Структура проекта:
1. Точка входа - main.py, файл который запускает весь проект
2. Файл со всеми функциями - backwork.py, хранит в себе все нужные для проекта функции !Следует разделить на более мелкие файлы по назначению функций: воспроизведение музыки, плейлисты, порядок воспроизведения и т.д
3. Файл с дизайном всего UI - design.py
4. Файл со всеми подключениями и функциями связанными с UI - main_ui.py

 pyuic5 .assets/DesignFiles/design.ui -o design_changes.py -x


"""