#Projet : Grow-a-Garden
#Auteurs : Marc-Daniel DALEBA

"""

Grow-a-Garden
Copyright (C) 2026 Marc-Daniel DALEBA & Lucas LALLEMAND
Licensed under the GNU General Public License v3 (GPL-3.0)

FILE textures.py
AUTHOR Marc-Daniel DALEBA
DATE 2026-01-28
DESCRIPTION
  Fonctions liées aux textures

"""

import pygame
import globals
import math
import util
import fault

EXTRA_TEMPERATURE_NO = util.reset(0)
EXTRA_STAR_EVENT     = util.inc()

def new(rain_intensity, wind_speed, storm_rate, temperature, duration, extra):
  """
  Crée un dictionnaire d'événement.
  
  Args:
    rain_intensity (float) : intensité maximale de la pluie
    wind_speed (float) : vitesse maximale du vent
    storm_rate (float) : fréquence maximale de l'orage
    temperature (int/float) : température maximale de l'événement
    duration (int) : durée de l'événement
    extra (list) : liste de comportements en plus.
  
  Returns:
    dictionnaire d'événement
  """
  d_weather = globals.gameState["weather"]
  event = {
    "rain_intensity": rain_intensity,
    "wind_speed": wind_speed,
    "storm_rate": storm_rate,
    "temperature": temperature,
    "extra": extra,       # Liste de comportements spéciaux
    "duration": duration, # Durée en jours
    "timer": 0,           # Chronomètre
    "base": {             # Paramètres de base sauvegardés
      "rain_intensity": d_weather["rain_intensity"],
      "wind_speed": d_weather["wind_speed"],
      "storm_rate": d_weather["storm_rate"],
      "temperature": d_weather["temperature"],
    }
  }
  return event

SHARP_FACTOR     = 3
SMOOTHING_FACTOR = 0.3

def smooth_cycle(mini, maxi, t, tmax):
  """
  Fonction outil pour calculer progressivement la météo.
  
  Args:
    mini (float) : valeur minimale
    maxi (float) : valeur maximale
    t (float) : temps t
    tmax (float) : temps t maximale
  
  Returns:
    float
  """
  ret = abs(math.sin(t * math.pi / tmax))
  ret = util.smin(ret * SHARP_FACTOR, 1, SMOOTHING_FACTOR)
  ret = max(0, ret) * (maxi - mini) + mini
  return ret

def update(event):
  """
  Met à jour un événement.
  
  Args:
    event : événement à mettre à jour
  
  Returns:
    tuple[dictionnaire d'événement, bool] :
      dictionnaire d'événement : valeur de l'événement à ce moment
      bool : False si l'événement est terminé
             True sinon
  """
  d_weather = globals.gameState["weather"]
  ret = {}
  t = event["timer"]
  base = event["base"]
  event["timer"] += 1 / globals.FRAMES_PER_DAY
  if event["timer"] >= event["duration"]:
    ret["wind_speed"] = base["wind_speed"]
    ret["temperature"] = base["temperature"]
    ret["rain_intensity"] = base["rain_intensity"]
    ret["storm_rate"] = base["storm_rate"]
    return ret, False # l'événement est fini
  
  ret["wind_speed"]     = smooth_cycle(base["wind_speed"], event["wind_speed"], t, event["duration"])
  ret["temperature"]    = smooth_cycle(base["temperature"], event["temperature"], t, event["duration"])
  ret["rain_intensity"] = smooth_cycle(base["rain_intensity"], event["rain_intensity"], t, event["duration"])
  ret["storm_rate"]     = smooth_cycle(base["storm_rate"], event["storm_rate"], t, event["duration"])
  
  # variation
  # pas de variation pour ["wind_speed"] pour des raisons d'affichage
  if base["rain_intensity"] > 0: ret["rain_intensity"] += util.random_float(2) / 10
  if base["storm_rate"] > 0:     ret["storm_rate"] += util.random_float(2) / 10
  
  if EXTRA_TEMPERATURE_NO in event["extra"]:
    ret["temperature"] = d_weather["temperature"]
  return ret, True