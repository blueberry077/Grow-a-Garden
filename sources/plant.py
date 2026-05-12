#Projet : Grow-a-Garden
#Auteurs : Marc-Daniel DALEBA

"""

Grow-a-Garden
Copyright (C) 2026 Marc-Daniel DALEBA & Lucas LALLEMAND
Licensed under the GNU General Public License v3 (GPL-3.0)

FILE plant.py
AUTHOR Marc-Daniel DALEBA
DATE 2026-01-25
DESCRIPTION
  Fonctions liées aux plantes

"""

import pygame
import globals
import util
import random
import textures
import pen
import fault

"""
Type de données:
dictionnaire de plante:
  "dna" (str) : ADN de la plante contenant ses caractéristiques génétiques
  "color" (tuple[int, int, int]) : couleur RGB fruits et de la graine
  "radius" (float) : rayon visuel des fruits affichés
  "branches" (int) : structure des branches de la plante
  "angle" (float) : angle actuel de la plante
  "fruits" (int) : nombre actuel de fruits produits

  # croissance
  "growth" (float) : stade de croissance de la plante [0, globals.PLANT_GROWTH_MAX]
  "growth_rate" (float) : croissance ajoutée par frame
  "production_frames" (int) : nombre de frames avant la récolte automatique
  "production_timer" (int) : compteur de frames avant la prochaine récolte automatique
  "timer" (int) : chronomètre général pour les événements liés à la plante
  "invicible" (bool) : plante est invincible?

  # santé
  "health" (float) : santé de la plante (0 à 100+)
  "frozen" (bool) : la plante est gelée? (pas utilisé)
  "sick" (bool) : la plante est malade? (pas utilisé)
  "water" (float) : quantité d'eau dans la plante (peut dépasser 100 mais devient risqué) (pas utilisé)
  "soil_mosture" (float|int) : humidité du sol autour de la plante (pas utilisé)
  "fruit_quality" (float|int) : qualité des fruits calculée à partir de la santé

  # résistances & caractéristiques
  "water_retention" (float) : capacité de rétention d'eau
  "fire_resistance" (float) : résistance à la chaleur
  "cold_resistance" (float) : résistance au froid
  "fruit_quantity" (float) la quantité de fruits (non utilisée)
  "flexibility" (float) : résistance au vent

  # boosts appliqués aux autres plantes
  "boost_water_retention" (float) : bonus de rétention d'eau
  "boost_fire_resistance" (float) : bonus de résistance au feu
  "boost_cold_resistance" (float) : bonus de résistance au froid
  "boost_fruit_quantity" (float) : bonus de production de fruits
  "boost_flexibility" (float) : bonus de résistance au vent
"""

def init():
  """
  Initialise les resources des plantes.
  
  Args:
    
  Returns:
    NoneType
  """
  pass

