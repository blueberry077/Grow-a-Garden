#Projet : Grow-a-Garden
#Auteurs : Marc-Daniel DALEBA

"""

Grow-a-Garden
Copyright (C) 2026 Marc-Daniel DALEBA & Lucas LALLEMAND
Licensed under the GNU General Public License v3 (GPL-3.0)

FILE sceneBase.py
AUTHOR Marc-Daniel DALEBA
DATE 2026-01-28
DESCRIPTION
  Scène de base
  Cette scène sert de modèle pour un fichier de scène

"""

import pygame

import globals
import engine
import font
import pen
import util
import plant
import fade
import camera
import garden
import scenes

state = {} # état scene

def init():
  """
  Initialise les données de la scène.
  
  Args:
  
  Returns:
    NoneType
  """
  global state
  state["textfont"] = font.new(globals.GLOBAL_FONT, 30)
  fade.fade_in(globals.SCENE_FADE_DURATION)

def update():
  """
  Met à jour la scène.
  
  Args:
  
  Returns:
    NoneType
  """
  pass

def draw():
  """
  Dessine la scène.
  
  Args:
  
  Returns:
    NoneType
  """
  pen.clear_screen((0, 0, 0))

def close():
  """
  Supprime les données de la scène.
  
  Args:
  
  Returns:
    NoneType
  """
  global state
  state.clear()