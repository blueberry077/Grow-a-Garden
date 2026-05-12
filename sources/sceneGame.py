#Projet : Grow-a-Garden
#Auteurs : Marc-Daniel DALEBA

"""

Grow-a-Garden
Copyright (C) 2026 Marc-Daniel DALEBA & Lucas LALLEMAND
Licensed under the GNU General Public License v3 (GPL-3.0)

FILE sceneGame.py
AUTHOR Marc-Daniel DALEBA
DATE 2026-01-25
DESCRIPTION
  Scène de jeu

"""

import pygame
import random

import globals
import audio
import audioMgr
import font
import pen
import util
import plant
import fade
import camera
import garden
import weather
import interface
import date
import player
import interp
import inputs
import textures
import save
import fault
import scenes

GAME_MODE_GARDEN  = util.reset(0)  # mode de base
GAME_MODE_UPGRADE = util.inc()     # mode "améliorer une plante"
GAME_MODE_MOVE    = util.inc()     # mode "déplacer une plante"
GAME_MODE_EXAMINE = util.inc()     # mode "examiner une plante"

state = {}
no_reloading = False # évite de recharger les données
upgrade_texts = (
  ("Résistance à la chaleur", "Votre plante survivra mieux à la chaleur."),
  ("Rétention d'eau", "Votre plante captera mieux l'eau. L'eau permet de\nregagner de la santé"),
  ("Résistance au froid", "Votre plante survivra mieux aux basses\ntempératures."),
  ("Résistance au vent", "Votre plante survivra mieux au vent."),
)

def init_garden_test():
  """
  Remplit le jardin avec des plantes aléatoire.
  Cette fonction est utilisée pour "stress test" l'affichage
  du jardin.
  
  Args:
  
  Returns:
    NoneType
  """
  for j in range(globals.GARDEN_HEIGHT):
    for i in range(globals.GARDEN_WIDTH):
      garden.seed(plant.generate_dna(), i, j)

def init():
  """
  Initialise les données de la scène.
  
  Args:
  
  Returns:
    NoneType
  """
  global state
  global no_reloading
  
  # transition
  fade.fade_in(globals.SCENE_FADE_DURATION)
  state["next_scene"] = -1
  
  if not no_reloading:
    state["textfont"] = font.new(globals.GLOBAL_FONT, 30)
    state["menufont"] = font.new(globals.GLOBAL_FONT, 20)
    
    # initialiser les variables
    state["next_scene"] = -1
    state["grid_pos"] = [0, 0]
    state["selected_seed"] = 0
    state["timer"] = 0
    state["dont_do_planting"] = False
    
    # variables pour le déplacement de la caméra
    state["camera_old_pos"] = (0, 0)
    state["camera_drag_anchor"] = (0, 0)
    state["camera_draging"] = False
    
    # Initialiser l'interface
    state["menu"] = None
    state["date_box"] = interface.box_init(160, 60, 270, 80, 20)
    state["money_box"] = interface.box_init(globals.gameState["width"] - 160, 60, 280, 80, 20)
    state["upgrade_buttons"] = [None] * 5
    
    # Initialiser
    fault.logs_init(30, globals.gameState["height"]-30, state["textfont"])
    if not globals.gameState["save_loaded"]:
      weather.init()
      garden.init()
      player.init()
      date.init()
      fault.log("Tips: Consultez le Guide vià le menu principal")
      fault.log("pour comprendre les mécaniques et les astuces.")
    state["last_month"] = globals.gameState["date"]["month"]
    
    # Modifications
    state["frozen"] = False
    state["hide_hud"] = False
    
    # Initialiser la caméra
    camera.set_world(
      globals.GARDEN_WIDTH * globals.PLANT_SPACE_X,
      globals.GARDEN_HEIGHT * globals.PLANT_SPACE_Y,
    )
    camera.set_clip_plane(
      globals.gameState["width"],
      globals.gameState["height"]
    )
    state["cam_pos"] = [0, 0]
    camera.set_pos(state["cam_pos"][0], state["cam_pos"][1])
    state["camera_move"] = [None, None] # [x, y]
    # init_garden_test()
    
    state["seed_price"] = 10        # le prix d'une graine en entier
    state["seed_price_frac"] = 10.0 # le prix d'une graine en décimale
    state["buy_button"] = interface.button_init(
      "Acheter une graine = " + util.money_str(state["seed_price"]),
      globals.gameState["width"]-175,
      globals.gameState["height"]-50,
      300,
      60,
      state["menufont"],
      20.0
    )
    
    # Variables des modes
    state["game_mode"] = GAME_MODE_GARDEN
    state["upgrade_idx"] = -1
    state["upgrade_btn_move"] = [[None, None, None, None], [None, None, None, None]]
    state["plant_examine"] = [0, 0]
    state["cell_to_move"] = [0, 0] # case à déplacer pour GAME_MODE_MOVE
    state["cell_upgrade"] = [0, 0] # la plante de GAME_MODE_UPGRADE
    state["upgrade_prices"] = [globals.UPGRADE_BASE_PRICE for _ in range(5)]
    state["next_music_cooldown"] = util.sec2fr(util.rand() % 60) # temps entre la prochain musique (en frame)
    
    #
    globals.gameState["game_play"] = True
    
    # Charger les textures
    state["fire_texture"] = [
      textures.new(util.rel_path(["..", "data", "images", "upgrade", "fire.png"])),
      textures.new(util.rel_path(["..", "data", "images", "upgrade", "fire_inv.png"]))
    ]
    state["water_texture"] = [
      textures.new(util.rel_path(["..", "data", "images", "upgrade", "water.png"])),
      textures.new(util.rel_path(["..", "data", "images", "upgrade", "water_inv.png"]))
    ]
    state["cold_texture"] = [
      textures.new(util.rel_path(["..", "data", "images", "upgrade", "cold.png"])),
      textures.new(util.rel_path(["..", "data", "images", "upgrade", "cold_inv.png"]))
    ]
    state["wind_texture"] = [
      textures.new(util.rel_path(["..", "data", "images", "upgrade", "wind.png"])),
      textures.new(util.rel_path(["..", "data", "images", "upgrade", "wind_inv.png"]))
    ]
    
    no_reloading = True

