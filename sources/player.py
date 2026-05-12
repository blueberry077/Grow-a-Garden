#Projet : Grow-a-Garden
#Auteurs : Marc-Daniel DALEBA

"""

Grow-a-Garden
Copyright (C) 2026 Marc-Daniel DALEBA & Lucas LALLEMAND
Licensed under the GNU General Public License v3 (GPL-3.0)

FILE player.py
AUTHOR Marc-Daniel DALEBA
DATE 2026-02-05
DESCRIPTION
  Fonctions liées au joueur

"""

import pygame

import globals
import util
import plant

"""
Type de données:
dictionnaire joueur:
  "seeds" (int) : le nombre de graines du joueur
  "seeds_bought" (int) : nombre de graines achetées au total
  "planted_seeds" (int) : nombre de graines plantées dans l'année
  "plants_dead" (int) : nombre de plantes mortes dans l'année
  "yearly_revenue" (int) : revenu total dans l'année
  "money" (int) : l'argent du joueur
"""

def init():
  """
  Initialise le dictionnaire joueur "player" dans la variable d'état global.
  
  Args:
  
  Returns:
    NoneType
  """
  player = {
    "seeds": 3,          # nombre de graines du joueur
    "seeds_bought": 0,   # nombre de graines achetées au total
    "planted_seeds": 0,  # nombre de graines plantées
    "plants_dead": 0,    # nombre de plantes mortes
    "yearly_revenue": 0, # revenu total dans l'année
    "money": 0,          # argent du joueur
  }
  globals.gameState["player"] = player 

def earn(amount):
  """
  Ajoute un montant à l'argent du joueur.
  
  Args:
    amount (int) : montant à ajouter
  
  Returns:
    NoneType
  """
  p_player = globals.gameState["player"]
  p_player["money"] += amount
  p_player["yearly_revenue"] += amount

def reset_recap_stats():
  """
  Remet à zéro les statistiques annuels du joueur.
  
  Args:
  
  Returns:
    NoneType
  """
  p_player = globals.gameState["player"]
  p_player["planted_seeds"] = 0
  p_player["plants_dead"] = 0
  p_player["yearly_revenue"] = 0

def get_money_str():
  """
  Renvoie l'argent du joueur sous forme de change de charactère avec
  le symbole de la monnaie.
  
  Args:
  
  Returns:
    str : argent du joueur avec le symbole de la monnaie.
  """
  # renvoie l'argent du joueur sous forme de chaine de caractère
  return util.money_str(globals.gameState["player"]["money"])