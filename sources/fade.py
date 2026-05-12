#Projet : Grow-a-Garden
#Auteurs : Marc-Daniel DALEBA

"""

Grow-a-Garden
Copyright (C) 2026 Marc-Daniel DALEBA & Lucas LALLEMAND
Licensed under the GNU General Public License v3 (GPL-3.0)

FILE fade.py
AUTHOR Marc-Daniel DALEBA
DATE 2026-01-25
DESCRIPTION
  Fonctions liées au fondu au noir (fade in/fade out)

"""

import pygame
import globals
import pen

"""
Type de données:
dictionnaire fondu:
  "Longueur initiale" (int) : longueur initiale de la fenêtre
  "Hauteur initiale" (int) : hauteur initiale de la fenêtre
  "Plein ecran" (int) : 1 = plein écran, 0 = fenêtré
  "Autosave" (int) : 1 = activé, 0 = désactivé
"""

def init():
  """
  Initialise le *dictionnaire fondu "fade" dans la variable
  d'état global.
  
  Args:
  
  Returns:
    NoneType
  """
  fade = {
    "mode": 0,
    "duration": 0,
    "timer": 0,
    "enable": False
  }
  globals.gameState["fade"] = fade

def fade_out(duration):
  """
  Lance un fondu vers le noir.

  Args:
    duration (int) : durée du fondu en frames

  Returns:
    NoneType
  """
  fade = {
    "mode": globals.FADE_OUT_MODE,
    "duration": duration,
    "timer": 0,
    "enable": True
  }
  globals.gameState["fade"] = fade

def fade_in(duration):
  """
  Lance un fondu depuis le noir vers l'image.

  Args:
    duration (int) : durée du fondu en frames

  Returns:
    NoneType
  """
  fade = {
    "mode": globals.FADE_IN_MODE,
    "duration": duration,
    "timer": 0,
    "enable": True
  }
  globals.gameState["fade"] = fade

# How to Fade Your Screen in Pygame [CODE IN DESCRIPTION] - Tech With Tim
# https://www.youtube.com/watch?v=H2r2N7D56Uw
def update():
  """
  Met à jour et dessine le fondu à l'écran.

  Args:
    None

  Returns:
    NoneType

  Notes:
    Cette fonction doit être appelée à chaque frame.
    Elle calcule la transparence et dessine un rectangle noir
    transparent couvrant toute la fenêtre.
  """
  d_fade = globals.gameState["fade"]
  size = (globals.gameState["width"], globals.gameState["height"])
  fade_surface = pygame.Surface(size)
  fade_surface.fill((0, 0, 0))
  
  # calculer la transparence
  alpha = 0
  mode = d_fade["mode"]
  timer = d_fade["timer"]
  duration = d_fade["duration"]
  
  if duration == 0:
    return
  
  if mode == globals.FADE_OUT_MODE:
    alpha = timer / duration * 255 # 255 = max alpha
    
  elif mode == globals.FADE_IN_MODE:
    alpha = (duration - timer) / duration * 255
  
  # afficher le fondu
  fade_surface.set_alpha(alpha)
  pen.blit(fade_surface, 0, 0)
  
  if timer >= duration:
    d_fade["enable"] = False
  else:
    d_fade["timer"] += 1