def init_camera_movement(targetx, targety):
  """
  Initialise un déplacement automatique de la caméra.
  
  Args:
  
  Returns:
    NoneType
  """
  state["camera_move"][0] = interp.new(state["cam_pos"][0], targetx, 30, interp.TYPE_EASEOUTCUBIC)
  state["camera_move"][1] = interp.new(state["cam_pos"][1], targety, 30, interp.TYPE_EASEOUTCUBIC)

def update_camera_movement():
  """
  Applique le déplacement automatique `state["camera_move"]` à `state["cam_pos"]`.
  
  Args:
  
  Returns:
    NoneType
  """
  state["cam_pos"][0], done = interp.update(state["cam_pos"][0], state["camera_move"][0])
  if done:
    state["camera_move"][0] = None
  state["cam_pos"][1], done = interp.update(state["cam_pos"][1], state["camera_move"][1])
  if done:
    state["camera_move"][1] = None

def update_camera_position():
  """
  Applique la position `state["cam_pos"]` à la caméra.
  
  Args:
  
  Returns:
    NoneType
  """
  cellx = globals.PLANT_SPACE_X
  celly = globals.PLANT_SPACE_Y
  garden_w = globals.GARDEN_WIDTH-1
  garden_h = globals.GARDEN_HEIGHT-1
  
  state["cam_pos"][0] = util.clamp(state["cam_pos"][0], -(garden_w/2) * cellx, garden_w/2 * cellx)
  state["cam_pos"][1] = util.clamp(state["cam_pos"][1], -(garden_h/2) * celly, garden_h/2 * celly)
  camera.set_pos(state["cam_pos"][0], state["cam_pos"][1])

def update_buy_button():
  """
  Met à jour le bouton "Acheter une graine".
  
  Args:
  
  Returns:
    NoneType
  """
  # mettre à jour le bouton d'achat de graines
  d_player = globals.gameState["player"]
  
  interface.button_set_pos(
    state["buy_button"],
    globals.gameState["width"]-175,
    globals.gameState["height"]-50
  )
  button_action = interface.button_update(state["buy_button"])
  if button_action > 0:
    if button_action == 2:
      if d_player["money"] >= state["seed_price"]:
        audioMgr.play_sound(audioMgr.SOUND_MONEY)
        d_player["seeds"] += 1
        d_player["seeds_bought"] += 1
        d_player["money"] -= state["seed_price"]
        state["seed_price_frac"] = d_player["seeds_bought"] * 0.5 + 10
      else:
        fault.log("Vous n'avez pas assez d'argent")
      state["dont_do_planting"] = True
        # Si on clique sur le bouton "Acheter", on veut
        # que la sélection grille bouge mais pas qu'on
        # puisse planter.
  state["seed_price"] = int(state["seed_price_frac"])
  state["buy_button"]["text"] = "Acheter une graine = " + util.money_str(state["seed_price"])

