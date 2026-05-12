#Projet : Grow-a-Garden
#Auteurs : Marc-Daniel DALEBA

"""

Grow-a-Garden
Copyright (C) 2026 Marc-Daniel DALEBA & Lucas LALLEMAND
Licensed under the GNU General Public License v3 (GPL-3.0)

FILE scenes.py
AUTHOR Marc-Daniel DALEBA
DATE 2026-01-25
DESCRIPTION
  Fonctions liées gestion de scènes

"""

import pygame
import globals

# scènes
import sceneLogo
import sceneTitle
import sceneCredits
import sceneGame
import sceneRecap
import fault

change_scene_alert = False
change_scene_id_alert = 0
scenes_imports = {}
scenes_imports[globals.SCENE_LOGO_ID]    = sceneLogo
scenes_imports[globals.SCENE_TITLE_ID]   = sceneTitle
scenes_imports[globals.SCENE_CREDITS_ID] = sceneCredits
scenes_imports[globals.SCENE_GAME_ID]    = sceneGame
scenes_imports[globals.SCENE_RECAP_ID]   = sceneRecap
scenes_imports[globals.SCENE_MSG_ID]     = fault

def init():
  """
  Initialise le système de scène.
  
  Args:
  
  Returns:
    NoneType
  """
  globals.gameState["scene_id"] = -1

def change(id):
  """
  Cette fonction permet de changer de scène.
  
  Args:
    id (int) : numéro de la scène à lancer
  
  Returns:
    NoneType
  """
  global change_scene_alert
  global change_scene_id_alert
  
  # Créer une alert de changement de scène
  change_scene_alert = True
  change_scene_id_alert = id
  
  # fermer la scène actuelle
  old_id = globals.gameState["scene_id"]
  if old_id not in scenes_imports:
    return
  scenes_imports[old_id].close()

def update():
  """
  Met à jour la scène actuelle.
  
  Args:
  
  Returns:
    NoneType
  """
  global change_scene_alert
  # ne pas mettre à jour si il y pas de changement de scène
  if change_scene_alert:
    globals.gameState["scene_id"] = change_scene_id_alert
    scenes_imports[change_scene_id_alert].init()
    change_scene_alert = False
  else:
    id = globals.gameState["scene_id"]
    if id not in scenes_imports:
      return
    scenes_imports[id].update()
  
def draw():
  """
  Dessine la scène actuelle.
  
  Args:
  
  Returns:
    NoneType
  """
  # dessiner si il n'y pas de changement de scène
  if not change_scene_alert:
    id = globals.gameState["scene_id"]
    if id not in scenes_imports:
      return
    scenes_imports[id].draw()