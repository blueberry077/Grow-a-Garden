#Projet : Grow-a-Garden
#Auteurs : Marc-Daniel DALEBA

"""

Grow-a-Garden
Copyright (C) 2026 Marc-Daniel DALEBA & Lucas LALLEMAND
Licensed under the GNU General Public License v3 (GPL-3.0)

FILE main.py
AUTHOR Marc-Daniel DALEBA
DATE 2026-01-25
DESCRIPTION
  Initialisation et boucle principale du jeu.

"""

import pygame

import globals
import engine
import audio
import audioMgr
import parts
import font
import pen
import inputs
import fade
import camera
import plant
import garden
import save
import config
import scenes

# initialiser les composants du moteur
config.init()
engine.init(globals.INI_CAPTION)
audio.init()
audioMgr.init()
scenes.init()
fade.init()
font.init()
inputs.mouse_init()
camera.init(0, 0)
plant.init()
garden.init()

# boucle principale
globals.gameState["game_play"] = False
globals.gameState["save_loaded"] = False
scenes.change(globals.SCENE_LOGO_ID) # globals.SCENE_LOGO_ID
globals.gameState["running"] = True
while globals.gameState["running"]:
  # vérifier si la fenêtre est fermée
  for event in pygame.event.get():
    if event.type == pygame.QUIT:
      globals.gameState["running"] = False
    # https://stackoverflow.com/questions/7053971/python-trouble-using-escape-key-to-exit
    if event.type == pygame.KEYDOWN:
      if event.key == pygame.K_ESCAPE:
        globals.gameState["running"] = False
  
  for i in range(globals.gameState["speed"]):
    if not globals.gameState["fade"]["enable"]:
      inputs.keyboard_update()
      inputs.mouse_update()
      scenes.update()
  
  scenes.draw()
  if globals.gameState["fade"]["enable"]:
    fade.update()
    
  camera.set_clip_plane(
    globals.gameState["width"],
    globals.gameState["height"]
  )
  engine.update()
  audio.update()
  
  globals.gameState["framecount_real"] =         \
    (globals.gameState["framecount_real"] + 1) % \
    globals.MAX_UINT32
  globals.gameState["clock"].tick(globals.TARGET_FPS)

# sauvegarder d'abord si on a joué
if globals.gameState["game_play"]:
  save.save(globals.LAST_SAVE_PATH)

# fermer le moteur
audio.close()
engine.close()