def update_cursor_selection():
  """
  Met à jour quelle case est survolée avec la souris, dans `state["grid_pos"]`.
  
  Args:
  
  Returns:
    NoneType
  """
  d_mouse = globals.gameState["mouse"]
  
  cellx = globals.PLANT_SPACE_X
  celly = globals.PLANT_SPACE_Y
  garden_w = globals.GARDEN_WIDTH-1
  garden_h = globals.GARDEN_HEIGHT-1
  
  # séléction sur grille
  gridx = (d_mouse["x"] + globals.gameState["camera"]["x"]) // cellx
  gridy = (d_mouse["y"] + globals.gameState["camera"]["y"]) // celly
  state["grid_pos"][0] = int(util.clamp(gridx, 0, garden_w))
  state["grid_pos"][1] = int(util.clamp(gridy, 0, garden_h))

def update_camera_drag():
  """
  Met à jour le déplacement de la caméra avec la souris (drag).
  
  Args:
  
  Returns:
    NoneType
  """
  d_mouse = globals.gameState["mouse"]
  
  if inputs.check_mouse_down(globals.MOUSE_MIDDLE):
    # si le click milieu est maintenu, déplacer la caméra
    if state["camera_draging"]:
      dx = d_mouse["x"] - state["camera_drag_anchor"][0]
      dy = d_mouse["y"] - state["camera_drag_anchor"][1]
      state["cam_pos"][0] = state["camera_old_pos"][0] - dx
      state["cam_pos"][1] = state["camera_old_pos"][1] - dy
    else:
      state["camera_old_pos"] = (state["cam_pos"][0], state["cam_pos"][1])
      state["camera_drag_anchor"] = (d_mouse["x"], d_mouse["y"])
      state["camera_draging"] = True
      # Annuler le déplacement de state["camera_move"]
      state["camera_move"] = [None, None]
  else:
    state["camera_draging"] = False

def update_world():
  """
  Met à jour tout ce qu'il doit être mis à jour quelque soit le mode.
  (date, jardin, météo et les message "logs").
  
  Args:
  
  Returns:
    NoneType
  """
  date.update()
  garden.update()
  weather.update()
  fault.logs_setconfigs(30, globals.gameState["height"]-60, state["textfont"])
  fault.logs_update()

def save_game():
  """
  Sauvegarde les données du jeu.
  
  Args:
  
  Returns:
    NoneType
  """
  save.save(globals.LAST_SAVE_PATH)

def check_for_recap():
  """
  Vérifie si il faut afficher le récapitulatif annuel.
  
  Args:
  
  Returns:
    bool : True = change de mode à la prochaine frame.
           False = pas de récapitulatif.
  """
  if globals.gameState["date"]["new_year"]:
    save_game()
    fault.log("* Sauvegarde automatique *")
    state["next_scene"] = globals.SCENE_RECAP_ID
    fade.fade_out(globals.SCENE_FADE_DURATION)
    return True
  return False

def update_camera():
  """
  Met à jour le movement de la caméra et la position
  de la caméra.
  
  Args:
  
  Returns:
    NoneType
  """
  update_camera_movement()
  update_camera_position()

def update():
  """
  Initialise les données de la scène.
  
  Args:
  
  Returns:
    NoneType
  """
  # système de changement de scène
  if state["next_scene"] != -1:
    if globals.gameState["fade"]["enable"] == False:
      scenes.change(state["next_scene"])
      return
  
  # jouer une musique
  if not audio.is_busy():
    if state["next_music_cooldown"] > 0:
      state["next_music_cooldown"] -= 1
    else:
      audioMgr.play_music([audioMgr.MUSIC_THEME2, audioMgr.MUSIC_THEME3][util.rand()%2])
      state["next_music_cooldown"] = util.sec2fr(util.rand() % 60)
  
  # autosave chaque mois
  month = globals.gameState["date"]["month"]
  if int(globals.gameState["configs"]["Autosave"]) == 1 and state["last_month"] != month:
    save_game()
    fault.log("* Sauvegarde automatique *")
  state["last_month"] = month
  
  if state["game_mode"] == GAME_MODE_GARDEN:    update_garden_mode()
  elif state["game_mode"] == GAME_MODE_MOVE:    update_move_mode()
  elif state["game_mode"] == GAME_MODE_UPGRADE: update_upgrade_mode()
  # elif state["game_mode"] == GAME_MODE_EXAMINE: update_examine_mode()
  state["timer"] += 1

def calculate_upgrade_price(value):
  """
  Calcule le prix d'une amélioration en fonction de sa valeur.
  
  Args:
    value (float) : valeur de l'amélioration
  
  Returns:
    int : prix de l'amélioration
  """
  UPGRADE_PRICE_FACTOR = 30
  return int(UPGRADE_PRICE_FACTOR * value**2 + 10)

