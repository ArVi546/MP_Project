from design import Ui_MainWindow
from PyQt5 import QtWidgets
from PyQt5.QtGui import *
from PyQt5.QtCore import *
from PyQt5.QtWidgets import *
from shutil import *
import sys
import os

from PyQt5.QtCore import QTimer
from backwork import *
from path import *

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.path_to_image = ""
        self.new_playlist = []
        self.track_time = 0
        self.track_volume = 100
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.ui.centralwidget.setWindowTitle("MusicPlayer")
        self.setup_connects()
        self.update_playlists_ui()
        self.update_tracks_ui()
        self.ui.timer = QTimer()
        self.ui.timer.timeout.connect(self.update)
        self.ui.timer.start(1)

    def setup_connects(self):
        self.ui.PauseButton.clicked.connect(pause_music)
        self.ui.NextTrackButton.clicked.connect(next_music)
        self.ui.PreviousTrackButton.clicked.connect(previous_music)
        self.ui.VolumeSlider.valueChanged.connect(lambda: set_volume(self.ui.VolumeSlider.value()))
        self.ui.TrackSlider.valueChanged.connect(lambda: playback.seek(self.track_time))
        self.ui.LoopButton.clicked.connect(change_playing_type)
        self.ui.ImageButton.clicked.connect(lambda: self.search(True))
        self.ui.pushButton.clicked.connect(lambda: self.search(False))
        self.ui.CreatePlaylistButton.clicked.connect(self.create_playlist)
        self.ui.AddPlaylistButton.clicked.connect(lambda: self.open_form(False))
        self.ui.AddTrackButton.clicked.connect(self.open_add_track_form)
        self.ui.AddTrackButton_2.clicked.connect(self.add_new_track)


    def update(self):
        data = get_data_without_index()
        self.ui.LoopButton.setIcon(QIcon(f".assets/Icons/playing_type_icon{data.playing_type}.png"))

        self.ui.ImageButton.setIcon(QIcon(self.path_to_image))
        self.ui.ImageButton.setIconSize(QSize(100, 100))

        self.ui.AddPlaylistButton.setEnabled((not self.ui.PlaylistForm.isVisible()) and (not self.ui.AddingTrackForm.isVisible()))
        self.ui.AddTrackButton.setEnabled((not self.ui.PlaylistForm.isVisible()) and (not self.ui.AddingTrackForm.isVisible()))

        if playback.paused:
            self.ui.PauseButton.setIcon(QIcon('.assets/Icons/stop_button.png'))
            self.ui.PauseButton.setIconSize(QSize(50, 50))
        else:
            self.ui.PauseButton.setIcon(QIcon('.assets/Icons/pause_button.png'))
            self.ui.PauseButton.setIconSize(QSize(60, 60))

        if self.ui.TrackSlider.isSliderDown():
            playback.set_volume(0)
            self.track_time = self.ui.TrackSlider.value()
        else:
            set_volume(data.volume)
            self.track_time = playback.curr_pos
            self.ui.TrackSlider.setMaximum(int(playback.duration))
            self.ui.TrackSlider.setSliderPosition(int(self.track_time))

        if self.ui.TrackSlider.value() == self.ui.TrackSlider.maximum() and data.auto_next:
            next_music()


        if data.playing_index != -1:
            self.ui.PlayingTrackNameText.setText(get_info_bout_track(data.playing_index, data.playing_playlist_index).title)
            self.ui.PlayingTrackActorNameText.setText(get_info_bout_track(data.playing_index, data.playing_playlist_index).artist)
            pixmap = QPixmap(extract_cover_art(data.playing_index, data.playing_playlist_index))
        else:
            self.ui.PlayingTrackNameText.setText("Choose Music")
            self.ui.PlayingTrackActorNameText.setText("")
            pixmap = QPixmap('.assets/Icons/empty.png')
        pixmap = pixmap.scaled(190, 190)
        self.ui.TrackImage.setPixmap(pixmap)
    def update_tracks_ui(self):
        data = get_data_without_index()
        self.clear_layout(self.ui.scrollAreaLayout)
        tracks = update_tracks_list()
        for index, track in enumerate(tracks):
            Track_UI = QtWidgets.QGroupBox(self.ui.scrollAreaWidgetContents)
            Track_UI.setGeometry(QRect(0, 0, 285, 61))
            Track_UI.setFixedSize(260, 61)
            Track_UI.setTitle("")
            Track_UI.setObjectName(f"Track_UI")

            pixmap = QPixmap(extract_cover_art(index, data.playing_playlist_index))
            pixmap = pixmap.scaled(61, 61)
            TrackImageInList = QtWidgets.QLabel(Track_UI)
            TrackImageInList.setPixmap(pixmap)
            TrackImageInList.setGeometry(QRect(0, 0, 61, 61))
            TrackImageInList.setObjectName("TrackImageInList")

            TrackNameText = QtWidgets.QLabel(Track_UI)
            TrackNameText.setGeometry(QRect(70, 0, 211, 31))
            TrackNameText.setObjectName("TrackNameText")
            TrackNameText.setText(get_info_bout_track(index, data.playing_playlist_index).title)

            PlaylistNameText = QtWidgets.QLabel(Track_UI)
            PlaylistNameText.setGeometry(QRect(70, 30, 211, 21))
            PlaylistNameText.setObjectName("PlaylistNameText")
            PlaylistNameText.setText(get_info_bout_track(index, data.playing_playlist_index).artist)

            DeleteButton = QtWidgets.QPushButton(Track_UI)
            DeleteButton.setGeometry(QRect(225, 10, 31, 31))
            DeleteButton.setStyleSheet(get_qss(".assets/DesignFiles/Qss/buttons_without_borders.qss"))
            DeleteButton.setIcon(QIcon(".assets/Icons/delete_button.png"))
            DeleteButton.setIconSize(QSize(33, 33))

            DeleteButton.setObjectName("DeleteButton")

            PlayTrackButton = QtWidgets.QPushButton(Track_UI)
            PlayTrackButton.setGeometry(QRect(190, 10, 31, 31))
            PlayTrackButton.setObjectName(f"PlayTrackButton")
            PlayTrackButton.setStyleSheet(get_qss(".assets/DesignFiles/Qss/buttons_without_borders.qss"))
            PlayTrackButton.setIcon(QIcon(".assets/Icons/play_button.png"))
            PlayTrackButton.setIconSize(QSize(31, 31))

            TrackNameText = QtWidgets.QLabel(Track_UI)
            TrackNameText.setGeometry(QRect(70, 0, 211, 31))
            TrackNameText.setObjectName("TrackNameText")
            Track_UI.resize(100, 80)
            self.ui.scrollAreaLayout.addWidget(Track_UI, alignment=Qt.AlignTop)
            PlayTrackButton.clicked.connect(lambda ch, index=index: play_music(index))
            DeleteButton.clicked.connect(lambda ch, index=index: self.delete_track(index))
        self.ui.scrollAreaLayout.addStretch(0)

    def update_playlists_ui(self):
        self.clear_layout(self.ui.scrollAreaLayout2)
        playlists = update_playlists_list()
        for index, playlist in enumerate(playlists):
            Playlist_UI = QtWidgets.QGroupBox(self.ui.scrollAreaWidgetContents)
            Playlist_UI.setGeometry(QRect(0, 0, 291, 61))
            Playlist_UI.setTitle("")
            Playlist_UI.setFixedSize(260, 61)
            Playlist_UI.setObjectName("Playlist_UI")
            Playlist_Image = QtWidgets.QLabel(Playlist_UI)
            Playlist_Image.setGeometry(QRect(0, 0, 61, 61))
            Playlist_Image.setObjectName("Playlist_Image")
            path = '.assets/PlaylistsImages/' + str(playlist).split("\\")[-1] + '.png'
            pixmap = QPixmap(path)
            pixmap = pixmap.scaled(61, 61)
            Playlist_Image.setPixmap(pixmap)
            Playlist_Name = QtWidgets.QLabel(Playlist_UI)
            Playlist_Name.setGeometry(QRect(70, 0, 211, 31))
            Playlist_Name.setObjectName("Playlist_Name")
            Playlist_Name.setText(str(playlist).split("\\")[-1])
            Count_Text = QtWidgets.QLabel(Playlist_UI)
            Count_Text.setGeometry(QRect(70, 30, 211, 21))
            Count_Text.setObjectName("Count_Text")
            Count_Text.setText(f"Count of tracks: {get_count_of_tracks(index)}")
            if index != 0:
                Playlist_Play_Button = QtWidgets.QPushButton(Playlist_UI)
                Playlist_Play_Button.setGeometry(QRect(170, 5, 25, 25))
                Playlist_Play_Button.setObjectName("Playlist_Play_Button")
                Playlist_Play_Button.setStyleSheet(get_qss(".assets/DesignFiles/Qss/buttons_without_borders.qss"))
                Playlist_Play_Button.setIcon(QIcon(".assets/Icons/play_button.png"))
                Playlist_Play_Button.setIconSize(QSize(25, 25))

                Playlist_Edit_Button = QtWidgets.QPushButton(Playlist_UI)
                Playlist_Edit_Button.setGeometry(QRect(200, 5, 25, 25))
                Playlist_Edit_Button.setObjectName("Playlist_Edit_Button")
                Playlist_Edit_Button.setStyleSheet(get_qss(".assets/DesignFiles/Qss/buttons_without_borders.qss"))
                Playlist_Edit_Button.setIcon(QIcon(".assets/Icons/edit_button.png"))
                Playlist_Edit_Button.setIconSize(QSize(25, 25))
                Playlist_Edit_Button.clicked.connect(lambda ch, index=index: self.open_form(True, index))


                Playlist_Delete_Button = QtWidgets.QPushButton(Playlist_UI)
                Playlist_Delete_Button.setGeometry(QRect(230, 5, 25, 25))
                Playlist_Delete_Button.setObjectName("Playlist_Delete_Button")
                Playlist_Delete_Button.setStyleSheet(get_qss(".assets/DesignFiles/Qss/buttons_without_borders.qss"))
                Playlist_Delete_Button.setIcon(QIcon(".assets/Icons/delete_button.png"))
                Playlist_Delete_Button.setIconSize(QSize(30, 30))
                Playlist_Delete_Button.clicked.connect(lambda ch, index=index: self.delete_playlist(index))
            else:
                Playlist_Play_Button = QtWidgets.QPushButton(Playlist_UI)
                Playlist_Play_Button.setGeometry(QRect(230, 5, 25, 25))
                Playlist_Play_Button.setObjectName("Playlist_Play_Button")
                Playlist_Play_Button.setStyleSheet(get_qss(".assets/DesignFiles/Qss/buttons_without_borders.qss"))
                Playlist_Play_Button.setIcon(QIcon(".assets/Icons/play_button.png"))
                Playlist_Play_Button.setObjectName("Playlist_Play_Button")
                Playlist_Play_Button.setIconSize(QSize(25, 25))
            Playlist_UI.resize(100, 80)
            self.ui.scrollAreaLayout2.layout().addWidget(Playlist_UI, alignment=Qt.AlignTop)
            Playlist_Play_Button.clicked.connect(lambda ch, index=index: self.choose_playlist(index))
        self.ui.scrollAreaLayout2.addStretch(0)

    def update_list_in_form(self):
        self.clear_layout(self.ui.scrollAreaLayout)
        tracks = get_tracks_from_playlist(0)
        for index, track in enumerate(tracks):
            Track_UI = QtWidgets.QGroupBox(self.ui.PlaylistForm_ScrollAreaContent)
            Track_UI.setGeometry(QRect(0, 0, 491, 80))
            Track_UI.setTitle("")
            Track_UI.setObjectName(f"Track_UI")
            Track_UI.setFixedSize(450, 61)
            pixmap = QPixmap(extract_cover_art(index, 0))
            pixmap = pixmap.scaled(61, 61)
            TrackImage = QtWidgets.QLabel(Track_UI)
            TrackImage.setPixmap(pixmap)
            TrackImage.setGeometry(QRect(0,0, 61, 61))
            TrackImage.setText("")
            TrackImage.setObjectName("TrackImage")
            TrackName = QtWidgets.QLabel(Track_UI)
            TrackName.setGeometry(QRect(70, 5, 171, 21))
            TrackName.setObjectName("TrackName")
            TrackName.setText(get_info_bout_track(index, 0).title)
            TrackAuthor = QtWidgets.QLabel(Track_UI)
            TrackAuthor.setGeometry(QRect(70, 30, 171, 21))
            TrackAuthor.setObjectName("TrackAuthor")
            TrackAuthor.setText(get_info_bout_track(index, 0).artist)
            AddCheckBox = QtWidgets.QCheckBox(Track_UI)
            AddCheckBox.setGeometry(QRect(320, 5, 111, 51))
            AddCheckBox.setBaseSize(QSize(10, 10))
            AddCheckBox.setLayoutDirection(Qt.RightToLeft)
            AddCheckBox.setTristate(False)
            AddCheckBox.setObjectName("AddCheckBox")
            AddCheckBox.setText("Add Track")
            if index in self.new_playlist:
                AddCheckBox.setChecked(True)
            else:
                AddCheckBox.setChecked(False)
            AddCheckBox.stateChanged.connect(lambda state, index = index: self.change_new_playlist_list(state, index))
            self.ui.PlaylistForm_ScrollAreaLayout.addWidget(Track_UI, alignment=Qt.AlignTop)
        self.ui.PlaylistForm_ScrollAreaLayout.addStretch(0)


    def open_form(self, edit, index = 0):
        self.clear_layout(self.ui.PlaylistForm_ScrollAreaLayout)
        self.ui.CreatePlaylistButton.clicked.disconnect()
        print(edit)
        if edit:
            self.new_playlist = get_indexes_of_tracks(index)
            self.ui.lineEdit.setText(str(get_playlist_dir(index).split("\\")[-1].split(".")[0]))
            self.path_to_image = ".assets/PlaylistsImages/" + str(get_playlist_dir(index).split("\\")[-1].split(".")[0]) + ".png"
            self.ui.CreatePlaylistButton.setText("Edit Playlist")
            self.ui.CreatePlaylistButton.clicked.connect(lambda ch, index=index: self.edit_playlist(index))
        else:
            self.new_playlist = []
            self.ui.lineEdit.setText("")
            self.path_to_image = ""
            self.ui.CreatePlaylistButton.setText("Create Playlist")
            self.ui.CreatePlaylistButton.clicked.connect(self.create_playlist)
        self.update_list_in_form()
        self.update_tracks_ui()
        self.ui.PlaylistForm.show()



    def create_playlist(self):
        if len(self.new_playlist) != 0 and self.path_to_image != "" and self.ui.lineEdit.text() != "":
            copy(self.path_to_image, f".assets/PlaylistsImages/{str(self.path_to_image).split('/')[-1]}")
            self.path_to_image = f".assets/PlaylistsImages/{str(self.path_to_image).split('/')[-1]}"
            create_playlist(self.ui.lineEdit.text(), self.new_playlist, self.path_to_image)
            self.update_playlists_ui()
            self.ui.PlaylistForm.hide()
        else:
            pass

    def choose_playlist(self, index):
        change_playlist(index)
        self.update_tracks_ui()

    def search(self, image):
        options = QFileDialog.Options()
        options |= QFileDialog.DontUseNativeDialog
        directory = QFileDialog(self.ui.centralwidget)
        if image:
            directory.setDirectory(self.path_to_image)
        else:
            directory.setDirectory(r"C:")
        directory = directory.getOpenFileName(
            self.ui.centralwidget, "Выберите файл", "", options=options
        )[0]
        if directory:
            if image:
                self.path_to_image = directory
            else:
                self.ui.lineEdit_2.setText(directory)

    def delete_playlist(self, index):
        change_playlist(0)
        playback.stop()
        delete_playlist(index)
        self.update_playlists_ui()
        self.update_tracks_ui()

    def edit_playlist(self, index):
        change_playlist(0)
        playback.stop()
        if self.path_to_image != f".assets/PlaylistsImages/{str(self.path_to_image).split('/')[-1]}":
            copy(self.path_to_image, f".assets/PlaylistsImages/{str(self.path_to_image).split('/')[-1]}")
            self.path_to_image = f".assets/PlaylistsImages/{str(self.path_to_image).split('/')[-1]}"
        edit_playlist(self.ui.lineEdit.text(), self.path_to_image, self.new_playlist,index)
        self.update_playlists_ui()
        self.update_tracks_ui()
        self.ui.PlaylistForm.hide()

    def open_add_track_form(self):
        self.ui.AddingTrackForm.show()

    def add_new_track(self):
        if self.ui.AddingTrackTab.currentIndex() == 0:
            if self.ui.lineEdit_2.text() != "":
                add_new_track(self.ui.lineEdit_2.text())
        else:
            if self.ui.lineEdit_3.text() != "":
                dwn_mp3(self.ui.lineEdit_3.text())
        self.ui.AddingTrackForm.hide()
        self.update_playlists_ui()
        self.update_tracks_ui()

    def delete_track(self, index):
        delete_track(index)
        self.update_playlists_ui()
        self.update_tracks_ui()

    def clear_layout(self, layout):
        while layout.count():
            child = layout.takeAt(0)
            if child.widget():
                child.widget().deleteLater()

    def change_new_playlist_list(self, state, index):
        if state == 2:
            self.new_playlist.append(index)
        elif state == 0:
            self.new_playlist.remove(index)








