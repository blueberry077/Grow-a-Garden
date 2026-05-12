#Projet : Grow-a-Garden
#Auteurs : Marc-Daniel DALEBA

"""

Grow-a-Garden
Copyright (C) 2026 Marc-Daniel DALEBA & Lucas LALLEMAND
Licensed under the GNU General Public License v3 (GPL-3.0)

FILE parts.py
AUTHOR Marc-Daniel DALEBA
DATE 2026-01-25
DESCRIPTION
  Fonctions liées aux particules et effets visuels.

"""

import pygame
import globals
import util
import textures
import pen

"""
Type de données:
dictionnaire de particule:
  "x" (int/float) : position x de la particule
  "y" (int/float) : position y de la particule
  "timer" (int) : chronomètre pour les événements liées à la particule
  "type" (int) : type de la particule
  "vars" (dict) : liste de variables propres à la particule
"""

# Types de particules
TYPE_FLAKE = util.reset(0)
TYPE_DROP  = util.inc()
TYPE_STAR  = util.inc()

# Textures si nécessaire
TEXTURE_STAR = util.reset(0)
images = {}

def init():
  """
  Initialise les resources des particules.
  
  Args:
  
  Returns:
    NoneType
  """
  pass

def new(x, y, type):
  """
  Crée une particule générale.
  
  Args:
    x (int/float) : position x de la particule
    y (int/float) : position y de la particule
    type (int) : type de la particule
      exemple: TYPE_FLAKE, TYPE_DROP, TYPE_STAR
  
  Returns:
    dictionnaire de particule
  """
  particule = {
    "x": x,       # position x de la particule
    "y": y,       # position y de la particule
    "timer": 0,   # timer pour événements
    "type": type, # type de la particule
    "vars": {}    # liste de variables
  }
  return particule

def update(particule):
  """
  Met à jour une particule selon son type.
  
  Args:
    particule (dictionnaire de particule) : particule à mettre à jour
  
  Returns:
    int : 0 si particule toujours active
         -1 si la particule est morte
  """
  tp = particule["type"]
  particule["timer"] += 1
  if tp == TYPE_FLAKE:  return update_flake(particule)
  elif tp == TYPE_DROP: return update_drop(particule)
  elif tp == TYPE_STAR: return update_star(particule)

def draw(particule):
  """
  Affiche une particule selon son type.
  
  Args:
    particule (dictionnaire de particule) : particule à afficher
  
  Returns:
    NoneType
  """
  tp = particule["type"]
  if tp == TYPE_FLAKE:  draw_flake(particule)
  elif tp == TYPE_DROP: draw_drop(particule)
  elif tp == TYPE_STAR: draw_star(particule)

# FLOCON DE NEIGE

FLAKE_VAR_SIZE       = util.reset(0)
FLAKE_VAR_FALL_SPEED = util.inc()

def new_flake(x, y, size):
  """
  Crée une nouvelle particule de flocon de neige.
  
  Args:
    x (int/float) : position x de la particule
    y (int/float) : position y de la particule
    size (int/float) : taille du flocon
  
  Returns:
    dictionnaire de particule
  """
  pt = new(x, y, TYPE_FLAKE)
  pt["vars"][FLAKE_VAR_SIZE] = size
  pt["vars"][FLAKE_VAR_FALL_SPEED] = globals.G_ACCELERATION * size / 10
  return pt

def update_flake(pt):
  """
  Met à jour une particule de flocon de neige.
  
  Args:
    pt (dictionnaire de particule) : particule de flocon de neige
  
  Returns:
    int : 0 si la particule toujours active
         -1 si la particule est morte
  """
  d_weather = globals.gameState["weather"]
  width = globals.gameState["width"]
  height = globals.gameState["height"]
  
  if d_weather["temperature"] > 0:
    pt["vars"][FLAKE_VAR_SIZE] -= 0.05
  
  if pt["vars"][FLAKE_VAR_SIZE] <= 0:
    return -1
  
  pt["x"] += d_weather["wind_speed"] * 10
  pt["y"] += pt["vars"][FLAKE_VAR_FALL_SPEED]
  if pt["x"] >= width + 5:
    pt["x"] = -5
    
  if pt["y"] >= height + 5:
    return -1 # fin de vie de la particule
    
  return 0