def go_to_upgrade_mode(gx, gy):
  """
  Initialise les données pour le mode "Améliorer" et
  change le mode de jeu pour `GAME_MODE_UPGRADE`.
  
  Args:
    gx (int) : indice x de la plante
    gy (int) : indice y de la plante
  
  Returns:
    NoneType
  """
  garden_w = globals.GARDEN_WIDTH-1
  garden_h = globals.GARDEN_HEIGHT-1
  
  # la position de la plante sur la grille va de 0 à garden_w/garden_h,
  # donc pour marcher avec la caméra il faut soustraire la moitié de la grille
  # puis multipler par l'écart entre les plantes
  plant_pos = garden.get_plant_world_position(gx, gy)
  init_camera_movement(plant_pos[0], plant_pos[1])
  
  state["upgrade_idx"] = -1
  n = 4
  size = 90
  size_and_space = size + 10
  for i in range(n):
    state["upgrade_buttons"][i] = \
      interface.button_init(
        "",
        (globals.gameState["width"]-((n-1)*size_and_space))/2 + i*size_and_space,
        globals.gameState["height"]-80,
        size-10,
        size-10,
        state["textfont"],
        20.0
      )
  interface.button_set_texture(state["upgrade_buttons"][0], state["fire_texture"])
  interface.button_set_texture(state["upgrade_buttons"][1], state["water_texture"])
  interface.button_set_texture(state["upgrade_buttons"][2], state["cold_texture"])
  interface.button_set_texture(state["upgrade_buttons"][3], state["wind_texture"])
  state["cell_upgrade"] = [gx, gy]
  
  # calculer les prix
  p_plant = garden.get_plant(gx, gy)
  state["upgrade_prices"] = [
    calculate_upgrade_price(p_plant["fire_resistance"]),
    calculate_upgrade_price(p_plant["water_retention"]),
    calculate_upgrade_price(p_plant["cold_resistance"]),
    calculate_upgrade_price(p_plant["flexibility"]),
  ]
  state["game_mode"] = GAME_MODE_UPGRADE

# UPGRADE MODE

def update_upgrade_mode():
  """
  Met à jour le mode "Améliorer".
  
  Args:
  
  Returns:
    NoneType
  """
  d_garden = globals.gameState["garden"]
  gx = state["grid_pos"][0]
  gy = state["grid_pos"][1]
  c_gx = state["cell_upgrade"][0]
  c_gy = state["cell_upgrade"][1]
  
  # vérifier si la plante n'est pas morte
  p_plant = d_garden["tiles"][c_gy][c_gx]
  if p_plant == globals.NO_PLANT:
    state["game_mode"] = GAME_MODE_GARDEN
    return
  
  update_world() # ce qu'il faut toujours mettre à jour
  update_camera() # mise à jour de la caméra
  update_cursor_selection()
  if check_for_recap():
    return

  # quitter le mode si le joueur déplace la caméra
  update_camera_drag()
  if state["camera_draging"]:
    state["game_mode"] = GAME_MODE_GARDEN
    return
    
  # mettre à jour state["money_box"]
  state["money_box"] = interface.box_init(
    globals.gameState["width"] - 160,
    60,
    280,
    80,
    20
  )

  # mettre à jour la position des boutons d'amélioration
  n = 4
  size = 90
  size_and_space = size + 10
  for i in range(n):
    interface.button_set_pos(
      state["upgrade_buttons"][i],
      (globals.gameState["width"]-((n-1)*size_and_space))/2 + i*size_and_space,
      globals.gameState["height"]-80
    )
    if interface.button_update(state["upgrade_buttons"][i]) == 2:
      # Cliquer sur le même bouton pour valider
      idx = state["upgrade_idx"]
      price = state["upgrade_prices"][idx]
      if idx == i:
        if globals.gameState["player"]["money"] >= price:
          # Modification des caractéristiques de la plante
          upgrade = 0.25
          p_plant["health"] = 100.0 # remettre
          if idx == 0: # amélioration chaleur
            p_plant["fire_resistance"] += upgrade
          elif idx == 1: # rétention d'eau
            p_plant["water_retention"] += upgrade
          elif idx == 2: # résistance au froid
            p_plant["cold_resistance"] += upgrade
          elif idx == 3: # résistance au vent
            p_plant["flexibility"] += upgrade
          p_plant = plant.calculate_color(p_plant)
          
          audioMgr.play_sound(audioMgr.SOUND_MONEY)
          globals.gameState["player"]["money"] -= price
          state["game_mode"] = GAME_MODE_GARDEN
          return
      # Cliquer sur un autre bouton
      if state["upgrade_idx"] != -1:
        state["upgrade_buttons"][state["upgrade_idx"]]["x"] += 5
        state["upgrade_buttons"][state["upgrade_idx"]]["y"] += 5
        state["upgrade_buttons"][state["upgrade_idx"]]["width"] -= 10
        state["upgrade_buttons"][state["upgrade_idx"]]["height"] -= 10
      state["upgrade_idx"] = i
      state["upgrade_buttons"][i]["x"] -= 5
      state["upgrade_buttons"][i]["y"] -= 5
      state["upgrade_buttons"][i]["width"] += 10
      state["upgrade_buttons"][i]["height"] += 10
      return

  if inputs.check_mouse_click(globals.MOUSE_LEFT):
    if garden.get_plant(gx, gy) == globals.NO_PLANT:
      state["game_mode"] = GAME_MODE_GARDEN
      return
    else:
      go_to_upgrade_mode(gx, gy)

  # Quitter le mode déplacement si on clique droit
  if inputs.check_mouse_click(globals.MOUSE_RIGHT):
    state["game_mode"] = GAME_MODE_GARDEN
    return

