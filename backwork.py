import os
import random
import shutil
import types

import eyed3
import traceback
from just_playback import Playback
from moviepy import *
from path import *
from pytubefix import YouTube
from pytubefix.exceptions import MaxRetriesExceeded

#Сделай иконки для uiшек плейлистов и треков, тип включить трек/ плейлист, удалиь и т.д.

volume = 100
playback = Playback()
tracks = []
playlists_directories = [Path(".Music/Tracks")]
playing_playlist_index = 0
paused = False
playing_index = -1
auto_next = False
playing_type = 0 # 0 - Плейлист по кругу, 1 - Трек по кругу, 2 - Случайный трек, 3 - до конца плейлиста

# Get запросы pyinstaller --windowed --onefile --clean --hidden-import=cffi --hidden-import=sip --hidden-import=path main.py

def get_data_without_index():
    global playing_type, playing_index, playing_playlist_index, auto_next, volume
    class Data_without_index():
        playing_type = playing_type
        playing_index = playing_index
        playing_playlist_index = playing_playlist_index
        auto_next = auto_next
        volume = volume
    return Data_without_index

def get_playlist_dir(playlist_index):
    return playlists_directories[playlist_index]
def get_tracks_from_playlist(playlist_index):
    tracks = []
    for child in playlists_directories[playlist_index].iterdir():
        if not (child.is_dir()):
            tracks.append(child.title())
    return tracks

def get_count_of_tracks(playlist_index):
    l = 0
    for child in playlists_directories[playlist_index].iterdir():
        if not(child.is_dir()):
            l+=1
    return l

def get_info_bout_track(index, playlist_index):
    if type(eyed3.load(get_tracks_from_playlist(playlist_index)[index]).tag) != types.NoneType:
        return eyed3.load(get_tracks_from_playlist(playlist_index)[index]).tag

def extract_cover_art(index, playlist_index):
    try:
        audiofile = eyed3.load(get_tracks_from_playlist(playlist_index)[index])
        if len(list(audiofile.tag.images)) != 0:
            with open('.assets/1jpg', 'wb+') as file:
                file.write(audiofile.tag.images[0].image_data)
                return '.assets/1jpg'
        else:
            path = ".assets/PlaylistsImages/" + str(playlists_directories[playlist_index]).split('\\')[-1].split(".")[0] + ".png"
            return path
    except:
        return ""

def get_indexes_of_tracks(playlist_index):
    all_tracks = [str(d).split("\\")[-1] for d in get_tracks_from_playlist(0)]
    playlist_tracks = [str(d).split("\\")[-1] for d in get_tracks_from_playlist(playlist_index)]
    return_list = []
    for index, track in enumerate(all_tracks):
        if track in playlist_tracks:
            return_list.append(index)
    return return_list



# Set запросы

def set_volume(v):
    global volume
    volume = v
    playback.set_volume(volume/100)

# Функции для плейлистов

def update_tracks_list():
    global tracks
    tracks = []
    for child in playlists_directories[playing_playlist_index].iterdir():
        if not(child.is_dir()):
            tracks.append(child.title())
    return tracks

def create_playlist(name, tracks_list, path_to_image):
    if not os.path.exists(f".music\\{name}"):
        os.makedirs(f".music\\{name}")
        for index in tracks_list:
            path = f".music\\{name}\\"+ str(get_tracks_from_playlist(0)[index].split('\\')[-1])
            shutil.copy(get_tracks_from_playlist(0)[index], path)
        os.rename(path_to_image, f".assets/PlaylistsImages/{name}.png")
        update_playlists_list()
        update_tracks_list()
    else:
        print(f"Плейлист {name} уже существует!")

def update_playlists_list():
    global playlists_directories
    playlists_directories = [Path(".Music\Tracks")]
    for child in Path(".music").iterdir():
        if child.is_dir() and (not Path(child.title()) in playlists_directories):
            playlists_directories.append(Path(child.title()))
            print(Path(child.title()), playlists_directories)
    return playlists_directories

def change_playlist(index):
    global playing_playlist_index, playing_index
    playing_index = 0
    playing_playlist_index = index
    update_tracks_list()
    playback.stop()
    play_music(playing_index)

def delete_playlist(index):
    global playlists_directories, playing_index
    playing_index = -1
    path_to_image= ".assets/PlaylistsImages/" + str(playlists_directories[index]).split('\\')[-1].split(".")[0] + ".png"
    os.remove(path_to_image)
    shutil.rmtree(str(playlists_directories[index]))
    playlists_directories.remove(playlists_directories[index])

