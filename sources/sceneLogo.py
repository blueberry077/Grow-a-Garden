#Projet : Grow-a-Garden
#Auteurs : Marc-Daniel DALEBA

"""

Grow-a-Garden
Copyright (C) 2026 Marc-Daniel DALEBA & Lucas LALLEMAND
Licensed under the GNU General Public License v3 (GPL-3.0)

FILE sceneLogo.py
AUTHOR Marc-Daniel DALEBA
DATE 2026-01-28
DESCRIPTION
  Scène du logo "Les Trophées NSI"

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
import textures
import garden
import scenes

state = {} # état scene
LOGO_SHOW_DURATION = 60 # nombre de frames sur lesquelle le logo apparaît

def init():
  """
  Initialise les données de la scène.
  
  Args:
  
  Returns:
    NoneType
  """
  global state
  # initialiser les variables
  state["timer"] = 0
  state["next_scene"] = -1
  state["logo"] = textures.new(util.rel_path(["..", "data", "images", "trophees-logo.png"]))
  
  # transition
  fade.fade_in(globals.SCENE_FADE_DURATION)

def update():
  """
  Met à jour la scène.
  
  Args:
  
  Returns:
    NoneType
  """
  global state
  # système de changement de scène
  if state["next_scene"] != -1:
    if globals.gameState["fade"]["enable"] == False:
      scenes.change(state["next_scene"])
      return
  
  # cliquer pour passer le logo
  if globals.gameState["mouse"]["click"][globals.MOUSE_LEFT]:
    state["timer"] = LOGO_SHOW_DURATION
  
  # mettre à jour le timer
  if state["timer"] >= LOGO_SHOW_DURATION:
    fade.fade_out(globals.SCENE_FADE_DURATION)
    state["next_scene"] = globals.SCENE_TITLE_ID
  else:
    state["timer"] += 1

def draw():
  """
  Dessine la scène.
  
  Args:
  
  Returns:
    NoneType
  """
  pen.clear_screen((0, 0, 0))
  logo_pos = util.norm2screen(0.5, 0.5)
  pen.draw_texture(
    state["logo"],
    logo_pos[0] - state["logo"]["width"]/2,
    logo_pos[1] - state["logo"]["height"]/2
  )

def close():
  """
  Supprime les données de la scène.
  
  Args:
  
  Returns:
    NoneType
  """
  global state
  state.clear()