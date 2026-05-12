#Projet : Grow-a-Garden
#Auteurs : Marc-Daniel DALEBA, Lucas LALLEMAND 

"""

Grow-a-Garden
Copyright (C) 2026 Marc-Daniel DALEBA & Lucas LALLEMAND
Licensed under the GNU General Public License v3 (GPL-3.0)

FILE weather.py
AUTHOR Marc-Daniel DALEBA, Lucas LALLEMAND
DATE 2026-01-26
DESCRIPTION
  Fonctions liées à la météo

"""

import pygame

import globals
import audioMgr
import util
import random
import pen
import date
import parts
import event

"""
structure de données:
dicitionnaire de weather = {
    wind_speed (float) : vitesse du vent (0=min->1=max),
    rain_intensity (float) : intensité de la pluie (0->1),
    temperature (float) : température (en °C),,
    storm_rate (float) : fréquence d'éclair,
    storm_timer (int) : temps avant l'apparition d'un nouvel éclair,
    spawn_rate (int) : nouvelle particule par frame,
    event (bool)           globals.NO_EVENT,
    timer (int) :  timer lié aux événements,
    last_season (int) : dernière saison (ici pour être sauvegardée),
    seasons (list) : informations sur les saisons,
}
"""

METEO_MAX_PARTICULES = 100
particules = []
particules_pos = []  # particules pour météo
particules_info = [] # infos pour les particules météos (dépend de la mété)

TEMP_WINTER_INI = 4
TEMP_SUMMER_INI = 22
TEMP_SPRING_INI = 16
TEMP_FALL_INI   = 12

def init():
  '''
  Initialise les climats et la météo.
  
  Args:
  
  Returns:
      NoneType
  '''
  global particules
  # ces variables permettent de simuler plusieurs climats et météos:
  #   - Rien
  #   - Vents Faibles/Violents (wind_speed)
  #   - Pluie Calme/Forte (rain_intensity)
  #   - Orage + Foudre (storm_lightning_rate)
  #   - Neige (rain_intensity + temperature < 0°C)
  #   - Sécheresse (soil_moisture~0.1 + temperature > 25°C)
  weather = {
    "wind_speed":           0.1, # vitesse du vent (0=min->1=max)
    "rain_intensity":       0.0,  # intensité de la pluie (0->1)
    "temperature":          0.0,  # température (en °C) (float)
    "storm_rate":           0.0,  # fréquence d'éclair
    "storm_timer":          0,    # temps avant l'apparition d'un nouvel éclair
    "spawn_rate":           0,    # nouvelle particule par frame
    "event":                globals.NO_EVENT,
    "timer":                0,    # timer lié aux événements
    "last_season":          0,    # dernière saison (ici pour être sauvegardée)
    "seasons": [                  # informations sur les saisons
      [TEMP_WINTER_INI, 31 + 31 + 28, -3],
      [TEMP_SPRING_INI, 31 + 30 + 31,  2],
      [TEMP_SUMMER_INI, 30 + 31 + 31,  4],
      [TEMP_FALL_INI,   30 + 31 + 30, -2],
    ],
  }
  globals.gameState["weather"] = weather
  init_particule_pos()

def get_current_season(day):
  '''
  Obtenir la saison actuelle en fonction d'un jour donné.
  
  Args:
      days (int) : jour
    
  Returns:
      tuple[int, int] : indice de saison, nombre de jour de cette saison
  '''
  d_weather = globals.gameState["weather"]
  num_days = 0
  season_idx = 0
  if day >= num_days: # Hiver
    num_days += d_weather["seasons"][0][1]
    season_idx = 0
  
  if day >= num_days: # Printemps
    num_days += d_weather["seasons"][1][1]
    season_idx = 1
  
  if day >= num_days: # Eté
    num_days += d_weather["seasons"][2][1]
    season_idx = 2
  
  if day >= num_days: # Automne
    num_days += d_weather["seasons"][3][1]
    season_idx = 3
    
  num_days -= d_weather["seasons"][season_idx][1]
  return season_idx, num_days

def create_wind_event(wind_speed, duration):
  '''
  Créer l'évenement de vent.
  
  Args:
      wind_speed (float) :  vitesse du vent [0;1].
      duration (int) : Durée en jours. 
    
  Returns:
      NoneType
  '''
  globals.gameState["weather"]["event"] = event.new(
    0.0, wind_speed, 0.0, -67, duration,
    [event.EXTRA_TEMPERATURE_NO]
  )