# MOVE MODE

def update_move_mode():
  """
  Met à jour le mode "Déplacer".
  
  Args:
  
  Returns:
    NoneType
  """
  d_mouse = globals.gameState["mouse"]
  d_garden = globals.gameState["garden"]
  
  # ce qu'il faut toujours mettre à jour
  update_world()
  update_camera()
  if check_for_recap():
    return
  
  # mettre à jour la case sélectionnée
  update_cursor_selection()
  gridx = state["grid_pos"][0]
  gridy = state["grid_pos"][1]
  
  # Quitter le mode déplacement si on clique droit
  if inputs.check_mouse_click(globals.MOUSE_RIGHT):
    state["game_mode"] = GAME_MODE_GARDEN
    return # /!\ bug graphique des interfaces mal positionnées pendant 1 frame
  
  if inputs.check_mouse_click(globals.MOUSE_LEFT):
    cm = state["cell_to_move"]
    # échanger les cases
    d_garden["tiles"][cm[1]][cm[0]], d_garden["tiles"][gridy][gridx] = \
      d_garden["tiles"][gridy][gridx], d_garden["tiles"][cm[1]][cm[0]]
    state["game_mode"] = GAME_MODE_GARDEN
    return # /!\ bug graphique des interfaces mal positionnées pendant 1 frame

  update_camera_drag()

# GARDEN MODE

def update_garden_mode():
  """
  Met à jour le mode de base (Jardin).
  
  Args:
  
  Returns:
    NoneType
  """
  mouse = globals.gameState["mouse"]
  keyboard = globals.gameState["keyboard"]
  
  g_garden = globals.gameState["garden"]
  d_player = globals.gameState["player"]
  state["dont_do_planting"] = False
  
  # Freeze le jeu
  if keyboard["pressed"][pygame.K_g]:
    state["frozen"] = util.not_bool(state["frozen"])
    state["menu"] = None # fermer le menu contextuel
    return
  
  # Cacher tout HUD
  if keyboard["pressed"][pygame.K_c]:
    state["hide_hud"] = util.not_bool(state["hide_hud"])
  
  # mise à jour de la caméra même si le jeu est freeze
  update_camera()
  
  if state["frozen"]:
    # mettre à jour le drag de la caméra et curseur spécialement
    update_camera_drag()
    update_cursor_selection()
    return
  
  update_world() # ce qu'il faut toujours mettre à jour
  if check_for_recap():
    return

  # Fast Forward
  if keyboard["down"][pygame.K_f]:
    globals.gameState["speed"] = 30
  else:
    globals.gameState["speed"] = 1

  # Retour à (0, 0)
  if keyboard["pressed"][pygame.K_h]:
    init_camera_movement(0, 0)
    fault.log("Retour à (0, 0)")
  
  # mettre à jour state["money_box"]
  state["money_box"] = interface.box_init(
    globals.gameState["width"] - 160,
    60,
    280,
    80,
    20
  )
  
  # mise à jour bouton acheter
  update_buy_button()
  
  # pour la gestion de la caméra et du jardin
  cellx = globals.PLANT_SPACE_X
  celly = globals.PLANT_SPACE_Y
  garden_w = globals.GARDEN_WIDTH-1
  garden_h = globals.GARDEN_HEIGHT-1
  
  # mise à jour du menu
  if state["menu"] != None:
    if interface.menu_update(state["menu"]) == -1:
      state["menu"] = None
    else:
      if inputs.check_mouse_click(globals.MOUSE_LEFT) == True:
        gx = state["grid_pos"][0]
        gy = state["grid_pos"][1]
        option = state["menu"]["hover"]
        if option == -1:
          return
        
        if state["menu"]["options"][option] == "Vendre":
          d_player["money"] += int(garden.get_price(gx, gy))
          garden.remove_plant(gx, gy)
          
        elif state["menu"]["options"][option] == "Déplacer":
          state["cell_to_move"] = [gx, gy]
          state["game_mode"] = GAME_MODE_MOVE
        
        elif state["menu"]["options"][option] == "Améliorer":
          go_to_upgrade_mode(gx, gy)
          
        state["menu"] = None
    return # seulement mettre à jour le menu
  
  # mettre à jour la case sélectionnée
  update_cursor_selection()
  gridx = state["grid_pos"][0]
  gridy = state["grid_pos"][1]
  
  if not state["dont_do_planting"]: # ne pas mettre à jour le système du clique gauche
    if inputs.check_mouse_click(globals.MOUSE_LEFT):
      p_plant = g_garden["tiles"][gridy][gridx]
      if p_plant != globals.NO_PLANT:
        if p_plant["growth"] == 4:
          audioMgr.play_sound(audioMgr.SOUND_POP1)
        player.earn(garden.harvest_plant(gridx, gridy))
      else:
        if d_player["seeds"] > 0:
          # planter une graine
          garden.seed("CCCCCCCCCCCCCC", gridx, gridy)
          d_player["planted_seeds"] += 1
          d_player["seeds"] -= 1
          audioMgr.play_sound(audioMgr.SOUND_POP2)
  
  # déplacer la caméra avec la souris
  update_camera_drag()
   
  if mouse["click"][globals.MOUSE_RIGHT]:
    # si le click droit est cliqué, ouvrir le context menu
    planted = g_garden["tiles"][gridy][gridx]
    if planted != globals.NO_PLANT:
      state["menu"] = interface.menu_init(
        mouse["x"], mouse["y"], # "- 5", petit décalage
        ["Déplacer",
        "Améliorer",
        "",
        "Vendre"],
        150, state["menufont"]
      );
      
      if state["menu"]["x"] < mouse["x"]:
        # le context menu est apparu plus à gauche
        state["menu"]["x"] += 5
      else:
        state["menu"]["x"] -= 5
      
      if state["menu"]["y"] < mouse["y"]:
        # le context menu est apparu plus haut
        state["menu"]["y"] += 5
      else:
        state["menu"]["y"] -= 5

