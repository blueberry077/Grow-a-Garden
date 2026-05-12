#Projet : Grow-a-Garden
#Auteurs : Marc-Daniel DALEBA

"""

Grow-a-Garden
Copyright (C) 2026 Marc-Daniel DALEBA & Lucas LALLEMAND
Licensed under the GNU General Public License v3 (GPL-3.0)

FILE sceneCredits.py
AUTHOR Marc-Daniel DALEBA
DATE 2026-01-28
DESCRIPTION
  Scène des crédits

"""

import pygame

import globals
import engine
import font
import pen
import util
import fade
import plant
import inputs
import audioMgr
import scenes

state = {} # état scene
MAX_SCROLL = 400

def init():
  """
  Initialise les données de la scène.
  
  Args:
  
  Returns:
    NoneType
  """
  global state
  state["titlefont"] = font.new(globals.GLOBAL_FONT, 60)
  state["textfont"] = font.new(globals.GLOBAL_FONT, 30)
  state["creditsfont"] = font.new(globals.GLOBAL_FONT, 25)
  state["next_scene"] = -1
  state["scroll_time"] = MAX_SCROLL
  state["plants"] = plant.new(plant.generate_dna())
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
  
  if state["scroll_time"] > 0:
    state["scroll_time"] -= 0.5
  
  # retourner au jeu
  if inputs.check_mouse_click(globals.MOUSE_LEFT):
    fade.fade_out(globals.SCENE_FADE_DURATION)
    state["next_scene"] = globals.SCENE_TITLE_ID
    audioMgr.play_sound(audioMgr.SOUND_PAGE_FLIP)
    
roles = (
  ("Direction du Projet", ["Marc-Daniel DALEBA"]),
  ("Game Design", ["Marc-Daniel DALEBA"]),
  ("Programmation Python", ["Marc-Daniel DALEBA"]),
  ("Programmation HTML", ["Lucas LALLEMAND"]),
  ("Documentation du Code", ["Lucas LALLEMAND"]),
  ("Musique", ["Marc-Daniel DALEBA"]),
  ("Graphismes", ["Marc-Daniel DALEBA", "Lucas LALLEMAND"]),
  ("", []),
  ("Dédicaces à", ["M. Bernard Prof de NSI", "Lycée Georges Pompidou", "Papa", "Maman", "Eux", "Elles"])
)

def draw():
  """
  Dessine la scène.
  
  Args:
  
  Returns:
    NoneType
  """
  state["start_x"] = globals.gameState["width"] / 2 - 320
  state["start_y"] = globals.gameState["height"] / 2 - 240
  centerx, centery = util.norm2screen(0.5,0.5)
  
  pen.clear_screen(globals.COLOR_BLACK)
  
  # écrire les rôles
  offx = state["start_x"]
  offy = state["start_y"] + 100 - (MAX_SCROLL - state["scroll_time"])
  for role in roles:
    # afficher les rôles
    pen.draw_text(
      role[0],
      state["creditsfont"],
      offx,
      offy,
      globals.COLOR_WHITE,
      pen.TEXT_ALIGN_LEFT
    )
    # afficher les personnes
    for pers in role[1]:
      pen.draw_text(
        pers,
        state["creditsfont"],
        offx + 350,
        offy,
        globals.COLOR_WHITE,
        pen.TEXT_ALIGN_LEFT
      )
      offy += state["creditsfont"]["size"]
    offy += 10
  
  off_angle = util.sin_deg(globals.gameState["framecount"]) * 2
  plant.draw_branch(state["plants"], centerx, offy + 100, -90 + off_angle, 20, 4)
  
  pen.draw_text(
    "Merci d'avoir joué <3",
    state["creditsfont"],
    centerx,
    offy + 150,
    globals.COLOR_WHITE,
    pen.TEXT_ALIGN_CENTER
  )
  
  # textes
  height = state["start_y"] + 10 + 40
  height2 = globals.gameState["height"] - (state["start_y"] + 410)
  pen.draw_rectangle_fill(0, 0, globals.gameState["width"], height, 0.0, globals.COLOR_BLACK)
  pen.draw_rectangle_fill(0, state["start_y"] + 410, globals.gameState["width"], height2, 0.0, globals.COLOR_BLACK)
  pen.draw_text(
    "Crédits",
    state["titlefont"],
    centerx,
    state["start_y"] + 10,
    globals.COLOR_WHITE,
    pen.TEXT_ALIGN_CENTER
  )
  
  pen.draw_text(
    "> Retour <",
    state["textfont"],
    centerx,
    state["start_y"] + 470,
    globals.COLOR_WHITE,
    pen.TEXT_ALIGN_CENTER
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