def edit_playlist(name, image_path, list_of_tracks, index):
    global playing_playlist_index, playing_index
    playing_index = -1
    if os.path.exists(image_path):
        if os.path.exists(f".assets/PlaylistsImages/{name}.png"):
            os.remove(f".assets/PlaylistsImages/{name}.png")
        os.rename(image_path, f".assets/PlaylistsImages/{name}.png")
    if playlists_directories[index] != f".music/{name}":
        os.rename(playlists_directories[index], f".music/{name}")
        playlists_directories[index] = Path(f".music/{name}")
        for child in Path(playlists_directories[index]).iterdir():
            os.remove(child)
        all_tracks = get_tracks_from_playlist(0)
        for index in list_of_tracks:
            path = f".music\\{name}\\" + str(all_tracks[index].split('\\')[-1])
            shutil.copy(all_tracks[index], path)

def add_new_track(path):
    if os.path.exists(path):
        shutil.copy(path, f".music/Tracks/{str(path).split('/')[-1]}")




#Функции плеера

def play_music(index):
    global playing_index, auto_next, playing_type
    auto_next = True
    if index < len(tracks):
        playback.load_file(tracks[index])
        playback.play()
        playing_index = index
    elif index >= len(tracks) and playing_type == 0:
        playback.load_file(tracks[0])
        playback.play()
        playing_index = 0
    elif index >= len(tracks) and playing_type == 3:
        playback.stop()
    #time.sleep(playback.duration)


def next_music():
    global playing_index, playing_type
    if playing_type == 2:
        index = random.randint(0, len(tracks)-1)
        if playing_index != index:
            play_music(index)
        else:
            next_music()
    elif playing_type == 1:
        play_music(playing_index)
    elif playing_type == 0:
        if playing_index < len(tracks)-1:
            playing_index += 1
            play_music(playing_index)
        else:
            playing_index = 0
            play_music(playing_index)
    elif playing_index < len(tracks)-1:
        playing_index += 1
        play_music(playing_index)

def previous_music():
    global playing_index
    if playing_type == 0:
        if playing_index > 0:
            playing_index -= 1
            play_music(playing_index)
        else:
            playing_index = len(tracks) - 1
            play_music(playing_index)
    elif playing_type == 1:
        play_music(playing_index)
    elif playing_index > 0:
        playing_index -= 1
        play_music(playing_index)

def pause_music():
    global paused
    if paused:
        playback.resume()
        paused = False
    else:
        playback.pause()
        paused = True


def change_playing_type():
    global playing_type
    if playing_type < 3:
        playing_type += 1
    else:
        playing_type = 0

#Функции для треков

def dwn_mp3(url):
    yt = YouTube(url)
    yt_title = sanitize_filename(yt.title)[:40]
    yt_artist = yt.author
    try:
        audio = yt.streams.filter(only_audio=True).first()
        if audio:
            audio.download(filename=f'{yt_title}.mp4', output_path=".music/Tracks")
            clip = AudioFileClip(f".music/Tracks/{yt_title}.mp4")
            clip.write_audiofile(f".music/Tracks/{yt_title}.mp3", logger=None)
            os.remove(f".music/Tracks/{yt_title}.mp4")
            clip.close()
            track_info = eyed3.load(f".music/Tracks/{yt_title}.mp3")
            track_info.tag.title = yt_title
            track_info.tag.artist = yt_artist
            track_info.tag.album = ""
            track_info.tag.album_artist = ""
            track_info.tag.save()
    except MaxRetriesExceeded:
        os.remove(f".music/Tracks/{yt_title}.mp4")
        dwn_mp3(url)

def delete_track(index):
    global playing_index
    try:
        path = get_tracks_from_playlist(playing_playlist_index)[index]
        for i in range(len(playlists_directories)):
            if path.split("\\")[-1] in [track.split("\\")[-1] for track in get_tracks_from_playlist(i)]:
                p = f"{playlists_directories[i]}/" + path.split('\\')[-1]
                os.remove(p)
    except PermissionError:
        change_playlist(0)
        playback.stop()
        delete_track(index)


#Вспомогательные функции
def sanitize_filename(filename):
    return "".join(c if c.isalnum() or c in " ._-" else "_" for c in filename)

def get_qss(path):
    return open(path).read()
