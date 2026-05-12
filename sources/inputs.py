#Projet : Grow-a-Garden
#Auteurs : Marc-Daniel DALEBA, Lucas LALLEMAND

"""

Grow-a-Garden
Copyright (C) 2026 Marc-Daniel DALEBA & Lucas LALLEMAND
Licensed under the GNU General Public License v3 (GPL-3.0)

FILE inputs.py
AUTHOR Marc-Daniel DALEBA, Lucas LALLEMAND
DATE 2026-01-25
DESCRIPTION
  Fonctions liées aux entrées

"""

import pygame
import globals

'''
strcuture des données:
dictionnaire de mouse = {
    x (int) : position x de la souris,
    y (int) : position y de la souris
    click (tuple[bool, bool, bool]) : clic gauche, milieu, droit,
    down (tuple[bool, bool, bool]) : clic maintenu gauche, milieu, droit,
  }
dictionnaire de keyboard = {
    down (pygame.key.ScancodeWrapper) : touche du clavier maintenu,
    pressed (tuple[bool, bool, ...]) : touche pressée du clavier
  }
'''


def mouse_init():
  '''
  Initialise la position de la souris.
  
  Args:
    
  Returns:
    NoneType
  '''
  mx, my = pygame.mouse.get_pos()
  mouse = {
    "x": mx,
    "y": my,
    "click": (False, False, False),
    "down": (False, False, False),
  }
  keyboard = {
    "down": None,
    "pressed": None,
  }
  globals.gameState["mouse"] = mouse
  globals.gameState["keyboard"] = keyboard
  keyboard_update() # éviter que keyboard["down"] et keyboard["pressed"] soit vide

def just_pressed(prev_state, current_state):
  '''
  Fonction utilisée pour calculer quelles touches sont pressées.
  
  Args:
    prev_state (list/tuple) : état précédent
    current_state (list/tuple) : état actuel
    
  Returns:
    tuple : True pour chaque touche nouvellement pressée, sinon False. Retourne () si un état est None.
  '''
  res = []
  if prev_state == None or current_state == None:
    return tuple()
  
  for i in range(len(prev_state)):
    res.append(not prev_state[i] and current_state[i])
  return tuple(res)

def keyboard_update():
  '''
  Met à jour les touches préssées, maintenus du clavier.
  
  Args:
  
  Returns:
    NoneType
  '''
  keyboard = globals.gameState["keyboard"]
  
  down = pygame.key.get_pressed()
  key_down = keyboard["down"]
  keyboard["pressed"] = just_pressed(key_down, down)
  keyboard["down"] = down

def mouse_update():
  '''
  Met à jour la souris.
  
  Args:
    
  Returns:
    NoneType 
  '''
  mouse = globals.gameState["mouse"]
  
  # récuperer la position de la souris
  mx, my = pygame.mouse.get_pos()
  mouse["x"], mouse["y"] = mx, my
  
  # récuperer des entrées de souris
  btn = pygame.mouse.get_pressed(3)
  mouse_down = mouse["down"]
  mouse["click"] = just_pressed(mouse_down, btn)
  mouse["down"] = btn

def mouse_pos():
  '''
  Met à jour la position de la souris.
  
  Args:
    
  Returns:
    globals.gameState["mouse"]["x"], globals.gameState["mouse"]["y"] (int/float) : positions de la souris 
  '''
  # retourne un tuple de la position de la souris
  return globals.gameState["mouse"]["x"], globals.gameState["mouse"]["y"]

def check_mouse_click(button):
  '''
  Vérifie si un bouton de la souris cliqué.
  
  Args:
    button (int) : type du bouton de la souris (gauche, milieu, droit)
        exemple : MOUSE_LEFT = 0 
  
  Returns:
    bool : True si bouton cliqué sinon False
  '''
  return globals.gameState["mouse"]["click"][button]

def check_mouse_down(button):
  '''
  Vérifie si un bouron de la souris est maintenu.
  
  Args:
    button (int) : type du bouton de la souris (gauche, milieu, droit)
        exemple : MOUSE_LEFT = 0 
  
  Returns:
    bool : True si bouton maintenu sinon False
  '''
  return globals.gameState["mouse"]["down"][button]