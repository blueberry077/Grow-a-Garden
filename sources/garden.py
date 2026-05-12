#Projet : Grow-a-Garden
#Auteurs : Marc-Daniel DALEBA

"""

Grow-a-Garden
Copyright (C) 2026 Marc-Daniel DALEBA & Lucas LALLEMAND
Licensed under the GNU General Public License v3 (GPL-3.0)

FILE garden.py
AUTHOR Marc-Daniel DALEBA
DATE 2026-01-26
DESCRIPTION
  Fonctions liées au jardin

"""

import pygame

import globals
import util
import font
import pen
import plant
import player
import camera

"""
Type de données:
dictionnaire jardin:
  "width" (int) : largeur du jardin (en tuiles)
  "height" (int) : hauteur du jardin (en tuiles)

  "tiles" (list[list[int/object]]) : grille représentant les emplacements du jardin
    chaque case contient soit:
      - globals.NO_PLANT : aucune plante
      - un dictionnaire de plante

  # environnement
  "level" (float) : niveau de difficulté global du jardin
  "wind_level" (float) : intensité du vent affectant les plantes
  "rain_level" (float) : intensité de la pluie
  "temp_level" (float) : niveau de température (chaud + / froid -)

  # temps
  "timer" (int) : compteur global du jardin (en frames) pour les événements environnementaux
"""

debug_font = None
def init():
  """
  Initialise le dictionnaire jardin "garden" dans la variable d'état global.
  
  Args:
  
  Returns:
    NoneType
  """
  global debug_font
  debug_font = font.new_sysfont("Arial", 10)
  
  garden = {
    "width": globals.GARDEN_WIDTH,
    "height": globals.GARDEN_HEIGHT,
    "tiles": [
      [globals.NO_PLANT for x in range(globals.GARDEN_WIDTH)] \
        for y in range(globals.GARDEN_HEIGHT)
      ],
    "level": 0, # niveau de difficulté
    "wind_level": 0, # niveau de vent
    "rain_level": 0, # niveau de pluie
    "temp_level": 0, # niveau de température
    "timer": 0,
  }
  globals.gameState["garden"] = garden

def get_plant_count():
  """
  Renvoie le nombre de plantes dans la jardin.
  
  Args:
  
  Returns:
    int
  """
  counter = 0
  for row in globals.gameState["garden"]["tiles"]:
    for p in row:
      if p != globals.NO_PLANT:
        counter += 1
  return counter

def get_plant(gx, gy):
  """
  Retourne le dictionnaire de plante de la plante située aux indices (`gx`, `gy`)
  
  Args:
    gx (int) : indice en x de la plante dans le jardin
    gy (int) : indice en y de la plante dans le jardin
  
  Returns:
    dictionnaire plante
  """
  return globals.gameState["garden"]["tiles"][gy][gx]

def get_plant_world_position(gx, gy):
  """
  Renvoie la position monde d'une plante.
  
  Args:
    gx (int) : indice en x de la plante dans le jardin
    gy (int) : indice en y de la plante dans le jardin
  
  Returns:
    tuple[float, float] : coordonnées monde x, y de la plante
  """
  garden_w = globals.GARDEN_WIDTH-1
  garden_h = globals.GARDEN_HEIGHT-1
  x = (gx - garden_w/2) * globals.PLANT_SPACE_X
  y = (gy - garden_h/2) * globals.PLANT_SPACE_Y
  return x, y

def harvest_plant(gx, gy):
  """
  Cette fonction s'occupe de tout ce qui se passe lorsqu'une plante
  est récoltée.
  
  Args:
    gx (int) : indice en x de la plante dans le jardin
    gy (int) : indice en y de la plante dans le jardin
  
  Returns:
    int : montant à obtenir
  """
  p_plant = globals.gameState["garden"]["tiles"][gy][gx]
  if p_plant["growth"] == globals.PLANT_GROWTH_MAX:
    p_plant["production_timer"] = 0
    p_plant["growth"] = 0
    return 1 # prix de vente
  return 0

def get_price(gx, gy):
  """
  Renvoie le prix de vente d'une plante.
  
  Args:
    gx (int) : indice en x de la plante dans le jardin
    gy (int) : indice en y de la plante dans le jardin
  
  Returns:
    float : prix de vente
  """
  p_plant = globals.gameState["garden"]["tiles"][gy][gx]
  base = 5
  base += p_plant["fire_resistance"] * 5.0
  base += p_plant["water_retention"] * 5.0
  base += p_plant["flexibility"] * 5.0
  base += p_plant["cold_resistance"] * 5.0
  return base

