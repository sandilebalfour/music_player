"""
install :
pygame: module for creating video games, includes computer graphics and sound library

tkinter: used for graphical user interface

filedialog from tkinter: used to open and save things

askdirectory from filedialog: responsible for presenting the user with a pop window to choose the directory to use

os(Operating system): will provide functions that allows you to interact with the users operating system

Create application window
add a title to application window
set the size for the app window: will use tkinter geometry method
"""
import tkinter as tkr
import pygame
from tkinter.filedialog import askdirectory
import os

#creating interface
music_player = tkr.Tk() 
music_player.title('Music Player')
music_player.geometry("450x300")


directory = askdirectory()
os.chdir(directory) #used to change current working directory to a specified path
songlist = os.listdir()
playlist = tkr.Listbox(music_player, font = 'Helvetica 12 bold', bg='yellow', selectmode=tkr.SINGLE)

for item in songlist:
    position = 0
    playlist.insert(position, item)
    position += 1

#pygame.mixer() : we use this for loading and playing sound
pygame.init()
pygame.mixer.init()

#functions to control play, pause, unpause
def play():
    """
    pygame.mixer.music.load : 
    module responsible for controlling streamed audio and also Loads a music file for playback
    """
    pygame.mixer.music.load(playlist.get(tkr.ACTIVE))
    var.set(playlist.get(tkr.ACTIVE))
    pygame.mixer.play()

def ExitMusicPlayer():
    pygame.mixer.music.stop()

def pause():
    pygame.mixer.music.pause()

def unpause():
    pygame.mixer.music.unpause()

#adding button responsible for play,pause,unpause

playButton = tkr.Button(music_player, width=5, height=3, font= 'Helvetica 12 bold', text = 'PLAY', command=play, bg= 'red',fg='white')
exitButton = tkr.Button(music_player, width=5, height=3, font= 'Helvetica 12 bold', text = 'STOP', command=ExitMusicPlayer, bg= 'purple',fg='white')
pauseButton = tkr.Button(music_player, width=5, height=3, font= 'Helvetica 12 bold', text = 'PAUSE', command=pause, bg= 'green',fg='white')
unpauseButton = tkr.Button(music_player, width=5, height=3, font= 'Helvetica 12 bold', text = 'UNPAUSE', command=unpause, bg= 'blue',fg='white')

var = tkr.StringVar()
songtitle = tkr.Label(music_player, font="Helvetica 12 bold", textvariable=var)

#arranging widgets
songtitle.pack()
playButton.pack(fill='x')
exitButton.pack(fill='x')
pauseButton.pack(fill='x')
unpauseButton.pack(fill='x')
playlist.pack(fill='both', expand='yes')

#running the app
music_player.mainloop()