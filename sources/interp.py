#Projet : Grow-a-Garden
#Auteurs : Marc-Daniel DALEBA

"""

Grow-a-Garden
Copyright (C) 2026 Marc-Daniel DALEBA & Lucas LALLEMAND
Licensed under the GNU General Public License v3 (GPL-3.0)

FILE interp.py
AUTHOR Marc-Daniel DALEBA
DATE 2026-02-15
DESCRIPTION
  Fonctions liées aux animations
  et interpolations.

"""

import globals
import util

"""
Type de données:
dictionnaire d'interpolation:
  "start" (int/float) : valeur de départ
  "diff" (int/float) : différence entre la valeur d'arrivée et la valeur de départ
  "timer" (int) : chronomètre pour l'animation
  "duration" (int) : durée de l'interpolation (en frames)
  "type" (int) : type de l'interpolation
"""

TYPE_LINEAR       = util.reset(0)
TYPE_EASEOUTCUBIC = util.inc()
TYPE_EASEOUTEXPO  = util.inc()

def new(start, target, duration, type):
  """
  Définit une interpolation.
  
  Args:
    start (int/float) :  valeur de départ
    target (int/float) : valeur d'arrivée
    duration (int) : durée de l'animation en frames
    type (int) : type de l'interpolation
      exemple: TYPE_LINEAR, TYPE_EASEOUTCUBIC, ...
  
  Returns:
    dictionnaire d'interpolation
  """
  inter = {
    "start":    start,
    "diff":     target - start,
    "timer":    0,
    "duration": duration,
    "type":     type,
  }
  return inter

def update(value, inter):
  """
  Met à jour un dictionnaire d'interpolation et renvoie
  la valeur à cette instant.
  
  Args:
    value (int/float) : valeur de base
    inter (dictionnaire d'interpolation) : information de l'interpolation
  
  Returns:
    tuple[int/float, bool] :
      int/float : nouvelle valeur
      bool : False si l'interpolation est terminée sinon True
  """
  # met à jour une interpolation
  if inter == None:
    return value, False
  
  t = inter["timer"] / inter["duration"]
  if inter["type"] == TYPE_LINEAR:       res = inter["start"] + util.easeLinear(t) * inter["diff"]
  if inter["type"] == TYPE_EASEOUTCUBIC: res = inter["start"] + util.easeOutCubic(t) * inter["diff"]
  if inter["type"] == TYPE_EASEOUTEXPO:  res = inter["start"] + util.easeOutExpo(t) * inter["diff"]
  done = False
  
  # vérifier si l'interpolation est terminée
  inter["timer"] += 1
  if inter["timer"] >= inter["duration"]:
    done = True
  
  return res, done