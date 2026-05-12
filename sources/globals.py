#Projet : Grow-a-Garden
#Auteurs : Marc-Daniel DALEBA, Lucas LALLEMAND

"""

Grow-a-Garden
Copyright (C) 2026 Marc-Daniel DALEBA & Lucas LALLEMAND
Licensed under the GNU General Public License v3 (GPL-3.0)

FILE globals.py
AUTHOR Marc-Daniel DALEBA, Lucas LALLEMAND
DATE 2026-01-25
DESCRIPTION
  Constantes et variables utilisées par l'ensemble
  des composants du jeu.

"""

import util

## Constantes

# MOTEUR
INI_CAPTION = "Grow-a-Garden | Les Trophées NSI 2026" # Titre initiale de la fenêtre
# INI_SCREEN_WID = 800                                # Largeur initiale de la fenêtre
# INI_SCREEN_HEI = 600                                # Hauteur initiale de la fenêtre
INI_SPEED = 1                                         # Vitesse du jeu initiale
TARGET_FPS = 60
MAX_UINT32 = 4294967295 # nombre maximal d'un entier positif 32-bit

# Chemins
GLOBAL_FONT = util.rel_path(["..", "data", "fonts", "ComicRelief-Regular.ttf"])
CONFIG_PATH = util.rel_path(["..", "data", "configs.csv"])
LAST_SAVE_PATH = util.rel_path(["..", "data", "garden.save"])

# AUDIO
MUSIC_FADE_DURATION = 1000 # durée du fondu en millisecondes

# ENTREES
MOUSE_LEFT = 0   # clique gauche de la souris
MOUSE_MIDDLE = 1 # clique de la molette de la souris
MOUSE_RIGHT = 2  # clique droit de la sours

# FONDU
FADE_OUT_MODE = 1
FADE_IN_MODE = 2

# CAMERA
CAMERA_PADDING   = 100                # padding de la clip plane de la camera
CAMERA_2PADDING = CAMERA_PADDING * 2 # 2 fois le padding de la clip plane de la camera

# SCENES
SCENE_FADE_DURATION = 50

SCENE_LOGO_ID    = util.reset(0)
SCENE_TITLE_ID   = util.inc()
SCENE_CREDITS_ID = util.inc()
SCENE_GAME_ID    = util.inc()
SCENE_RECAP_ID   = util.inc()
SCENE_DEBUG_ID   = util.inc()
SCENE_MSG_ID     = util.inc()

# PLANTES
DNA_SEQ_LENGTH = 6
PLANT_GROWTH_MAX = 4 # stade de croissance maximal
BRANCH_BASE_LENTH = 20 # longeur de base des branches

# JARDIN
# Losque une plante est testée sur une case elle utilise `NO_PLANT` pour la clarité
NO_PLANT = None
GARDEN_WIDTH  = 40 # Largeur du jardin
GARDEN_HEIGHT = 40 # Hauteur du jardin

PLANT_SPACE_X = 100 # Taille horizontale de chaque cellule
PLANT_SPACE_Y = 100 # Taille verticale de chaque cellule

PLANT_SHARE_POURCENT = 0.30

# JEU
CELL_SIZE = 100 # La taille d'une cellule de la grille

CURRENCY_LEFT  = util.reset(0) # le symbole est avant le montant
CURRENCY_RIGHT = util.inc()    # le symbole est après le montant
CURRENCY = ("$", CURRENCY_LEFT)

G_ACCELERATION = 9.81

UPGRADE_BASE_PRICE = 5

# METEO
WEATHER_EFFECT_BASE     = 0.4
WEATHER_EFFECT_INCREASE = 0.1
COLD_TEMPERATURE        = 1.0
HOT_TEMPERATURE         = 25.0

# EVENEMENT
NO_EVENT = None

#DATE
DAYS = ('???', 'Lun.', 'Mar.', 'Mer.', 'Jeu.', 'Ven.', 'Sam.', 'Dim.')
MONTHS = (
  '???','Janvier', 'Février', 'Mars', 'Avril', 'Mai', 'Juin', 'Juillet',
  'Aout', 'Septembre', 'Octobre', 'Novembre', 'Décembre')

JANUARY   = util.reset(1)
FEBRUARY  = util.inc()
MARCH     = util.inc()
APRIL     = util.inc()
MAY       = util.inc()
JUNE      = util.inc()
JULY      = util.inc()
AUGUST    = util.inc()
SEPTEMBER = util.inc()
OCTOBER   = util.inc()
NOVEMBER  = util.inc()
DECEMBER  = util.inc()

FRAMES_PER_DAY = 60
INITIAL_DAY = 60

# MESSAGE
MSG_LEVEL_LOG     = util.reset(0) # Afficher un message sans changer de scène
MSG_LEVEL_NORMAL  = util.inc()    # Changement de scène mais le jeu peut continuer
MSG_LEVEL_WARNING = util.inc()    # Changement de scène mais le jeu peut continuer
MSG_LEVEL_FATAL   = util.inc()    # Le jeu ne peut pas continuer

# COULEURS
COLOR_BLACK = (0, 0, 0)
COLOR_RED   = (255, 0, 0)
COLOR_WHITE = (255, 255, 255)
COLOR_GREY  = (128, 128, 128)
COLOR_BG    = (0, 0, 0)
COLOR_GRID  = (25, 25, 25)

# couleurs pour météo
COLOR_RAIN  = (99, 155, 255)  # couleur de la pluie
COLOR_STORM = (80, 80, 80) # couleur de l'orage

# couleurs pour message
COLOR_FATAL = (230, 20, 50) # couleur d'un message niveau MSG_LEVEL_FATAL

## Variables
# `gameState` est assez spécial, il est similaire à Yoshi's Story (N64) et
# permet de centralisé l'état du jeu pour que les autres modules puisse communiquer.
gameState = {} # état global du jeu