# DESSINER

def draw():
  """
  Dessine la scène.
  
  Args:
  
  Returns:
    NoneType
  """
  pen.clear_screen((0, 0, 0))
  
  # Jardin
  garden.draw()
  
  # Météo
  weather.draw()
  if state["game_mode"] == GAME_MODE_GARDEN:    draw_garden_mode()
  elif state["game_mode"] == GAME_MODE_MOVE:    draw_move_mode()
  elif state["game_mode"] == GAME_MODE_UPGRADE: draw_upgrade_mode()
  # elif state["game_mode"] == GAME_MODE_EXAMINE: draw_examine_mode()

  fault.logs_draw() # Afficher les logs
  # display_fps()

def draw_cursor(color):
  """
  Dessine le curseur de joueur avec une couleur donnée.
  
  Args:
    color (tuple[int, int, int]) : couleur RGB du curseur
  
  Returns:
    NoneType
  """
  pen.draw_rectangle_border(
    camera.apply_x(state["grid_pos"][0] * globals.PLANT_SPACE_X),
    camera.apply_y(state["grid_pos"][1] * globals.PLANT_SPACE_Y),
    globals.PLANT_SPACE_X,
    globals.PLANT_SPACE_Y,
    5,
    30,
    color
  )

seasons = (
  "Printemps",
  "Eté",
  "Automne",
  "Hiver",
)
def draw_upper_hud():
  """
  Dessine le haut de l'HUD (année, infos météo, argent du joueur).
  
  Args:
  
  Returns:
    NoneType
  """
  # afficher date "Année XX"
  interface.box_draw(state["date_box"])
  pen.draw_text(date.get_yearstr(), state["textfont"], state["date_box"]["relx"], state["date_box"]["rely"], globals.COLOR_WHITE, pen.TEXT_ALIGN_CENTER)
  
  # afficher l'année
  pen.draw_text(
    date.get_datestr(),
    state["textfont"],
    320,
    state["date_box"]["rely"] - 20,
    globals.COLOR_WHITE,
    pen.TEXT_ALIGN_LEFT
  )
  
  # afficher informations météo
  draw_weather_info()
  
  # afficher argent
  interface.box_draw(state["money_box"])
  pen.draw_text(player.get_money_str(), state["textfont"], state["money_box"]["relx"], state["money_box"]["rely"], globals.COLOR_WHITE, pen.TEXT_ALIGN_CENTER)

