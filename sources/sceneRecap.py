#Projet : Grow-a-Garden
#Auteurs : Marc-Daniel DALEBA

"""

Grow-a-Garden
Copyright (C) 2026 Marc-Daniel DALEBA & Lucas LALLEMAND
Licensed under the GNU General Public License v3 (GPL-3.0)

FILE sceneRecap.py
AUTHOR Marc-Daniel DALEBA
DATE 2026-02-23
DESCRIPTION
  Scène du récapitulatif annuel

"""

import pygame

import globals
import engine
import font
import date
import pen
import util
import plant
import player
import fade
import camera
import garden
import inputs
import audioMgr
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
  state["next_scene"] = -1
  state["plants"] = [plant.new(plant.generate_dna()) for _ in range(2)]
  state["plants"][0]["growth"] = 4
  state["plants"][1]["growth"] = 4
  state["year"] = globals.gameState["date"]["year"]-1
  state["plant_count"] = garden.get_plant_count()
  fade.fade_in(globals.SCENE_FADE_DURATION)

def update():
  """
  Met à jour la scène.
  
  Args:
  
  Returns:
    NoneType
  """
  # système de changement de scène
  if state["next_scene"] != -1:
    if globals.gameState["fade"]["enable"] == False:
      scenes.change(state["next_scene"])
      return
  
  # mise à jour dans weather
  globals.gameState["weather"]["seasons"][0][1] = \
    31 + 31 + date.february_days(globals.gameState["date"]["year"])
  
  for i in range(2):
    state["plants"][i]["angle"] = util.sin_deg(globals.gameState["framecount"]) * 5
  
  if inputs.check_mouse_click(globals.MOUSE_LEFT):
    fade.fade_out(globals.SCENE_FADE_DURATION)
    state["next_scene"] = globals.SCENE_GAME_ID
    audioMgr.play_sound(audioMgr.SOUND_PAGE_FLIP)

def get_recap_text():
  """
  Retourne le texte pour le récapitulatif annuel.
  
  Args:
  
  Returns:
    NoneType
  """
  d_player = globals.gameState["player"]
  year = globals.gameState["date"]["year"]-1
  return "Récapitulatif Année " + str(year) +                           \
  "\n---------------------\n\n" +                                       \
  "Nombre de plantes :     " + str(state["plant_count"]) +       "\n" + \
  "Plantes plantées :      " + str(d_player["planted_seeds"]) +  "\n" + \
  "Plantes mortes :        " + str(d_player["plants_dead"]) +    "\n" + \
  "Revenu total :          " + str(d_player["yearly_revenue"]) + "\n" + \
  "\n"                       + \
  "> OK <"

def draw():
  """
  Dessine la scène.
  
  Args:
  
  Returns:
    NoneType
  """
  half_width = globals.gameState["width"] / 2
  half_height = globals.gameState["height"] / 2
  
  pen.clear_screen((0, 0, 0))
  pen.draw_text(
    get_recap_text(),
    state["textfont"],
    0.5 * globals.gameState["width"],
    half_height - 180,
    globals.COLOR_WHITE,
    pen.TEXT_ALIGN_CENTER
  )
  plant.draw(state["plants"][0], half_width - 290, half_height + 20, globals.BRANCH_BASE_LENTH)
  plant.draw(state["plants"][1], half_width + 290, half_height + 20, globals.BRANCH_BASE_LENTH)

def close():
  """
  Supprime les données de la scène.
  
  Args:
  
  Returns:
    NoneType
  """
  global state
  state.clear()
  player.reset_recap_stats()