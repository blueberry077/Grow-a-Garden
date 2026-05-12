#Projet : Grow-a-Garden
#Auteurs : Marc-Daniel DALEBA

"""

Grow-a-Garden
Copyright (C) 2026 Marc-Daniel DALEBA & Lucas LALLEMAND
Licensed under the GNU General Public License v3 (GPL-3.0)

FILE fault.py
AUTHOR Marc-Daniel DALEBA
DATE 2026-02-08
DESCRIPTION
  Scène de message d'erreur

"""

import pygame

import globals
import engine
import font
import pen
import util
import plant
import fade
import scenes

"""
Types de données:
dictionnaire de message Log:
  "text" (str) : message
  "timer" (int) : nombre de frame pour laquelle le message sera stocké.
                  Si "timer" atteint 0, le message est supprimé

dictionnaire de log:
  "x" (int) : position x de la boîte de logs
  "y" (int) : position y de la boîte de logs
  "font": (dictionnaire de police) : police utilisée pour afficher les logs
  "log_list" (list[dictionnaire de message Log]) : liste des messages
"""

state = {} # état scene
logs_list = []
message_text = "Pas d'Erreur"
message_level = globals.MSG_LEVEL_LOG
message_next_scene = 0

def init():
  """
  Initialise les données de la scène.
  
  Args:
  
  Returns:
    NoneType
  """
  global state
  # charger la police par défault
  state["textfont"] = font.new_sysfont("", 30)
  
  if message_level != globals.MSG_LEVEL_FATAL:
    fade.fade_in(globals.SCENE_FADE_DURATION)

def update():
  """
  Met à jour la scène.
  
  Args:
  
  Returns:
    NoneType
  """
  if message_level != globals.MSG_LEVEL_FATAL:
    if globals.gameState["mouse"]["click"][globals.MOUSE_LEFT]:
      fade.fade_out(globals.SCENE_FADE_DURATION)
      scenes.change(message_next_scene)

def draw():
  """
  Dessine la scène / dessine le message.
  
  Args:
  
  Returns:
    NoneType
  """
  color = globals.COLOR_WHITE
  if message_level == globals.MSG_LEVEL_FATAL:
    color = globals.COLOR_FATAL
  pen.clear_screen((0, 0, 0))
  pen.draw_text(
    message_text,
    state["textfont"],
    100,
    100,
    color,
    pen.TEXT_ALIGN_LEFT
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

def report_fatal(text):
  """
  Appelle `report()` avec des paramètres pré-remplis.
  
  Args:
  
  Returns:
    NoneType
  """
  report(text, globals.MSG_LEVEL_FATAL, -1)

def report(text, level, next_scene):
  """
  Ecrit un message d'erreur sur l'écran en fonction de son niveau
  de sévèrité.
  
  Args:
    text (str) : le message à afficher
    level (int) : niveau de sévérité
    next_scene (int) : (pas utilisé)
  
  Returns:
    NoneType
  """
  global message_level
  global message_text
  global message_next_scene
  
  if next_scene == -1:
    next_scene = globals.SCENE_LOGO_ID
  
  message_level = level
  message_text = text
  message_next_scene = next_scene
  
  if level == globals.MSG_LEVEL_NORMAL:
    scenes.change(globals.SCENE_MSG_ID)
  
  if level == globals.MSG_LEVEL_WARNING:
    message_text += "\n\nCliquez pour continuer."
  
  elif level == globals.MSG_LEVEL_FATAL:
    message_text += "\n\nLe jeu ne peut pas continuer correctement.\nVeuillez fermer le jeu."
  
  init()
  
  # Boucle infini
  fault_exit = False
  while not fault_exit:
    for event in pygame.event.get():
      if event.type == pygame.QUIT:
        fault_exit = True
    
      if level == globals.MSG_LEVEL_WARNING:
        if event.type == pygame.MOUSEBUTTONDOWN:
          if event.button == 1:
            return
    
    draw()
    engine.update()
  
  engine.close()
  quit(1)

def logs_init(x, y, font):
  """
  Initialise le dictionnaire de log "logs" dans la variable d'état global.
  
  Args:
    x (int) : position x où de la boîte de logs
    y (int) : position y où de la boîte de logs
    font (dictionnaire de police) : police d'écriture utilisée pour afficher les logs
  
  Returns:
    NoneType
  
  Notes:
    les logs sont affichés du bas en haut donc `x` et `y` sont les coordonnées du coin
    bas-droit de la boîte de logs.
  """
  logs = {
    "x": x,
    "y": y,
    "font": font,
    "log_list": [],
  }
  globals.gameState["logs"] = logs

def logs_setconfigs(x, y, font):
  """
  Définit les valeur du dictionnaire de logs de `globals.gameState` sans réinitialiser
  "log_list".
  
  Args:
    x (int) : position x où de la boîte de logs
    y (int) : position y où de la boîte de logs
    font (dictionnaire de police) : police d'écriture utilisée pour afficher les logs
  
  Returns:
    NoneType
  """
  d_logs = globals.gameState["logs"]
  d_logs["x"] = x
  d_logs["y"] = y
  d_logs["font"] = font
  globals.gameState["logs"] = d_logs

def log(text):
  """
  Ajoute un message à la liste des logs "logs_list".
  
  Args:
    text (str) : message à afficher.
  
  Returns:
    NoneType
  """
  d_logs = globals.gameState["logs"]
  log_msg = {
    "text": text,
    "timer": util.sec2fr(5), # 5 secondes
  }
  d_logs["log_list"].append(log_msg)

def logs_update():
  """
  Met à jour la liste de logs "logs_list".
  
  Args:
  
  Returns:
    NoneType
  """
  d_logs = globals.gameState["logs"]
  
  indices = [] # indices à enlever de la liste
  for i in range(len(d_logs["log_list"])):
    d_logs["log_list"][i]["timer"] -= 1
    if d_logs["log_list"][i]["timer"] <= 0:
      indices.append(i)
  
  indices_shift = 0
  for ind in indices:
    d_logs["log_list"].pop(ind - indices_shift)
    indices_shift += 1

def logs_draw():
  """
  Affiche les messages.
  
  Args:
  
  Returns:
    NoneType
  """
  d_logs = globals.gameState["logs"]
  length = len(d_logs["log_list"])
  offy = 0
  for i in range(length):
    pen.draw_text(
      d_logs["log_list"][-(i + 1)]["text"],
      d_logs["font"],
      d_logs["x"],
      d_logs["y"] + offy,
      globals.COLOR_WHITE,
      pen.TEXT_ALIGN_LEFT
    )
    offy -= d_logs["font"]["size"]