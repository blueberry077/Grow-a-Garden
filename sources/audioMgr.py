#Projet : Grow-a-Garden
#Auteurs : Marc-Daniel DALEBA

"""

Grow-a-Garden
Copyright (C) 2026 Marc-Daniel DALEBA & Lucas LALLEMAND
Licensed under the GNU General Public License v3 (GPL-3.0)

FILE audioMgr.py
AUTHOR Marc-Daniel DALEBA
DATE 2026-03-17
DESCRIPTION
  Gestion des assets audio.

"""

import audio
import util

# liste des chemins des sons
SOUND_PAGE_FLIP = util.reset(0)
SOUND_RAIN      = util.inc()
SOUND_SNOW      = util.inc()
SOUND_THUNDER   = util.inc()
SOUND_POP1      = util.inc()
SOUND_POP2      = util.inc()
SOUND_MONEY     = util.inc()
sounds_path = (
  (SOUND_PAGE_FLIP, util.rel_path(["..", "data", "sounds", "page.wav"])),
  (SOUND_RAIN,      util.rel_path(["..", "data", "sounds", "rain.wav"])),
  (SOUND_SNOW,      util.rel_path(["..", "data", "sounds", "snow.wav"])),
  (SOUND_THUNDER,   util.rel_path(["..", "data", "sounds", "thunder.wav"])),
  (SOUND_POP1,      util.rel_path(["..", "data", "sounds", "pop1.wav"])),
  (SOUND_POP2,      util.rel_path(["..", "data", "sounds", "pop2.wav"])),
  (SOUND_MONEY,     util.rel_path(["..", "data", "sounds", "money.wav"])),
)

# liste des chemins des musiques
MUSIC_THEME2 = util.reset(0)
MUSIC_THEME3 = util.inc()
musics_path = (
  (MUSIC_THEME2, util.rel_path(["..", "data", "musics", "theme2.mp3"])),
  (MUSIC_THEME3, util.rel_path(["..", "data", "musics", "theme3.mp3"])),
)

# dictionnaire stockant les sons chargées.
# soundsMap[int] = dictionnaire de son
soundsMap = {}

def init():
  """
  Initialise le manager audio (charger les sons à partir de `sounds_path`)
  
  Args:
  
  Returns:
    NoneType
  """
  for s in sounds_path:
    soundsMap[s[0]] = audio.sound_new(s[1])

def play_sound(snd_idx):
  """
  Joue à son à partir de son indice.
  Si le son n'est pas défini, rien ne va se jouer.
  
  Args:
    snd_idx (int) : indice du son à jouer.
  
  Returns:
    NoneType
  """
  if snd_idx in soundsMap:
    audio.sound_play(soundsMap[snd_idx])

def set_volume_sound(snd_idx, volume):
  """
  Définit le volume d'un son à partir de son indice.
  Si le son n'est pas défini, rien ne va se passer.
  
  Args:
    snd_idx (int) : indice du son à jouer.
  
  Returns:
    NoneType
  """
  if snd_idx in soundsMap:
    audio.sound_set_volume(soundsMap[snd_idx], volume)

def play_sound_loop(snd_idx):
  """
  Joue à son en boucle à partir de son indice.
  Si le son n'est pas défini, rien ne va se jouer.
  
  Args:
    snd_idx (int) : indice du son à jouer.
  
  Returns:
    NoneType
  """
  if snd_idx in soundsMap:
    audio.sound_play_loop(soundsMap[snd_idx])

def play_music(music_idx):
  """
  Joue une musique à partir de son indice.
  Si le son n'est pas défini, rien ne va se jouer.
  
  Args:
    music_idx (int) : indice de la musique à jouer.
  
  Returns:
    NoneType
  """
  for music in musics_path:
    if music[0] == music_idx:
      audio.music_play(music[1])
      return