#Projet : Grow-a-Garden
#Auteurs : Lucas LALLEMAND, Marc-Daniel DALEBA

"""

Grow-a-Garden
Copyright (C) 2026 Marc-Daniel DALEBA & Lucas LALLEMAND
Licensed under the GNU General Public License v3 (GPL-3.0)

FILE date.py
AUTHOR Lucas LALLEMAND, Marc-Daniel DALEBA
DATE 2026-02-04
DESCRIPTION
  Fonctions liées à la date

"""

import globals
import util

# tuple des mois avec 31 jours
# sans Décembre car c'est un cas particulier
day31_months = (
  globals.JANUARY,
  globals.MARCH,
  globals.MAY,
  globals.JULY,
  globals.AUGUST,
  globals.OCTOBER
)

# tuple des mois avec 30 jours
day30_months = (
  globals.APRIL,
  globals.JUNE,
  globals.SEPTEMBER,
  globals.NOVEMBER
)

def init():
  """
  Initialise le dictionnaire de date "date" dans la variable d'état global.
  
  Args:
  
  Returns:
    NoneType
  """
  date = {
    # commencer le 1er Mars 2026
    "day" : 1,
    "day_continue": globals.INITIAL_DAY, # numéro du jour en continu
    "month" : 3,
    "year" : 1, # année 1
    "new_year": False, # est-ce le nouvel an?
    "timer" : 0,
  }
  globals.gameState["date"] = date

def february_days(year):
  """
  Renvoie le nombre de jour en Février en fonction de l'année.
  
  Args:
    year (int) : année
  
  Returns:
    (int) : 28 ou 29 selon si l'année est bisextile ou pas.
  """
  if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
    return 29
  return 28

def increment_date():
  """
  Incrémente la date en modifiant le mois et l'année si besoin.
  
  Args:
  
  Returns:
    NoneType
  """
  date = globals.gameState["date"]
  if (date["month"] == globals.FEBRUARY and date["day"] >= february_days(date["year"])) or \
     (date["month"] in day31_months and date["day"] >= 31) or     \
     (date["month"] in day30_months and date["day"] >= 30):
    date["month"] += 1     #Passe au premier jour mois suivant
    date["day"] = 1
  elif date["month"] == globals.DECEMBER and date["day"] >= 31: #Si le mois actuel est Décembre et qu'il y a plus de 31 jours
    date["month"] = 1      #Passe en Janvier et ajoute une année
    date["day"] = 1
    date["year"] += 1
    date["new_year"] = True
  else:
    date["day"] += 1
  date["day_continue"] += 1

def get_year_days():
  """
  Renvoie le nombre de jour dans l'année actuelle.
  
  Args:
  
  Returns:
    int : Le nombre de jour dans l'année
  """
  d_date = globals.gameState["date"]
  return 337 + february_days(d_date["year"])

seasons = (
  "Hiver",
  "Printemps",
  "Automne",
  "Eté"
)

def get_yearstr():
  """
  Renvoie l'année actuelle sous forme de chaîne de caractère.
  
  Args:
  
  Returns:
    str : "Année " + année actuelle
  """
  d_date = globals.gameState["date"]
  return "Année " + str(d_date["year"])

def get_datestr():
  """
  Renvoie le mois actuelle sous form de chaîne de caractère.
  
  Args:
  
  Returns:
    str : mois actuelle
  """
  d_date = globals.gameState["date"]
  return globals.MONTHS[d_date["month"]]

def update():
  """
  Mets à jour le dictionnaire de date "date".
  
  Args:
  
  Returns:
    NoneType
  """
  d_date = globals.gameState["date"]
  d_date["timer"] += 1
  d_date["new_year"] = False
  if d_date["timer"] % globals.FRAMES_PER_DAY == 0: # ~6,08 minutes en théorie (donc sans lag) pour 1 an.
    increment_date()