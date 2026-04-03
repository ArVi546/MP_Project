from PyQt5 import QtWidgets
from PyQt5.QtGui import *
from PyQt5.QtCore import *

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):

        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(753, 620)
        MainWindow.setMinimumSize(QSize(753, 620))
        MainWindow.setMaximumSize(QSize(753, 620))

        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")
        self.TrackImage = QtWidgets.QLabel(self.centralwidget)
        self.TrackImage.setGeometry(QRect(110, 130, 191, 192))
        self.TrackImage.setObjectName("TrackImage")

        self.PauseButton = QtWidgets.QPushButton(self.centralwidget)
        self.PauseButton.setGeometry(QRect(180, 400, 51, 51))
        self.PauseButton.setText("")
        self.PauseButton.setObjectName("PauseButton")
        self.PauseButton.setIconSize(QSize(75, 75))
        self.PauseButton.setFlat(True)
        self.PauseButton.setStyleSheet("""
                QPushButton {
                    border: none;
                    margin: 0;
                    padding: 0;
                    outline: 0;
                }
                QPushButton:focus {
                    border: none;
                    outline: 0;
                }
                QPushButton:pressed {
                    border: none;
                    outline: 0;
                }""")

        self.NextTrackButton = QtWidgets.QPushButton(self.centralwidget)
        self.NextTrackButton.setGeometry(QRect(250, 400, 51, 51))
        self.NextTrackButton.setText("")
        self.NextTrackButton.setObjectName("NextTrackButton")
        self.NextTrackButton.setIcon(QIcon(".assets/Icons/next_button.png"))
        self.NextTrackButton.setIconSize(QSize(50, 50))
        self.NextTrackButton.setFlat(True)
        self.NextTrackButton.setStyleSheet("""
                        QPushButton {
                            border: none;
                            margin: 0;
                            padding: 0;
                            outline: 0;
                        }
                        QPushButton:focus {
                            border: none;
                            outline: 0;
                        }
                        QPushButton:pressed {
                            border: none;
                            outline: 0;
                        }""")

        self.PreviousTrackButton = QtWidgets.QPushButton(self.centralwidget)
        self.PreviousTrackButton.setGeometry(QRect(110, 400, 51, 51))
        self.PreviousTrackButton.setText("")
        self.PreviousTrackButton.setObjectName("PreviousTrackButton")
        self.PreviousTrackButton.setIcon(QIcon(".assets/Icons/previous_button.png"))
        self.PreviousTrackButton.setIconSize(QSize(50, 50))
        self.PreviousTrackButton.setFlat(True)
        self.PreviousTrackButton.setStyleSheet("""
                                QPushButton {
                                    border: none;
                                    margin: 0;
                                    padding: 0;
                                    outline: 0;
                                }
                                QPushButton:focus {
                                    border: none;
                                    outline: 0;
                                }
                                QPushButton:pressed {
                                    border: none;
                                    outline: 0;
                                }""")

        self.VolumeSlider = QtWidgets.QSlider(self.centralwidget)
        self.VolumeSlider.setStyleSheet("""
                    QSlider::groove:vertical{  
                        width: 15px;
                        margin: 0px;
                        border-radius: 5px;
                        background: #7d7d7d;
                    }
                    QSlider::handle:vertical{
                        image: url(.assets/Icons/trackslider.png);
                        height: 35px;
                        width: 35px;
                        margin: -10px 0; 
                    }
                    QSlider::sub-page:qlineargradient {
                        background: #9e9e9e;
                        border-radius: 5px;
                    }
                                    """)

        self.VolumeSlider.setGeometry(QRect(360, 390, 31, 71))
        self.VolumeSlider.setOrientation(Qt.Vertical)
        self.VolumeSlider.setObjectName("VolumeSlider")
        self.VolumeSlider.setMaximum(100)
        self.VolumeSlider.setMinimum(0)
        self.VolumeSlider.setPageStep(1)
        self.VolumeSlider.setProperty("value", 100)

        self.LoopButton = QtWidgets.QPushButton(self.centralwidget)
        self.LoopButton.setGeometry(QRect(60, 410, 40, 40))
        self.LoopButton.setText("")
        self.LoopButton.setObjectName("LoopButton")
        self.LoopButton.setStyleSheet("""
                                QPushButton {
                                    border: none;
                                    margin: 0;
                                    padding: 0;
                                    outline: 0;
                                }
                                QPushButton:focus {
                                    border: none;
                                    outline: 0;
                                }
                                QPushButton:pressed {
                                    border: none;
                                    outline: 0;
                                }""")
        self.LoopButton.setText("")
        self.LoopButton.setIcon(QIcon(".assets/Icons/playing_type_icon0.png"))
        self.LoopButton.setIconSize(QSize(35, 35))

        self.AddTrackButton = QtWidgets.QPushButton(self.centralwidget)
        self.AddTrackButton.setGeometry(QRect(430, 520, 140, 51))
        self.AddTrackButton.setText("AddTrack")
        self.AddTrackButton.setObjectName("AddTrackButton")

        self.AddPlaylistButton = QtWidgets.QPushButton(self.centralwidget)
        self.AddPlaylistButton.setGeometry(QRect(590, 520, 140, 51))
        self.AddPlaylistButton.setText("AddPlaylist")
        self.AddPlaylistButton.setObjectName("AddPlaylistButton")

        self.TrackSlider = QtWidgets.QSlider(self.centralwidget)
        self.TrackSlider.setGeometry(QRect(30, 470, 361, 22))
        self.TrackSlider.setOrientation(Qt.Horizontal)
        self.TrackSlider.setObjectName("TrackSlider")
        self.TrackSlider.setMinimum(0)
        self.TrackSlider.setMaximum(100)
        self.TrackSlider.setStyleSheet("""
                    QSlider::groove:horizontal {  
                        height: 10px;
                        margin: 0px;
                        border-radius: 5px;
                        background: #9e9e9e;
                    }
                    QSlider::handle:horizontal {
                        image: url(.assets/Icons/trackslider.png);
                        width: 17px;
                        margin: -5px 0; 
                        border-radius: 8px;
                    }
                    QSlider::sub-page:qlineargradient {
                        background: #7d7d7d;
                        border-radius: 5px;
                    }
                        """)

        self.VolumeImage = QtWidgets.QLabel(self.centralwidget)
        pixmap = QPixmap(".assets/Icons/volume.png")
        pixmap = pixmap.scaled(55, 55)
        self.VolumeImage.setPixmap(pixmap)
        self.VolumeImage.setGeometry(QRect(305, 397, 55, 55))
        self.VolumeImage.setObjectName("VolumeImage")

        self.tabWidget = QtWidgets.QTabWidget(self.centralwidget)
        self.tabWidget.setGeometry(QRect(430, 10, 301, 491))
        self.tabWidget.setObjectName("tabWidget")
        self.tab = QtWidgets.QWidget()
        self.tab.setObjectName("tab")

        self.scrollArea = QtWidgets.QScrollArea(self.tab)
        self.scrollArea.setGeometry(QRect(-1, -1, 301, 471))
        self.scrollArea.setWidgetResizable(True)
        self.scrollArea.setObjectName("scrollArea")

        self.scrollAreaWidgetContents = QtWidgets.QWidget()
        self.scrollAreaWidgetContents.setGeometry(QRect(0, 0, 299, 469))
        self.scrollAreaWidgetContents.setObjectName("scrollAreaWidgetContents")
        self.scrollAreaWidgetContents.setContentsMargins(0, 0, 0, 0)

        self.scrollAreaLayout = QtWidgets.QVBoxLayout(self.scrollAreaWidgetContents)
        self.scrollAreaLayout.setSpacing(5)

        self.scrollArea.setWidget(self.scrollAreaWidgetContents)
        self.tabWidget.addTab(self.tab, "")

        self.tab2 = QtWidgets.QWidget()
        self.tab2.setObjectName("tab2")

        self.scrollArea2 = QtWidgets.QScrollArea(self.tab2)
        self.scrollArea2.setGeometry(QRect(-1, -1, 301, 471))
        self.scrollArea2.setWidgetResizable(True)
        self.scrollArea2.setObjectName("scrollArea2")

        self.scrollAreaWidgetContents2 = QtWidgets.QWidget()
        self.scrollAreaWidgetContents2.setGeometry(QRect(0, 0, 299, 469))
        self.scrollAreaWidgetContents2.setObjectName("scrollAreaWidgetContents")
        self.scrollAreaWidgetContents2.setContentsMargins(0, 0, 0, 0)

        self.scrollAreaLayout2 = QtWidgets.QVBoxLayout(self.scrollAreaWidgetContents2)
        self.scrollAreaLayout2.setSpacing(5)

        self.scrollArea2.setWidget(self.scrollAreaWidgetContents2)
        self.tabWidget.addTab(self.tab2, "")

        self.PlayingTrackActorNameText = QtWidgets.QLabel(self.centralwidget)
        self.PlayingTrackActorNameText.setGeometry(QRect(110, 360, 191, 21))
        font = QFont()
        font.setPointSize(10)
        self.PlayingTrackActorNameText.setFont(font)
        self.PlayingTrackActorNameText.setAlignment(Qt.AlignCenter)
        self.PlayingTrackActorNameText.setObjectName("PlayingTrackActorNameText")

        self.PlayingTrackNameText = QtWidgets.QLabel(self.centralwidget)
        self.PlayingTrackNameText.setGeometry(QRect(30, 330, 350, 21))
        font = QFont()
        font.setPointSize(12)
        self.PlayingTrackNameText.setFont(font)
        self.PlayingTrackNameText.setAlignment(Qt.AlignCenter)
        self.PlayingTrackNameText.setObjectName("PlayingTrackNameText")

        MainWindow.setCentralWidget(self.centralwidget)
        self.PlaylistForm = QtWidgets.QDockWidget(self.centralwidget)
        self.PlaylistForm.setGeometry(QRect(90, 39, 571, 511))
        self.PlaylistForm.setAutoFillBackground(True)
        self.PlaylistForm.setObjectName("PlaylistForm")
        self.PlaylistForm.setStyleSheet("""
                                            QDockWidget > QWidget
                                            {
                                                border: 1px solid black;
                                            }
                                                """)
        self.PlaylistForm_Content = QtWidgets.QWidget()
        self.PlaylistForm_Content.setObjectName("PlaylistForm_Content")
        self.PlaylistForm_ScrollArea = QtWidgets.QScrollArea(self.PlaylistForm_Content)
        self.PlaylistForm_ScrollArea.setGeometry(QRect(40, 160, 491, 251))
        self.PlaylistForm_ScrollArea.setWidgetResizable(True)
        self.PlaylistForm_ScrollArea.setObjectName("PlaylistForm_ScrollArea")
        self.PlaylistForm_ScrollAreaContent = QtWidgets.QWidget()
        self.PlaylistForm_ScrollAreaContent.setGeometry(QRect(0, 0, 489, 249))
        self.PlaylistForm_ScrollAreaContent.setObjectName("PlaylistForm_ScrollAreaContent")
        self.PlaylistForm_ScrollAreaLayout = QtWidgets.QVBoxLayout(self.PlaylistForm_ScrollAreaContent)
        self.PlaylistForm_ScrollAreaLayout.setSpacing(5)
        self.PlaylistForm_ScrollArea.setWidget(self.PlaylistForm_ScrollAreaContent)
        self.ImageButton = QtWidgets.QPushButton(self.PlaylistForm_Content)
        self.ImageButton.setGeometry(QRect(40, 50, 75, 81))
        self.ImageButton.setText("")
        self.ImageButton.setObjectName("ImageButton")
        self.lineEdit = QtWidgets.QLineEdit(self.PlaylistForm_Content)
        self.lineEdit.setGeometry(QRect(140, 50, 391, 31))
        self.lineEdit.setObjectName("lineEdit")
        self.PlaylistNameLabel = QtWidgets.QLabel(self.PlaylistForm_Content)
        self.PlaylistNameLabel.setGeometry(QRect(40, 30, 81, 16))
        self.PlaylistNameLabel.setObjectName("PlaylistNameLabel")
        self.PlaylistImageLabel = QtWidgets.QLabel(self.PlaylistForm_Content)
        self.PlaylistImageLabel.setGeometry(QRect(140, 30, 281, 16))
        self.PlaylistImageLabel.setObjectName("PlaylistImageLabel")
        self.PlaylistImageLabel.setText("Playlist Image:")
        self.PlaylistNameLabel.setText("Playlist Name:")
        self.CreatePlaylistButton = QtWidgets.QPushButton(self.PlaylistForm_Content)
        self.CreatePlaylistButton.setGeometry(QRect(390, 422, 131, 41))
        self.CreatePlaylistButton.setObjectName("CreatePlaylistButton")
        self.PlaylistForm.setWidget(self.PlaylistForm_Content)
        self.tabWidget.setCurrentIndex(0)
        self.AddingTrackForm = QtWidgets.QDockWidget(self.centralwidget)
        self.AddingTrackForm.setGeometry(QRect(100, 150, 571, 231))
        self.AddingTrackForm.setAutoFillBackground(True)
        self.AddingTrackForm.setObjectName("AddingTrackForm")
        self.AddingTrackForm.setStyleSheet("""
                                            QDockWidget > QWidget
                                            {
                                                border: 1px solid black;
                                            }
                                                """)
        self.dockWidgetContents_6 = QtWidgets.QWidget()
        self.dockWidgetContents_6.setObjectName("dockWidgetContents_6")
        self.AddTrackButton_2 = QtWidgets.QPushButton(self.dockWidgetContents_6)
        self.AddTrackButton_2.setGeometry(QRect(430, 160, 131, 41))
        self.AddTrackButton_2.setObjectName("AddTrackButton_2")
        self.AddTrackButton_2.setText("Add Track")
        self.AddingTrackTab = QtWidgets.QTabWidget(self.dockWidgetContents_6)
        self.AddingTrackTab.setGeometry(QRect(1, 1, 569, 150))
        self.AddingTrackTab.setMaximumSize(QSize(16777206, 16777215))
        self.AddingTrackTab.setObjectName("AddingTrackTab")
        self.tab_3 = QtWidgets.QWidget()
        self.tab_3.setObjectName("tab_3")
        self.lineEdit_2 = QtWidgets.QLineEdit(self.tab_3)
        self.lineEdit_2.setGeometry(QRect(10, 60, 481, 21))
        self.lineEdit_2.setObjectName("lineEdit")
        self.PathLabel = QtWidgets.QLabel(self.tab_3)
        self.PathLabel.setGeometry(QRect(10, 30, 81, 16))
        self.PathLabel.setObjectName("label")
        self.AddingTrackTab.addTab(self.tab_3, "")
        self.tab_4 = QtWidgets.QWidget()
        self.tab_4.setObjectName("tab_4")
        self.UrlLabel = QtWidgets.QLabel(self.tab_4)
        self.UrlLabel.setGeometry(QRect(10, 30, 81, 16))
        self.UrlLabel.setObjectName("label_2")
        self.PathLabel.setText("Path to file:")
        self.UrlLabel.setText("Url-adres:")
        self.pushButton = QtWidgets.QPushButton(self.tab_3)
        self.pushButton.setGeometry(QRect(500, 60, 31, 21))
        self.pushButton.setObjectName("pushButton")
        self.pushButton.setText("...")
        self.lineEdit_3 = QtWidgets.QLineEdit(self.tab_4)
        self.lineEdit_3.setGeometry(QRect(10, 60, 531, 21))
        self.lineEdit_3.setObjectName("lineEdit_2")
        self.AddingTrackTab.addTab(self.tab_4, "")
        self.AddingTrackTab.setTabText(self.AddingTrackTab.indexOf(self.tab_3), "Explorer")
        self.AddingTrackTab.setTabText(self.AddingTrackTab.indexOf(self.tab_4), "Youtube")
        self.AddingTrackForm.setWidget(self.dockWidgetContents_6)
        self.AddingTrackForm.hide()
        self.PlaylistForm.hide()
        QMetaObject.connectSlotsByName(MainWindow)
        self.retranslateUi(MainWindow)


    def retranslateUi(self, MainWindow):
        _translate = QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "MusicPlayer"))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab), _translate("MainWindow", "Music"))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab2), _translate("MainWindow", "Playlists"))
        self.PlayingTrackActorNameText.setText(_translate("MainWindow", "Actor Name"))
        self.PlayingTrackNameText.setText(_translate("MainWindow", "TrackName"))
        self.CreatePlaylistButton.setText(_translate("MainWindow", "Create Test"))

if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    MainWindow = QtWidgets.QMainWindow()
    ui = Ui_MainWindow()
    ui.setupUi(MainWindow)
    MainWindow.show()
    sys.exit(app.exec_())