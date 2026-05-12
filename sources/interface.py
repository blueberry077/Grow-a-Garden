#Projet : Grow-a-Garden
#Auteurs : Marc-Daniel DALEBA

"""

Grow-a-Garden
Copyright (C) 2026 Marc-Daniel DALEBA & Lucas LALLEMAND
Licensed under the GNU General Public License v3 (GPL-3.0)

FILE interface.py
AUTHOR Marc-Daniel DALEBA
DATE 2026-01-29
DESCRIPTION
  Fonctions liées aux interfaces sur l'écran (HUD et UI)

"""

import pygame
import globals
import util
import pen

"""
Type de données:
dictionnaire menu:
  "x" (int) : position x du coin haut gauche
  "y" (int) : position y du coin haut gauche
  "options" (list[str, str, ...]) : liste des options du menu
  "width" (int) : largeur du menu
  "font" (dictionnaire de police) : police utilisée
  "hover" (int) : index de l'option survolée (-1 si aucune)

dictionnaire bouton:
  "relx" (int) : position x du centre du bouton
  "rely" (int) : position y du centre du bouton
  "text" (str) : texte affiché dans le bouton
  "x" (int) : position x du coin haut gauche
  "y" (int) : position y du coin haut gauche
  "width" (int) : largeur du bouton
  "height" (int) : hauteur du bouton
  "font" (dictionnaire de police) : police utilisée
  "radius" (int) : rayon des coins arrondis
  "texture" (list/None) : textures du bouton
  "hover" (bool) : True si le bouton est survolé

dictionnaire box:
  "relx" (int) : position x du centre
  "rely" (int) : position y du centre
  "x" (int) : position x du coin haut gauche
  "y" (int) : position y du coin haut gauche
  "width" (int) : largeur
  "height" (int) : hauteur
  "radius" (int) : rayon des coins
"""

# MENU CONTEXTUEL

def menu_init(x, y, options, width, font):
  """
  Crée un menu contextuel.

  Args:
    x (int) : position x du menu
    y (int) : position y du menu
    options (list[str, str, ...]) : liste des options affichées
    width (int) : largeur du menu
    font (dictionnaire de police) : police à utiliser

  Returns:
    dictionnaire menu
  """
  height = (font["size"] + 10) * len(options)
  
  # si le menu dépasse sur la droite, changer la position en x
  if x + width > globals.gameState["width"]:
    x -= width
  
  # si le menu dépasse du bas de la fenêtre, changer la position en y
  if y + height > globals.gameState["height"]:
    y -= height
    
  menu = {
    "x": x,
    "y": y,
    "options": options,
    "width": width,
    "font": font,
    "hover": -1, # option sur laquelle le joueur survole
  }
  return menu

def menu_update(menu):
  """
  Met à jour l'état du menu et renvoie option survolée.

  Args:
    menu (dictionnaire menu) : menu à mettre à jour

  Returns:
    int : -1 si la souris est hors du menu
          sinon 0
  """
  # juste dit quelle option est survolée
  mx = globals.gameState["mouse"]["x"]
  my = globals.gameState["mouse"]["y"]
  hover = util.in_rect(
    mx,
    my,
    menu["x"],
    menu["y"],
    menu["width"],
    (menu["font"]["size"] + 10) * len(menu["options"])
  )
  if hover == False:
    return -1
  
  for i in range(len(menu["options"])):
    opt_height = menu["font"]["size"] + 10 # hauteur d'un option
    # verifier sur quelle option le curseur est posé
    hover = util.in_rect(
      mx,
      my,
      menu["x"],
      menu["y"] + i * opt_height,
      menu["width"],
      opt_height
    )
    if hover == True:
      if menu["options"][i] == "":
        menu["hover"] = -1
      else:
        menu["hover"] = i
  
  return 0

def menu_draw(menu):
  """
  Afficher un menu contextuel.

  Args:
    menu (dictionnaire menu) : menu à afficher

  Returns:
    NoneType
  """
  if menu == None:
    return
  
  width = menu["width"]
  for i in range(len(menu["options"])):
    height = menu["font"]["size"] + 10
    x = menu["x"]
    y = menu["y"] + i * height
    
    text_color = globals.COLOR_WHITE
    bg_color = globals.COLOR_BLACK
    if i == menu["hover"]:
      text_color, bg_color = bg_color, text_color
    
    # fond derrière
    pen.draw_rectangle_fill(x, y, width, height, 0, bg_color)
    pen.draw_rectangle_border(x, y, width, height + 3, 3, 0, globals.COLOR_WHITE)
    
    # afficher le nom de l'option
    pen.draw_text(
      menu["options"][i],
      menu["font"],
      x + 10,
      y,
      text_color,
      pen.TEXT_ALIGN_LEFT
    )

# BOUTON