def remove_plant(gx, gy):
  """
  Supprime une plante du jardin.
  
  Args:
    gx (int) : indice en x de la plante dans le jardin
    gy (int) : indice en y de la plante dans le jardin
  
  Returns:
    NoneType
  """
  globals.gameState["garden"]["tiles"][gy][gx] = globals.NO_PLANT

def draw():
  """
  Affiche le jardin. (bordure rouge, grille et plantes)
  
  Args:

  Returns:
    NoneType
  """
  d_garden = globals.gameState["garden"]
  
  # hachures rouge
  for i in range(50):
    # juste deux calculs qui semble fonctionnés
    length = globals.gameState["height"] + globals.gameState["width"] - globals.gameState["height"]
    y = (i - 25) * 100 + d_garden["timer"] % 100
    
    pen.draw_line(
      0,
      y,
      length,
      y + length,
      10.0,
      (255, 0, 0)
    )
  
  garden_sx = camera.apply_x(0)
  garden_sy = camera.apply_y(0)
  garden_w = d_garden["width"] * globals.PLANT_SPACE_X
  garden_h = d_garden["height"] * globals.PLANT_SPACE_Y
  
  # fond noir
  pen.draw_rectangle_fill(garden_sx, garden_sy, garden_w, garden_h, 0.0, globals.COLOR_BG)
  
  # grille
  # lignes verticales
  for i in range(d_garden["width"] + 1):
    pen.draw_line(
      garden_sx + i * globals.PLANT_SPACE_X,
      garden_sy,
      garden_sx + i * globals.PLANT_SPACE_X,
      garden_sy + garden_h,
      5.0,
      globals.COLOR_GRID
    )
  
  # lignes horizontales
  for i in range(d_garden["height"] + 1):
    pen.draw_line(
      garden_sx,
      garden_sy + i * globals.PLANT_SPACE_Y,
      garden_sx + garden_w,
      garden_sy + i * globals.PLANT_SPACE_Y,
      5.0,
      globals.COLOR_GRID
    )
  
  # dessiner le jardin
  for y in range(d_garden["height"]):
    for x in range(d_garden["width"]):
      scaledx = x * globals.PLANT_SPACE_X # la position dans le monde
      scaledy = y * globals.PLANT_SPACE_Y
      view_x = camera.apply_x(scaledx) + globals.PLANT_SPACE_X/2 # la position sur l'écran
      view_y = camera.apply_y(scaledy) + globals.PLANT_SPACE_Y/2
      p_plant = d_garden["tiles"][y][x]
        
      # DEBUG
      # pen.draw_text(f"[{x}][{y}]", debug_font, view_x, view_y, globals.COLOR_WHITE, False)
      
      if p_plant == globals.NO_PLANT:
        continue
        
      # vérifier que la plante soit visible par la caméra
      if camera.in_clip_plane(scaledx, scaledy):
        plant.draw(p_plant, view_x, view_y + 30, globals.BRANCH_BASE_LENTH)

