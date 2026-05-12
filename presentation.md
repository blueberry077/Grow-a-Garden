# Présentation de Grow-a-Garden
*Un projet réalisé par Marc-Daniel DALEBA et Lucas LALLEMAND.*
<p align="center">
  <img src="image.png" alt="image de présentation" width="40%">
</p>

Ce document a été écrit très tard dans la réalisation du projet donc, la plupart des questions y sont répondu dans `docs/FAQ.html`.

## 1 - Présentation globale du projet
### Naissance de l'idée
L'idée d'un jeu de gestion de jardin vient du thème de la compétition "Nature & Informatique". On a décidé de partir sur un jeu de création de plante, avec mutations, utilisant le L-système. Les plantes créées devrait donc résister à la météo. Sauf que, dû à sa complexité sur différents points, il a vite été abandonné pour une simple récursivité. Puis les mutations se sont transformés en améliorations qui rendent le jeu plus simple à comprendre. 

Marc-Daniel DALEBA - L'objectif du projet était de gagner, bien sûr, mais aussi d'apprendre à travailler en équipe selon nos compétences techniques et non-techniques.

## 2 - Organisation du travail
### Présentation de l’équipe
Marc-Daniel DALEBA : Je suis le directeur et le développeur principal du projet. Je programme depuis que j'ai environ 7 ans. Je fais du piano, de la guitare et du dessin, et travailler sur Grow-a-Garden a été une expérience formidable qui m'a poussé au bout de tout ce que j'ai appris durant tant d'années. Je pense avoir passé beaucoup de temps sur le projet surtout en terme de game design, pour être honnête.

Lucas LALLEMAND : Je suis le développeur "secondaire" du projet. Je fait un peu de dessin, je joue aux jeux vidéos, et travailler sur Grow-a-Garden m'a permis d'apprendre à faire un projet à plusieurs, à organiser le projet. Cela m'a permis de d'apprendre à mieux communiquer avec les autres, j'ai passé la plupart du temps sur la documentation.

## 3 - Présentation des étapes du projet
### De l’idée jusqu’à la réalisation du projet.
Marc-Daniel DALEBA - L'idée a beaucoup, beaucoup évoluer durant les 73 jours qui ont suivi la création du projet. La plupart des évolutions sont en fait des simplifications.

## 4 - Validation de l’opérationnalité du projet/de son fonctionnement
### Approches mises en œuvre pour vérifier l’absence de bugs
Marc-Daniel DALEBA - Au moment du dépôt, le jeu était complètement fini, dans les limites posés dû au manque de temps et la compléxité de certaines idées.

### Solutions mise en œuvre pour éviter les bugs
Marc-Daniel DALEBA - Beaucoup de playtests ont été réalisés pour éviter les bugs. Le code présente aucun `assert` mais il y a plusieurs raison:
- Toutes les fonctions sont utilisés par le jeu, donc tout est contrôlé.
- Ne pas réduire la vitesse du jeu. L'affichage prend déjà beaucoup de temps sur le processeur.
- Le code est bien écrit.

## 5 - Ouverture
### Améliorations possibles du jeu
Marc-Daniel DALEBA - Je suis très content de la qualité du jeu honnêtement mais plusieurs choses ne sont pas totalement parfaite. L'ajout de touche clavier pour minimise l'UI force la mémorisation. Également, la plupart des idées originales ont été supprimées et il reste des traces de ses idées dans le code du jeu. Globalement, l'idée et l'expérience du joueur ont réellement été réfléchies avant même l'écriture d'une seule ligne de code.

### Compétences et apprentissages
Durant la création du projet, nous avons appris beaucoup de choses comme:
- de nouveau logiciels:
    - draw.io pour les diagrammes
    - LMMS pour la musique
    - recorder-online pour enregistrer l'écran
    - Canva pour la conversion des vidéos en gifs
    - Aseprite (on l'avait déjà avant le projet) pour le création des images et l'édition des gifs
- la programmation de jeux avec Pygame
- la rédaction de document et d'instruction utilisateur
- la coopération et la communication en équipe
- et tout le processus professionel de la création d'un jeu-vidéo

### Démarche d'Inclusion
Concernant l'inclusion, elle est sur deux aspect:
- **L'inclusion dans l'équipe**
Au moment de la création de l'équipe, étant timide, je n'ai pas osé demander aux autres personnes, fille et garçon, si elles voulaient se joindre à moi. Également, depuis le début, j'avais une idée claire d'à quoi le jeu devrait ressembler et j'ai voulu garder un certain contrôle sur l'idée générale. Une troisième personne devait nous rejoindre mais celle-ci n'ayant pas beaucoup de temps libre, elle aurait ralentit un projet qui a déjà été assez long à finir.
- **L'inclusion en terme d'accessibilité**
Le jeu présente des mécaniques plutôt simples qui ne devraient pas donner le tournis aux joueurs. Toute fois, l'interface peut être quelque fois petites.