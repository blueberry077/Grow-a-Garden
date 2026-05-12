#Projet : Grow-a-Garden
#Auteurs : Marc-Daniel DALEBA

"""

Grow-a-Garden
Copyright (C) 2026 Marc-Daniel DALEBA & Lucas LALLEMAND
Licensed under the GNU General Public License v3 (GPL-3.0)

FILE audio.py
AUTHOR Marc-Daniel DALEBA
DATE 2026-02-27
DESCRIPTION
  Fonctions liées au système audio.

"""

import pygame
import globals
import util

"""
Type de données:
dictionnaire de son:
  "filename" (str) : chemin du fichier son.
  "sound" (pygame.mixer.Sound) : son Pygame.
"""

alert_change_music = False
alert_change_music_filename = ""

def init():
  """
  Initialise le système mixer du Pygame.
  
  Args:
  
  Returns:
    NoneType
  """
  pygame.mixer.init()

def close():
  """
  Ferme le système mixer du Pygame.
  
  Args:
  
  Returns:
    NoneType
  """
  pygame.mixer.quit()

def sound_new(filename):
  """
  Ferme système mixer du Pygame.
  
  Args:
  
  Returns:
    NoneType
  """
  sound = {
    "filename": filename,
    "sound": pygame.mixer.Sound(filename)
  }
  return sound

def is_busy():
  """
  Renvoie si le mixer audio Pygame est occupé.
  
  Args:
  
  Returns:
    NoneType
  """
  return pygame.mixer.music.get_busy()

def sound_play(sound):
  """
  Joue un son.
  
  Args:
    sound (dictionnaire de son) : son à jouer
  
  Returns:
    NoneType
  """
  sound["sound"].play()

def sound_set_volume(sound, volume):
  """
  Définit le volume d'un son.
  
  Args:
    sound (dictionnaire de son) : son à jouer
    volume (float) : volume de [0, 1]
  
  Returns:
    NoneType
  """
  sound["sound"].set_volume(volume)

def sound_play_loop(sound):
  """
  Joue un son en boucle.
  
  Args:
    sound (dictionnaire de son) : son à jouer
  
  Returns:
    NoneType
  """
  sound["sound"].play(loops=-1)

def music_play(filename):
  """
  Joue une musique à partir d'un fichier.
  
  Args:
    filename (str) : chemin du fichier musique.
  
  Returns:
    NoneType
  """
  global alert_change_music
  global alert_change_music_filename
  
  # créer une alerte jouer une musique et appliquer un fondu à la musique
  # jouée.
  alert_change_music = True
  pygame.mixer.music.fadeout(globals.MUSIC_FADE_DURATION)
  alert_change_music_filename = filename

def update():
  """
  Met à jour le système audio du jeu.
  
  Args:
    filename (str) : chemin du fichier musique.
  
  Returns:
    NoneType
  """
  global alert_change_music
  
  # est-ce qu'on doit changer de musique?
  if alert_change_music:
    alert_change_music = False
    pygame.mixer.music.load(alert_change_music_filename)
    pygame.mixer.music.play(fade_ms=globals.MUSIC_FADE_DURATION)