def create_rain_event(rain_intensity, wind_speed, duration):
  '''
  Créer l'évenement de pluie.
  
  Args:
      wind_speed (float) : vitesse du vent [0;1].
      rain_intensity (float) : intensité de la pluie [0;1].
      duration (int) : Durée en jours.
    
  Returns:
      NoneType
  '''
  # pluie/neige en fonction de la température
  globals.gameState["weather"]["event"] = event.new(
    rain_intensity, wind_speed, 0.0, -67, duration,
    [event.EXTRA_TEMPERATURE_NO]
  )

def create_storm_event(rain_intensity, wind_speed, storm_rate, duration):
  '''
  Créer l'évenement d'orage.
  
  Args:
      wind_speed (float) : vitesse du vent [0;1].
      rain_intensity (float) : intensité de la pluie [0;1].
      storm_rate (float) : fréquence d'éclair,
      duration (int) : Durée en jours.
    
  Returns:
      NoneType
  '''
  # pluie/neige en fonction de la température
  globals.gameState["weather"]["event"] = event.new(
    rain_intensity, wind_speed, storm_rate, -67, duration,
    [event.EXTRA_TEMPERATURE_NO]
  )

last_day = 0
def update_weather_date():
  '''
  Met à jour la date de la météo.
  
  Args:
      
  Returns:
      NoneType
  '''
  global last_day
  d_date = globals.gameState["date"]
  d_weather = globals.gameState["weather"]
  
  day = (globals.gameState["date"]["day_continue"] - 11) % date.get_year_days()
  season_idx, num_days = get_current_season(day)
  if season_idx != d_weather["last_season"]:
    d_weather["seasons"][d_weather["last_season"]][0] += \
      d_weather["seasons"][d_weather["last_season"]][2]
    d_weather["last_season"] = season_idx
  
  # Mettre à jour la température
  temperature = util.smoothstep_f(
    (day-num_days)/d_weather["seasons"][season_idx][1],
    d_weather["seasons"][season_idx][0],
    d_weather["seasons"][(season_idx + 1) % 4][0]
  )
  d_weather["temperature"] = temperature

  # Commencer à événement aléatoirement
  if last_day != d_date["day"]:
    last_day = d_date["day"]
    
    r = util.rand() % 100
    if r <= 5: # pas d'évent tous les jours
      if d_weather["event"] == globals.NO_EVENT:
        # événement en fonction de la saison actuelle (au début de l'événement)
        variation = util.rand() % 10
        r = util.rand() % 100
        a = 0.1 + util.random_float_positive(2)
        b = 0.1 + util.random_float_positive(2)
        c = 0.1 + util.random_float_positive(2) / 3
        if r > 20 and r <= 65:
          create_rain_event(a, b, 30 + variation)
        if r <= 20:
          create_storm_event(a, b, c, 30 + variation)

thunder_sound_timer = -1
storm_spawn_timer = 0
storm_spawn_duration = 0
def update_weather_particules():
  '''
  Met à jour les particules de la météo.
  
  Args:
      
  Returns:
      NoneType
  '''
  global storm_spawn_timer
  global thunder_sound_timer
  global storm_spawn_duration
  d_weather = globals.gameState["weather"]
  width = globals.gameState["width"]
  height = globals.gameState["height"]

  if d_weather["storm_rate"] > 0:
    d_weather["storm_timer"] -= 1
    if d_weather["storm_timer"] <= 0:
      storm_spawn_duration = 15
      storm_spawn_timer = storm_spawn_duration
      offset = util.rand() % int(60 * 5 * (1.0 - d_weather["storm_rate"]))
      storm_timer = util.sec2fr(3) + (60 * 20 * (1 - d_weather["storm_rate"])) + offset
      d_weather["storm_timer"] = storm_timer
      thunder_sound_timer = util.sec2fr(util.rand() % 3) # 0 à 2 secondes

  if storm_spawn_timer > 0:
    storm_spawn_timer -= 1

  if thunder_sound_timer > 0:
    thunder_sound_timer -= 1
    
  if thunder_sound_timer == 0:
    audioMgr.play_sound(audioMgr.SOUND_THUNDER)
    thunder_sound_timer = -1

  # Mettre à jour les particules
  if d_weather["temperature"] <= 0:
    # NEIGE
    spawn_rate = d_weather["rain_intensity"]
    d_weather["spawn_rate"] += spawn_rate
    for i in range(int(d_weather["spawn_rate"])):
      x = (util.rand() % width) - d_weather["wind_speed"] * 5
      particules.append(parts.new_flake(x, -5, random.randint(2, 5)))
  else:
    # PLUIE
    spawn_rate = d_weather["rain_intensity"]
    d_weather["spawn_rate"] += spawn_rate
    for i in range(int(d_weather["spawn_rate"])):
      x = (util.rand() % width) - (width / 4) * d_weather["wind_speed"]
      particules.append(parts.new_drop(x, -5))
  # spawn_rate = 0.5 -> 0.5
  # spawn_rate = 1.7 -> 0.7
  # spawn_rate = 5.2 -> 0.2
  if d_weather["spawn_rate"] > 1:
    d_weather["spawn_rate"] -= int(d_weather["spawn_rate"])

  # mettre à jour les particules météos
  indices_dead = [] # indices des particules à supprimer
  for i in range(len(particules)):
    res = parts.update(particules[i])
    if res < 0:
      indices_dead.append(i)
  
  indices_shift = 0
  for i in indices_dead:
    particules.pop(i - indices_shift)
    indices_shift += 1