def draw_flake(pt):
  """
  Affiche la particule de flocon de neige.
  
  Args:
    pt (dictionnaire de particule) : particule de flocon de neige
  
  Returns:
    NoneType
  """
  pen.draw_circle(
    pt["x"] + util.sin_deg(pt["timer"]) * 5.0,
    pt["y"],
    pt["vars"][FLAKE_VAR_SIZE],
    globals.COLOR_WHITE
  )

# GOUTTE DE PLUIE

DROP_VAR_FALL_SPEED = util.reset(0)

def new_drop(x, y):
  """
  Crée une nouvelle particule de goutte de pluie.
  
  Args:
    x (int/float) : position x de la particule
    y (int/float) : position y de la particule
  
  Returns:
    dictionnaire de particule
  """
  pt = new(x, y, TYPE_DROP)
  pt["vars"][DROP_VAR_FALL_SPEED] = globals.G_ACCELERATION * 3
  return pt

def update_drop(pt):
  """
  Met à jour une particule de goutte de pluie.
  
  Args:
    pt (dictionnaire de particule) : particule de goutte de pluie
  
  Returns:
    int : 0 si la particule toujours active
         -1 si la particule est morte
  """
  d_weather = globals.gameState["weather"]
  width = globals.gameState["width"]
  height = globals.gameState["height"]
  
  angle = d_weather["wind_speed"] * 20
  pt["x"] += util.cos_deg(-90 + angle) * 50
  pt["y"] += pt["vars"][DROP_VAR_FALL_SPEED]
  if pt["y"] >= height + 50:
    return -1
  return 0

def draw_drop(pt):
  """
  Affiche la particule de goutte de pluie.
  
  Args:
    pt (dictionnaire de particule) : particule de goutte de pluie
  
  Returns:
    NoneType
  """
  d_weather = globals.gameState["weather"]
  angle = d_weather["wind_speed"] * 30
  pen.draw_line(
    pt["x"],
    pt["y"],
    pt["x"] + util.cos_deg(-90 - angle) * 50,
    pt["y"] + util.sin_deg(-90 - angle) * 50,
    5.0,
    globals.COLOR_RAIN
  )

# ETOILE

STAR_VAR_FALL_SPEED = util.reset(0)
STAR_VAR_TARGET_Y   = util.inc()

def new_star(x, y, targety):
  """
  Crée une nouvelle particule d'étoile.
  
  Args:
    x (int/float) : position x de la particule
    y (int/float) : position y de la particule
    targety (int/float) : position y cible de l'étoile
  
  Returns:
    dictionnaire de particule
  """
  pt = new(x, y, TYPE_STAR)
  pt["vars"][STAR_VAR_FALL_SPEED] = 5
  pt["vars"][STAR_VAR_TARGET_Y] = targety
  return pt

def update_star(pt):
  """
  Met à jour une particule d'étoile.
  
  Args:
    pt (dictionnaire de particule) : particule d'étoile
  
  Returns:
    int : 0 si la particule toujours active
         -1 si la particule est morte
  """
  pt["x"] -= pt["vars"][STAR_VAR_FALL_SPEED]
  pt["y"] += pt["vars"][STAR_VAR_FALL_SPEED]
  if pt["y"] >= pt["vars"][STAR_VAR_TARGET_Y]:
    return -1
  return 0

def draw_star(pt):
  """
  Affiche la particule d'étoile.
  
  Args:
    pt (dictionnaire de particule) : particule d'étoile
  
  Returns:
    NoneType
  """
  pen.draw_texture(
    images[TEXTURE_STAR],
    pt["x"],
    pt["y"]
  )