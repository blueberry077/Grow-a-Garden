#Projet : Grow-a-Garden
#Auteurs : Marc-Daniel DALEBA

"""

Grow-a-Garden
Copyright (C) 2026 Marc-Daniel DALEBA & Lucas LALLEMAND
Licensed under the GNU General Public License v3 (GPL-3.0)

FILE engine.py
AUTHOR Marc-Daniel DALEBA
DATE 2026-01-25
DESCRIPTION
  Fonctions liées à la fenêtre Pygame et
  à la boucle principale.

"""

import util
import time
import pygame
import globals
import pen

def init(title):
  """
  Initialise pygame et la fenêtre du jeu.
  
  Args:
    title (str) : titre de la fenêtre.
  
  Returns:
    NoneType
  """
  # récuper la taille de la fenêtre des configurations
  width = globals.gameState["configs"]["Longueur initiale"]
  height = globals.gameState["configs"]["Hauteur initiale"]
  
  pygame.init()
  globals.gameState["title"] = title
  globals.gameState["resized"] = False # notifie si la fenêtre a été redimensionnée
  
  # activer le plein écran
  if globals.gameState["configs"]["Plein ecran"] == 0:
    globals.gameState["screen"] = pygame.display.set_mode((width, height), pygame.RESIZABLE)
  else:
    globals.gameState["screen"] = pygame.display.set_mode((0, 0), pygame.FULLSCREEN) # en fullscreen
  
  size = pygame.display.get_surface().get_size()
  globals.gameState["width"], globals.gameState["height"] = size
  # globals.gameState["transparent_layer"] = pygame.Surface(size)
  # globals.gameState["transparent_layer"].set_alpha(128)
  
  icon = pygame.image.load(util.rel_path(["..", "data", "images", "icon.png"]))
  pygame.display.set_icon(icon)
  pygame.display.set_caption(title)
  
  globals.gameState["clock"] = pygame.time.Clock()
  globals.gameState["speed"] = globals.INI_SPEED # vitesse du jeu (1=normal)
  globals.gameState["framecount"] = 0      # nombre de frames écoulés (utilisé pour les animations, etc)
  globals.gameState["framecount_real"] = 0 # le vrai nombre de frames écoulés

def close():
  """
  Ferme Pygame.
  
  Args:
  
  Returns:
    NoneType
  """
  pygame.quit()

def update():
  """
  Met à jour Pygame.
  
  Args:
  
  Returns:
    NoneType
  """
  # Afficher le calque de transparence
  # pen.blit(globals.gameState["transparent_layer"], 0, 0)
  pygame.display.flip()
  
  # mettre à jour la taille de la fenêtre
  globals.gameState["resized"] = False
  new_size = pygame.display.get_surface().get_size()
  old_size = (globals.gameState["width"], globals.gameState["height"])
  if new_size != old_size:
    # dit que la fenêtre a été redimensionnée
    globals.gameState["resized"] = True
    # globals.gameState["transparent_layer"] = pygame.Surface(new_size, pygame.SRCALPHA)
    # globals.gameState["transparent_layer"].set_alpha(128)
  
  globals.gameState["width"], globals.gameState["height"] = new_size
  
  # incrémenter les compteurs
  globals.gameState["framecount"] =         \
    (globals.gameState["framecount"] + 1) % \
    globals.MAX_UINT32

def quit():
  """
  Permet de quitter la boucle principale.
  
  Args:
  
  Returns:
    NoneType
  """
  globals.gameState["running"] = False
  globals.gameState["scene_id"] = -1