def get_sign_for_temp_level(temp_level):
  """
  Retourne " (froid)" ou " (chaud)" en fonction du niveau
  de température.
  
  Args:
    temp_level (float) : niveau de température.
  
  Returns:
    str
  """
  if temp_level < 0:
    return " (froid)"
  elif temp_level > 0:
    return " (chaud)"
  return ""

def draw_weather_info():
  """
  Dessine les informations météo.
  
  Args:
  
  Returns:
    NoneType
  """
  d_weather = globals.gameState["weather"]
  d_garden = globals.gameState["garden"]
  
  # température
  temperature_text = "Température: " + str(int(d_weather["temperature"])) + "°C"
  pen.draw_text(temperature_text, state["textfont"], 30, 120, globals.COLOR_WHITE, pen.TEXT_ALIGN_LEFT)
  
  niv_temp = abs(d_garden["temp_level"])
  niv_temp_sign = get_sign_for_temp_level(d_garden["temp_level"])
  
  niv_vent_text  = "Niv. Vent: "  + str(util.dec_precis(d_garden["wind_level"], 2))
  niv_pluie_text = "Niv. Pluie: " + str(util.dec_precis(d_garden["rain_level"], 2))
  niv_temp_text  = "Niv. Temp.: " + str(util.dec_precis(niv_temp, 2)) + niv_temp_sign
  niv_text = niv_vent_text + "\n" + \
             niv_pluie_text + "\n" + \
             niv_temp_text
  pen.draw_text(niv_text, state["textfont"], 30, 170, globals.COLOR_WHITE, pen.TEXT_ALIGN_LEFT)

def draw_lower_hud():
  """
  Dessine le bas de l'HUD (graines du joueur et bouton acheter graines).
  
  Args:
  
  Returns:
    NoneType
  """
  draw_player_seeds() # afficher les graines du joueur
    
# UPGRADE MODE

def draw_upgrade_mode():
  """
  Dessine le mode "Améliorer"
  
  Args:
  
  Returns:
    NoneType
  """
  # Dessiner le bord de la plante à améliorer
  pen.draw_rectangle_border(
    camera.apply_x(state["cell_upgrade"][0] * globals.PLANT_SPACE_X),
    camera.apply_y(state["cell_upgrade"][1] * globals.PLANT_SPACE_Y),
    globals.PLANT_SPACE_X,
    globals.PLANT_SPACE_Y,
    5,
    30,
    globals.COLOR_WHITE
  )
  
  # Dessiner le bord de la plante survolée
  draw_cursor(globals.COLOR_GREY)
  
  # Description
  x = globals.gameState["width"]/2 - 250
  y = globals.gameState["height"]-230
  pen.draw_rectangle_fill(x-15, y-10, 520, 110, 0, globals.COLOR_BLACK)
  
  text = "Sélectionnez une amélioration."
  if state["upgrade_idx"] >= 0:
    idx = state["upgrade_idx"]
    text = upgrade_texts[idx][0]
    text += " - " + util.money_str(state["upgrade_prices"][idx])
    text += "\n" + upgrade_texts[idx][1]
    
  pen.draw_text(
    text,
    state["menufont"],
    x,
    y,
    globals.COLOR_WHITE,
    pen.TEXT_ALIGN_LEFT
  )
  
  # Interface
  draw_upper_hud()
  # px = state["cell_upgrade"][0]
  # py = state["cell_upgrade"][1]
  # draw_plant_info(px, py)
  
  # Boutons
  for i in range(4):
    interface.button_draw(state["upgrade_buttons"][i])

def display_fps():
  """
  Dessine les FPS (frames par secondes).
  Cette fonction est utilisée pour vérifier les performances
  du jeu.
  
  Args:
  
  Returns:
    NoneType
  """
  fps_text = "FPS " + str(int(globals.gameState["clock"].get_fps()))
  pen.draw_text(fps_text, state["textfont"], 30, 120, globals.COLOR_WHITE, pen.TEXT_ALIGN_LEFT)

# GARDEN MODE

def draw_garden_mode():
  """
  Dessine le mode de base (Jardin)
  
  Args:
  
  Returns:
    NoneType
  """
  draw_cursor(globals.COLOR_WHITE)
  
  # Interface
  # afficher le HUD
  if not state["hide_hud"]:
    draw_upper_hud()
    draw_lower_hud()
    
    if state["frozen"]:
      # text
      pen.draw_text_background(
        "Le jeu est en gel.\nAppuyez sur G pour reprendre.",
        state["textfont"],
        0.5 * globals.gameState["width"],
        150,
        20,
        0.0,
        globals.COLOR_WHITE,
        globals.COLOR_BLACK,
        pen.TEXT_ALIGN_CENTER
      )
    
    # Dessiner les informations de la plante
    px = state["grid_pos"][0]
    py = state["grid_pos"][1]
    draw_plant_info(px, py)
  
  interface.menu_draw(state["menu"])