def new(dna):
  """
  Crée une nouvelle plante à partir d'un ADN.

  Args:
    dna (str) : chaîne de caractères représentant l'ADN (14 lettres)

  Returns:
    dictionnaire plante : nouvelle plante

  Notes:
    L'ADN encode différentes caractéristiques de la plante:
      Ww : water retention
      Cc : cold resistance
      Ff : fire resistance
      Ss : sickness resistance (pas utilisé)
      Qq : fruit quantity
      Xx : flexibility
      Gg : growth rate
  """
  if len(dna) != 14:
    fault.report_fatal("plant.py: new(\"" + dna + "\"):\nMauvaise taille d'ADN, devrait être 14.")
  
  wr = (util.letter2idx(dna[0])  + util.letter2idx(dna[1])) / 50
  cr = (util.letter2idx(dna[2])  + util.letter2idx(dna[3])) / 50
  fr = (util.letter2idx(dna[4])  + util.letter2idx(dna[5])) / 50
  sr = (util.letter2idx(dna[6])  + util.letter2idx(dna[7])) / 50
  fq = (util.letter2idx(dna[8])  + util.letter2idx(dna[9])) / 50
  fx = (util.letter2idx(dna[10]) + util.letter2idx(dna[11])) / 50
  gr = (util.letter2idx(dna[12]) + util.letter2idx(dna[13])) / 50 # non utilisé pour l'instant
  
  radius = util.lerp(fq, 4, 7)
  branches = 2
  
  plant = {
    "dna": dna,
    "color": (255, 0, 255),       # couleur des fruits et de la graine
    "radius": radius,             # rayon des fruits affichés
    "branches": branches,
    "angle": 0.0,
    "fruits": 0,
    # croissance
    "growth": 0,                           # stade de croissance pousse [0, globals.PLANT_GROWTH_MAX]
    "growth_rate": 1 / globals.TARGET_FPS, # croissance par frame (croissance maximale = 1 / 30)
    "production_frames": util.sec2fr(10),  # temps (en frames) avant que la plante produissent de l'argent
    "production_timer": 0,                 # timer avant que la plante produissent de l'argent
    "timer": 0,                   # timer pour événements liés à la plante (en frames)
    "invicible": True,            # invicibilité
    # santé
    "health": 100,                # si la santé est à zéro, la plante meurt
    "frozen": False,              # la plante est gelée
    "sick": False,                # la plante est malade
    "water": 0.0,                 # 0.0-100.0? La quantité d'eau que la plante a (peut dépasser 100 mais est risqué selon des caractéristiques)
    "soil_mosture": 0,            # humidité du sol
    "fruit_quality": 0,           # calculé en fonction de la santé de la plante
    # résistances & caractéristiques
    "water_retention": wr,        # 0->1 Rétention d'eau (dit si la plante peut survivre sans eau)
    "fire_resistance": fr,        # 0->1 Survivre à un feu plus longtemps / avoir moins de chance de se faire brûler
    "cold_resistance": cr,        # 0->1 Avoir moins de chance de geler
    "fruit_quantity": fq,         # pas utilisé
    "flexibility": fx,            # 0->1 résistance au vent
    # boost des autres plantes
    "boost_water_retention": 0.0,     # 0->1 Rétention d'eau (dit si la plante peut survivre sans eau)
    "boost_fire_resistance": 0.0,     # 0->1 Survivre à un feu plus longtemps / avoir moins de chance de se faire brûler
    "boost_cold_resistance": 0.0,     # 0->1 Avoir moins de chance de geler
    "boost_fruit_quantity": 0.0,
    "boost_flexibility": 0.0,         # 0->1 résistance au vent
  }
  plant = calculate_color(plant)
  return plant

def draw_branch(plant, x, y, angle, length, depth):
  """
  Dessine récursivement une branche de plante.

  Args:
    plant (dictionnaire plante) : plante pour le dessin
    x (float/int) : position x du départ de la branche
    y (float/int) : position y du départ de la branche
    angle (float) : angle de la branche
    length (float) : longueur de la branche
    depth (int) : profondeur récursive de la branche

  Returns:
    NoneType
  """
  # fleur au bout
  if depth == 0:
    # dessiner un contour blanc pour rendre les plantes visibles
    if util.average(plant["color"]) <= 48:
      pen.draw_circle(x, y, plant["radius"] + 2, globals.COLOR_GREY)
    pen.draw_circle(x, y, plant["radius"], plant["color"])
    return
  
  # dessiner la branche
  end_x = x + util.cos_deg(angle) * length
  end_y = y + util.sin_deg(angle) * length
  pen.draw_line(
    x, y,
    end_x, end_y,
    5,
    globals.COLOR_WHITE
  )
  
  # continuer l'arbre
  draw_branch(plant, end_x, end_y, angle - 30, length * 0.9, depth-1)
  draw_branch(plant, end_x, end_y, angle + 30, length * 0.9, depth-1)

def draw(plant, x, y, length):
  """
  Dessine une plante complète.

  Args:
    plant (dictionnaire plante) : plante à dessiner
    x (float/int) : position x de la base de la plante
    y (float/int) : position y de la base de la plante
    length (float) : longueur initiale de la branche principale

  Returns:
    NoneType
  """
  draw_branch(plant, x, y, -90 + plant["angle"], length, int(plant["growth"]))

def calculate_color(plant):
  """
  Calcule la couleur de la plante selon ses statisiques.

  Args:
    plant (dictionnaire de plante) : plante à modifier

  Returns:
    dictionnaire de plante : plante avec couleur mise à jour
  """
  wr = plant["water_retention"]
  cr = plant["cold_resistance"]
  fr = plant["fire_resistance"]
  fq = plant["fruit_quantity"]
  fx = plant["flexibility"]
  gr = plant["growth_rate"]
  
  R = util.above_zero(fr)
  G = util.above_zero(fx)
  B = util.above_zero(wr)
  
  factor = (255 - cr) / max([R, G, B])
  R *= factor
  G *= factor
  B *= factor
  
  plant["color"] = (R, G, B)
  return plant

def generate_dna():
  """
  Génère un ADN aléatoire pour une plante.

  Args:

  Returns:
    str : chaîne ADN de 14 caractères (A-Z)
  """
  res = ""
  for i in range(14):
    res += chr(random.randint(ord('A'), ord('Z')))
  return res