# `relx` et `rely` sont les coordonnées du center de la boîte.
# `x` et `y` sont les coordonnées du coin haut-gauche de la boîte.

def button_init(text, x, y, width, height, font, radius):
  """
  Crée un bouton.

  Args:
    text (str) : texte affiché dans le bouton
    x (int) : position x du centre
    y (int) : position y du centre
    width (int) : largeur du bouton
    height (int) : hauteur du bouton
    font (dictionnaire de police) : police à utiliser
    radius (int) : rayon des coins

  Returns:
    dictionnaire bouton
  """
  button = {
    "relx": x,
    "rely": y,
    "text": text,
    "x": x - width / 2,
    "y": y - height / 2,
    "width": width,
    "height": height,
    "font": font,
    "radius": radius,
    "texture": None,
    "hover": False,
  }
  return button

def button_set_pos(button, x, y):
  """
  Définit la position d'un bouton.

  Args:
    button (dictionnaire bouton) : bouton
    x (int) : nouvelle position x du centre
    y (int) : nouvelle position y du centre

  Returns:
    NoneType
  """
  button["relx"] = x
  button["rely"] = y
  button["x"] = x - button["width"] / 2
  button["y"] = y - button["height"] / 2

def button_set_texture(button, texture_list):
  """
  Définit les textures d'un bouton.

  Args:
    button (dictionnaire bouton) : bouton
    texture_list (list[dictionnaire de texture, dictionnaire de texture])
      : liste des textures
      [texture normale, texture hover]

  Returns:
    NoneType
  """
  button["texture"] = texture_list

def button_update(button):
  """
  Met à jour l'état d'un bouton.

  Args:
    button (dict) : dictionnaire bouton

  Returns:
    int : 0 = aucun événement
          1 = bouton survolé
          2 = bouton cliqué
  """
  mx = globals.gameState["mouse"]["x"]
  my = globals.gameState["mouse"]["y"]
  
  hover = util.in_rect(
    mx,
    my,
    button["x"],
    button["y"],
    button["width"],
    button["height"]
  )
  button["hover"] = False
  if hover == False:
    return 0
    
  # à partir d'ici, hover == True
  if globals.gameState["mouse"]["click"][0]:
    return 2
    
  button["hover"] = True
  return 1
  
def button_draw(button):
  """
  Affiche un bouton.

  Args:
    button (dictionnaire bouton) : bouton à afficher

  Returns:
    NoneType
  """
  # fond noir/blanc
  color = globals.COLOR_BLACK
  if button["hover"]: color = globals.COLOR_WHITE
  pen.draw_rectangle_fill(
    button["x"],
    button["y"],
    button["width"],
    button["height"],
    button["radius"],
    color
  )
  
  # texture
  if button["texture"] != None:
    # -1 pour éviter IndexError
    texture = button["texture"][-1] if button["hover"] else button["texture"][0]
    x = button["relx"] - texture["width"]/2
    y = button["rely"] - texture["height"]/2
    pen.draw_texture(texture, x, y)
  
  # bordure
  pen.draw_rectangle_border(
    button["x"],
    button["y"],
    button["width"],
    button["height"],
    5.0,
    button["radius"],
    globals.COLOR_WHITE
  )
  
  # text blanc/noir
  color = globals.COLOR_WHITE
  if button["hover"]: color = globals.COLOR_BLACK
  pen.draw_text(
    button["text"],
    button["font"],
    button["relx"],
    button["rely"],
    color,
    pen.TEXT_ALIGN_CENTER
  )

# BOÎTE

def box_init(x, y, width, height, radius):
  """
  Initialise une boîte d'interface.

  Args:
    x (int) : position x du centre
    y (int) : position y du centre
    width (int) : largeur
    height (int) : hauteur
    radius (int) : rayon des coins

  Returns:
    dictionnaire box
  """
  box = {
    "relx": x,
    "rely": y,
    "x": x - width / 2,
    "y": y - height / 2,
    "width": width,
    "height": height,
    "radius": radius,
  }
  return box

def box_set_pos(box, x, y):
  """
  Définit la position d'une boîte.

  Args:
    box (dictionnaire box) : boîte d'interface
    x (int) : nouvelle position x du centre
    y (int) : nouvelle position y du centre

  Returns:
    dictionnaire box : boîte mise à jour
  """
  box["relx"] = x
  box["rely"] = y
  box["x"] = x - box["width"] / 2
  box["y"] = y - box["height"] / 2
  return box

def box_draw(box):
  """
  Affiche une boîte d'interface.

  Args:
    box (dictionnaire box) : boîte d'interface à afficher

  Returns:
    NoneType
  """
  pen.draw_rectangle_fill(box["x"], box["y"], box["width"], box["height"], box["radius"], globals.COLOR_BLACK)
  pen.draw_rectangle_border(box["x"], box["y"], box["width"], box["height"], 5.0, box["radius"], globals.COLOR_WHITE)