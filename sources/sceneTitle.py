#Projet : Grow-a-Garden
#Auteurs : Marc-Daniel DALEBA

"""

Grow-a-Garden
Copyright (C) 2026 Marc-Daniel DALEBA & Lucas LALLEMAND
Licensed under the GNU General Public License v3 (GPL-3.0)

FILE sceneTitle.py
AUTHOR Marc-Daniel DALEBA
DATE 2026-01-25
DESCRIPTION
  Scène Ecran titre

"""

import pygame
import os
import webbrowser
import globals
import engine
import audio
import audioMgr
import font
import pen
import util
import plant
import fade
import fault
import save
import inputs
import scenes

state = {} # état de la scène
noms_options = ["Nouvelle partie", "Guide", "Crédits", "Quitter"]

def init():
  """
  Initialise les données de la scène.
  
  Args:
  
  Returns:
    NoneType
  """
  global state
  global noms_options
  # charger les stateources
  state["titlefont"] = font.new(globals.GLOBAL_FONT, 60)
  state["textfont"] = font.new(globals.GLOBAL_FONT, 30)
  # vérifier si il existe déjà une sauvegarde
  state["saved_game"] = False
  if util.file_exists(globals.LAST_SAVE_PATH):
    noms_options = ["Continuer", "Nouvelle partie", "Guide", "Crédits", "Quitter"]
    state["saved_game"] = True
  # initialiser les variables
  state["menu_option"] = 0
  state["next_scene"] = -1
  state["plant"] = [plant.new(plant.generate_dna()) for _ in range(3)]
  state["start_x"] = globals.gameState["width"] / 2 - 320   # position x de l'écran titre
  state["start_y"] = globals.gameState["height"] / 2 - 240 # position y de l'écran titre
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
      # audio.sound_play("page_folding.wav")
      scenes.change(state["next_scene"])
      return
  
  # mettre à jour la position de l'écran titre
  state["start_x"] = globals.gameState["width"] / 2 - 320
  state["start_y"] = globals.gameState["height"] / 2 - 240
  
  menu_y = state["start_y"] + 260 # position y du menu / 260 = 280 - (40/2)
  nb_options = len(noms_options)
  mp_y = globals.gameState["mouse"]["y"]
  mp_y = util.clamp(mp_y, menu_y, menu_y + 20 + (nb_options-1) * 40) - menu_y # 20 = 40/2
  state["menu_option"] = int(mp_y // 40) # 40 = espace entre les options

  if inputs.check_mouse_click(globals.MOUSE_LEFT):
    # Guide
    if noms_options[state["menu_option"]] == "Guide":
      doc_file = util.rel_path(["..", "docs", "index.html"])
      webbrowser.open(f"file://{doc_file}")
    
    # Crédits
    elif noms_options[state["menu_option"]] == "Crédits":
      fade.fade_out(globals.SCENE_FADE_DURATION)
      state["next_scene"] = globals.SCENE_CREDITS_ID
      audioMgr.play_sound(audioMgr.SOUND_PAGE_FLIP)
    
    # Quitter
    elif noms_options[state["menu_option"]] == "Quitter":
      globals.gameState["running"] = False
      
    # Nouvelle partie
    elif noms_options[state["menu_option"]] == "Nouvelle partie":
      fade.fade_out(globals.SCENE_FADE_DURATION)
      state["next_scene"] = globals.SCENE_GAME_ID
      audioMgr.play_sound(audioMgr.SOUND_PAGE_FLIP)
      
    # Continuer
    elif noms_options[state["menu_option"]] == "Continuer":
      if save.load(globals.LAST_SAVE_PATH) != -1:
        globals.gameState["save_loaded"] = True # pas d'erreur
      fade.fade_out(globals.SCENE_FADE_DURATION)
      state["next_scene"] = globals.SCENE_GAME_ID
      audioMgr.play_sound(audioMgr.SOUND_PAGE_FLIP)

def draw():
  """
  Dessine la scène.
  
  Args:
  
  Returns:
    NoneType
  """
  state["start_x"] = globals.gameState["width"] / 2 - 320
  state["start_y"] = globals.gameState["height"] / 2 - 240
  
  centerx = util.norm2screen(0.5,0)[0]
  pen.clear_screen((0, 0, 0))
  pen.draw_text(
    "Grow-a-Garden",
    state["titlefont"],
    centerx,
    70 + state["start_y"],
    globals.COLOR_WHITE,
    pen.TEXT_ALIGN_CENTER
  )
  
  for i in range(len(noms_options)):
    text = noms_options[i]
    if i == state["menu_option"]:
      text = "> " + text + " <"
      
    pen.draw_text(
      text,
      state["textfont"],
      centerx,
      280 + i * 40 + state["start_y"],
      globals.COLOR_WHITE,
      pen.TEXT_ALIGN_CENTER
    )
  
  off_angle = util.sin_deg(globals.gameState["framecount"]) * 2
  plant.draw_branch(state["plant"][0], centerx-100, 225 + state["start_y"], -90 + off_angle, 20, 4)
  plant.draw_branch(state["plant"][1], centerx    , 225 + state["start_y"], -90 + off_angle, 20, 4)
  plant.draw_branch(state["plant"][2], centerx+100, 225 + state["start_y"], -90 + off_angle, 20, 4)  

def close():
  """
  Supprime les données de la scène.
  
  Args:
  
  Returns:
    NoneType
  """
  global state
  state.clear()