def update():
  """
  Met à jour toutes les plantes du jardin.
  
  Args:

  Returns:
    NoneType
  """
  d_garden = globals.gameState["garden"]
  d_weather = globals.gameState["weather"]
  d_garden["timer"] += 1
  
  # ==================================
  wind_speed_to_angle = 30
  wind_speed_to_factor = 10
  wind_speed_to_sine_len = 5
  level_increase = globals.WEATHER_EFFECT_INCREASE
  weather_effect_base = globals.WEATHER_EFFECT_BASE
  # ==================================
  
  # mettre à jour le facteur de difficulté
  if globals.gameState["date"]["new_year"]:
    d_garden["level"] += level_increase
  
  # mettre à zéro les boost
  for y in range(d_garden["height"]):
    for x in range(d_garden["width"]):
      p_plant = d_garden["tiles"][y][x]
      if p_plant == globals.NO_PLANT:
        continue
      p_plant["boost_water_retention"] = 0.0
      p_plant["boost_fire_resistance"] = 0.0
      p_plant["boost_cold_resistance"] = 0.0
      p_plant["boost_fruit_quantity"] = 0.0
      p_plant["boost_flexibility"] = 0.0
  
  # calculer le boost de chaque plantes
  for y in range(d_garden["height"]):
    for x in range(d_garden["width"]):
      p_plant = d_garden["tiles"][y][x]
      if p_plant == globals.NO_PLANT:
        continue
      for i in range(-1, 2):
        for j in range(-1, 2):
          if i == 0 and j == 0: continue
          if x + j < 0 or x + j >= d_garden["width"]: continue
          if y + i < 0 or y + i >= d_garden["height"]: continue
          l_plant = d_garden["tiles"][y + i][x + j] 
          if l_plant == globals.NO_PLANT:
            continue
          boost_pourcent = globals.PLANT_SHARE_POURCENT
          l_plant["boost_water_retention"] += p_plant["water_retention"] * boost_pourcent
          l_plant["boost_fire_resistance"] += p_plant["fire_resistance"] * boost_pourcent
          l_plant["boost_cold_resistance"] += p_plant["cold_resistance"] * boost_pourcent
          l_plant["boost_fruit_quantity"] += p_plant["fruit_quantity"] * boost_pourcent
          l_plant["boost_flexibility"] += p_plant["flexibility"] * boost_pourcent
  
  # mettre à jour les plantes
  weather_effect = weather_effect_base + d_garden["level"]
  
  d_garden["temp_level"] = 0.0
  d_garden["wind_level"] = d_weather["wind_speed"] * weather_effect
  d_garden["rain_level"] = d_weather["rain_intensity"] * weather_effect
  if d_weather["temperature"] <= globals.COLD_TEMPERATURE:
    d_garden["temp_level"] = (d_weather["temperature"] - globals.COLD_TEMPERATURE) * weather_effect # <= 0
  elif d_weather["temperature"] >= globals.HOT_TEMPERATURE:
    d_garden["temp_level"] = (d_weather["temperature"] - globals.HOT_TEMPERATURE) * weather_effect # >= 0
  d_garden["temp_level"] /= 5.0
  
  for y in range(d_garden["height"]):
    for x in range(d_garden["width"]):
      p_plant = d_garden["tiles"][y][x]
      
      if p_plant == globals.NO_PLANT:
        continue
      
      # mettre à jour la croissance des plante
      if p_plant["growth"] == globals.PLANT_GROWTH_MAX:
        p_plant["production_timer"] += 1
      
      if p_plant["production_timer"] >= p_plant["production_frames"]:
        player.earn(harvest_plant(x, y))
      
      angle = d_weather["wind_speed"] * wind_speed_to_angle
      sine_factor = d_weather["wind_speed"] * wind_speed_to_factor
      sine_len = d_weather["wind_speed"] * wind_speed_to_sine_len
      
      # croissance de la plante
      p_plant["growth"] = util.step_to(p_plant["growth"], p_plant["growth_rate"], globals.PLANT_GROWTH_MAX)
      
      # calculer la santé de la plante toutes les secondes
      if not p_plant["invicible"] and d_garden["timer"] % util.sec2fr(0.5) == 0:
        health = p_plant["health"]
        fr = p_plant["fire_resistance"] + p_plant["boost_fire_resistance"]
        wr = p_plant["water_retention"] + p_plant["boost_water_retention"]
        fx = p_plant["flexibility"] + p_plant["boost_flexibility"]
        cr = p_plant["cold_resistance"] + p_plant["boost_cold_resistance"]
        
        cold_temp = abs(d_weather["temperature"] - 3.0) * weather_effect
        hot_temp = (d_weather["temperature"] - 25.0) * weather_effect
        
        health += d_garden["rain_level"] / 30 * wr # la pluie fait regagner de la santé
        health -= util.above_zero(d_garden["wind_level"] - fx)
        if d_weather["temperature"] <= 3.0:
          health -= util.above_zero(-d_garden["temp_level"] - cr)
        elif d_weather["temperature"] >= 25.0:
          health -= util.above_zero(d_garden["temp_level"] - fr)
        p_plant["health"] = health
      
      if p_plant["health"] <= 0:
        remove_plant(x, y)
        globals.gameState["player"]["plants_dead"] += 1
        continue
      
      # vérifier si la plante est en période d'invincibilé
      if p_plant["timer"] > 0:
        p_plant["timer"] -= 1
      else:
        p_plant["invicible"] = False
      
      # angle de la plante
      p_plant["angle"] = angle +        \
        util.sin_deg(                   \
          d_garden["timer"] *           \
          15 * d_weather["wind_speed"]  \
        ) * sine_len

def seed(dna, gx, gy):
  """
  Plante une graine à la position (gx, gy) avec une ADN donnée.
  (Cette fonction est utilsée debugger/stress test)
  
  Args:
    dna (str) : chaîne ADN de la plante
    gx (int) : indice en x de la plante dans le jardin
    gy (int) : indice en y de la plante dans le jardin

  Returns:
    NoneType
  """
  p_plant = plant.new(dna)
  p_plant["timer"] = util.sec2fr(20)
  d_garden = globals.gameState["garden"]
  d_garden["tiles"][gy][gx] = p_plant