def draw_plant_info(px, py):
  """
  Dessine la boîte d'informations de la plante.
  
  Args:
    px (int) : indice x de la plante
    py (int) : indice y de la plante
  
  Returns:
    NoneType
  """
  p_plant = garden.get_plant(px, py)
  if p_plant != globals.NO_PLANT:
    centerpos = util.norm2screen(0.5, 0.5)
    width = 500
    height = 400
    x = globals.gameState["width"] - 520
    y = 120
    pen.draw_rectangle_fill(x, y, width, height, 0, globals.COLOR_BLACK)
    pen.draw_rectangle_border(x, y, width, height, 5, 0, globals.COLOR_WHITE)
    
    fr = util.dec_precis(p_plant["fire_resistance"] + p_plant["boost_fire_resistance"], 3)
    wr = util.dec_precis(p_plant["water_retention"] + p_plant["boost_water_retention"], 3)
    fx = util.dec_precis(p_plant["flexibility"] + p_plant["boost_flexibility"], 3)
    cr = util.dec_precis(p_plant["cold_resistance"] + p_plant["boost_cold_resistance"], 3)
    health = p_plant["health"]
    text = \
      "Rés. Chaleur: "  + str(fr) + "\n" + \
      "Rét. d'Eau: "    + str(wr) + "\n" + \
      "Rés. au Froid: " + str(cr) + "\n" + \
      "Rés. au Vent: "  + str(fx) + "\n" + \
      "Santé: "         + str(int(health)) + "\n"
    pen.draw_text(text, state["textfont"], x + 20, y + 20, globals.COLOR_WHITE, pen.TEXT_ALIGN_LEFT)

def draw_player_seeds():
  """
  Dessine le nombre de graines du joueur et le bouton "Acheter une graine"
  
  Args:
  
  Returns:
    NoneType
  """
  player_seeds = globals.gameState["player"]["seeds"]
  seeds_text = "Vous avez " + str(player_seeds) + " graine"
  if player_seeds != 1:
    seeds_text += "s"
    
  pen.draw_text(
    seeds_text,
    state["textfont"],
    globals.gameState["width"]-40,
    globals.gameState["height"]-130,
    globals.COLOR_WHITE,
    pen.TEXT_ALIGN_RIGHT
  )
  
  interface.button_draw(state["buy_button"])

# MOVE MODE

def draw_move_mode():
  """
  Dessine le mode "Déplacer"
  
  Args:
  
  Returns:
    NoneType
  """
  d_garden = globals.gameState["garden"]
  
  # Curseur de l'ancienne position
  cx = state["cell_to_move"][0]
  cy = state["cell_to_move"][1]
  pen.draw_rectangle_fill(
    camera.apply_x(cx * globals.PLANT_SPACE_X),
    camera.apply_y(cy * globals.PLANT_SPACE_Y),
    globals.PLANT_SPACE_X,
    globals.PLANT_SPACE_Y,
    30,
    globals.COLOR_BLACK + (170, )
  )
  pen.draw_rectangle_border(
    camera.apply_x(cx * globals.PLANT_SPACE_X),
    camera.apply_y(cy * globals.PLANT_SPACE_Y),
    globals.PLANT_SPACE_X,
    globals.PLANT_SPACE_Y,
    5,
    30,
    globals.COLOR_GREY
  )
  
  # dessiner la nouvelle plante à la position du curseur
  draw_cursor(globals.COLOR_WHITE)
  gx = camera.apply_x(state["grid_pos"][0] * globals.PLANT_SPACE_X)
  gy = camera.apply_y(state["grid_pos"][1] * globals.PLANT_SPACE_Y)
  gx += globals.PLANT_SPACE_X / 2
  gy += globals.PLANT_SPACE_Y / 2 + 30
  plant.draw(d_garden["tiles"][cy][cx], gx, gy, globals.BRANCH_BASE_LENTH)
    
  move_text = "• Cliquez sur une case vide pour déplacer une plante\n• Cliquez sur une autre plante pour l'échanger"
  pen.draw_text(
    move_text,
    state["textfont"],
    globals.gameState["width"]/2 - 370,
    0.75 * globals.gameState["height"],
    globals.COLOR_WHITE,
    pen.TEXT_ALIGN_LEFT
  )

def close():
  """
  Supprime les données de la scène.
  
  Args:
  
  Returns:
    NoneType
  """
  global state
  if not no_reloading:
    state.clear()