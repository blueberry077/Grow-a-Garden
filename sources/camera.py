#Projet : Grow-a-Garden
#Auteurs : Marc-Daniel DALEBA

"""

Grow-a-Garden
Copyright (C) 2026 Marc-Daniel DALEBA & Lucas LALLEMAND
Licensed under the GNU General Public License v3 (GPL-3.0)

FILE camera.py
AUTHOR Marc-Daniel DALEBA
DATE 2026-01-26
DESCRIPTION
  Fonctions liées à la caméra

"""

import pygame
import globals
import util

"""
Type de données:
dictionnaire caméra:
  "relx" (int) : position relative x du centre de la caméra
  "rely" (int) : position relative y du centre de la caméra
  "x" (int) : position monde x du coin haut gauche
  "y" (int) : position monde y du coin haut gauche
  "worldw" (int) : largeur du monde
  "worldh" (int) : hauteur du monde
  "clipw" (int) : largeur du clip plane
  "cliph" (int) : hauteur du clip plane
"""

def init(x, y):
  """
  Initialise le *dictionnaire caméra "camera" dans la variable
  d'état global.
  
  Args:
    x (int) : position relative x de la caméra
    y (int) : position relative y de la caméra
  
  Returns:
    NoneType
  
  Notes:
    la position (0, 0) est le centre du monde.
  """
  # clipw et cliph doivent être assignées avec `set_clip_plane()`
  camera = {
    "relx": x,
    "rely": y,
    "x": 0,
    "y": 0,
    "worldw": 0, # largeur du monde
    "worldh": 0, # hauteur du monde
    "clipw":  0, # largeur du clip plane
    "cliph":  0, # hauteur du clip plane
  }
  globals.gameState["camera"] = camera

def set_pos(x, y):
  """
  Définit la position relative de la caméra.
  
  Args:
    x (int) : nouvelle position relative x de la caméra
    y (int) : nouvelle position relative y de la caméra
  
  Returns:
    NoneType
  """
  d_camera = globals.gameState["camera"]
  half_world = (d_camera["worldw"] / 2, d_camera["worldh"] / 2)
  half_clip = (d_camera["clipw"] / 2, d_camera["cliph"] / 2)
  
  d_camera["relx"] = x
  d_camera["rely"] = y
  d_camera["x"] = half_world[0] + x - half_clip[0]
  d_camera["y"] = half_world[1] + y - half_clip[1]

def set_world(width, height):
  """
  Définit la taille du monde.
  
  Args:
    width (int) : nouvelle taille du monde
    height (int) : nouvelle taille du monde
  
  Returns:
    NoneType
  """
  globals.gameState["camera"]["worldw"] = width
  globals.gameState["camera"]["worldh"] = height

def set_clip_plane(clipw, cliph):
  """
  Définit la taille de la clip plane.
  
  Args:
    width (int) : nouvelle taille du monde
    height (int) : nouvelle taille du monde
  
  Returns:
    NoneType
  """
  d_camera = globals.gameState["camera"]
  d_camera["clipw"] = clipw
  d_camera["cliph"] = cliph
  # `set_pos()` juste pour mettre à jour d_camera["x"] et d_camera["y"]
  set_pos(d_camera["relx"], d_camera["rely"])

def apply_x(x):
  """
  Applique la position x de la caméra à une position x en position monde.
  
  Args:
    x (float/int) : la position x du point en position monde
  
  Returns:
    (int/float) : position x en position monde
  """
  return x - globals.gameState["camera"]["x"]

def apply_y(y):
  """
  Applique la position y de la caméra à une position y en position monde.
  
  Args:
    y (float/int) : la position y du point en position monde
  
  Returns:
    (int/float) : position y en position monde
  """
  return y - globals.gameState["camera"]["y"]

def in_clip_plane(x, y):
  """
  Retoune si un point est dans un clip plane.
  
  Args:
    x (float/int) : la position x du point en position monde
    y (float/int) : la position y du point en position monde
  
  Returns:
    bool : True si la les coordonnéess sont dans la clip plane
           False sinon
  """
  d_camera = globals.gameState["camera"]
  cam_clipw = d_camera["clipw"] + globals.CAMERA_2PADDING
  cam_cliph = d_camera["cliph"] + globals.CAMERA_2PADDING
  new_x = apply_x(x)
  new_y = apply_y(y)

  if new_x < -globals.CAMERA_PADDING or new_x > cam_clipw:
    return False
    
  if new_y < -globals.CAMERA_PADDING or new_y > cam_cliph:
    return False
  return True