start_rain_sound_effect = True
def update_weather_event():
  '''
  Met à jour l'évenement météo.
  
  Args:
      
  Returns:
      NoneType
  '''
  # mettre à jour l'événement météo
  global start_rain_sound_effect
  d_weather = globals.gameState["weather"]
  
  if d_weather["event"] != globals.NO_EVENT:
    state_event, state = event.update(d_weather["event"])
    d_weather["rain_intensity"] = state_event["rain_intensity"]
    d_weather["wind_speed"] = state_event["wind_speed"]
    d_weather["storm_rate"] = state_event["storm_rate"]
    d_weather["temperature"] = state_event["temperature"]
    
    # mettre à jour le son de la pluie
    if start_rain_sound_effect: # est-ce la première fois qu'on commence le son de la pluie?
      audioMgr.play_sound_loop(audioMgr.SOUND_RAIN)
      start_rain_sound_effect = False
    audioMgr.set_volume_sound(audioMgr.SOUND_RAIN, d_weather["rain_intensity"] / 5)
    
    if state == False:
      d_weather["event"] = globals.NO_EVENT

def update():
  '''
  Met à jour les particules, la météo et l'événement actuel.
  
  Args:
      
  Returns:
      NoneType
  '''
  d_weather = globals.gameState["weather"]
  d_weather["timer"] += 1

  # redéfinis les particules si la fenêtre est redimensionnée
  if globals.gameState["resized"]:
    init_particule_pos()

  update_weather_particules()
  update_weather_date()
  update_weather_event()

def init_particule_pos():
  '''
  Initialise la position et informations supplémentaires pour les particules de neige et de pluie.
  
  Args:
      
  Returns:
      NoneType
  '''
  global particules
  d_weather = globals.gameState["weather"]
  width = globals.gameState["width"]
  height = globals.gameState["height"]
  
  # initialiser la position et infomation supplémentaire pour les particules
  particule_count = len(particules)
  particules.clear()
  for i in range(int(particule_count)):
    if d_weather["temperature"] <= 0:
      # NEIGE
      x = random.randint(0, width) - d_weather["wind_speed"] * 5
      y = random.randint(0, height)
      particules.append(parts.new_flake(x, y, random.randint(2, 5)))
    else:
      # PLUIE
      x = random.randint(0, width) - (width / 4) * d_weather["wind_speed"]
      y = random.randint(0, height)
      particules.append(parts.new_drop(x, y))

def draw():
  '''
  Affiche les particules et l'éclair.
  
  Args:
      
  Returns:
      NoneType
  '''
  # afficher l'éclair
  # storm_spawn_duration est divisé en deux avec globals.STORM_SECOND_OFFSET=4?
  if (globals.gameState["weather"]["storm_rate"] > 0):
    if (storm_spawn_timer < (storm_spawn_duration/2)-2 or \
       storm_spawn_timer >= (storm_spawn_duration/2)+2) and \
       storm_spawn_timer > 0:
      pen.draw_rectangle_fill(
        0,
        0,
        globals.gameState["width"],
        globals.gameState["height"],
        0.0,
        globals.COLOR_STORM
      )
    
  # afficher les particules météos
  for pt in particules:
    parts.draw(pt)