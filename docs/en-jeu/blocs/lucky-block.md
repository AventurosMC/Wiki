---
description: Un bloc qui déclenche un événement aléatoire, bénéfique ou maléfique, lorsqu'un joueur l'ouvre.
---

# Lucky Block

![Lucky Block](../../images/blocks/gui_lucky_block.png){ .block-gui }

Le Lucky Block est un bloc en verre partiellement transparent, non opaque, de dureté 0.8 et de résistance 1200. Un clic droit dessus ouvre une petite interface contenant un bouton : cliquer dessus consomme le bloc (remplacé par de l'air) et déclenche un événement aléatoire 5 ticks plus tard, déclenché par le serveur. Un message toast s'affiche alors chez le joueur, coloré selon la rareté de l'événement : jaune (commun), bleu-violet (rare) ou rose (épique). La rareté dépend du poids de l'événement : poids inférieur ou égal à 0.8 → épique, inférieur ou égal à 1 → rare, sinon commun.

## Obtention

Il n'existe pas de recette pour le Lucky Block. En survie, on peut en obtenir 1 à 3 en ouvrant un Lucky Block ayant déclenché l'événement « Chanceux ».

## Utilisation

Faire un clic droit sur le bloc, puis cliquer sur le bouton de l'interface pour l'ouvrir : le bloc disparaît et l'événement se produit. Un Lucky Block peut porter un événement forcé (indiqué dans l'infobulle de l'item) : dans ce cas, c'est toujours cet événement qui se déclenche, quel que soit le hasard.

## Les événements

Le serveur tire l'un des 38 événements suivants, selon leur poids relatif (total des poids : 157.45). Le tableau liste le message affiché en français, le poids, la probabilité et l'effet de chaque événement, du plus fréquent au plus rare.

| Événement | Poids | Probabilité | Rareté | Effet |
|---|---|---|---|---|
| Fontaine de TNT | 18 | 11.43 % | Commun | Fait jaillir 10 à 20 TNT au-dessus du bloc, dont environ les deux tiers sont factices et disparaissent avant d'exploser. |
| Rien ? | 13 | 8.26 % | Commun | Aucun effet immédiat ; une fois sur quatre, téléporte le joueur à la couche 255 dans une cage de verre qui disparaît après 10 à 20 secondes. |
| Poissons | 12 | 7.62 % | Commun | Fait apparaître 4 poissons crus, 1 à 6 de chaque type aléatoire. |
| Tour de TNT | 12 | 7.62 % | Commun | Fait tomber une colonne de TNT (blocs tombants) sur un bloc de redstone placé à la place du Lucky Block. |
| Puits de minerais | 9 | 5.72 % | Commun | Fait jaillir sous le bloc, une fois par seconde pendant 7 secondes, 1 à 3 minerais d'aventurium (20 %), de galactium (30 %) ou d'electronium (50 %). |
| Terre | 8 | 5.08 % | Commun | Remplace le bloc par de la terre, surmontée d'un panneau humoristique. |
| ObsiTrap | 7 | 4.45 % | Commun | Enferme le joueur dans une petite cage d'obsidienne remplie d'eau. |
| Fusée | 7 | 4.45 % | Commun | Propulse le joueur dans les airs comme une fusée. |
| Chanceux | 6 | 3.81 % | Commun | Fait apparaître 1 à 3 Lucky Blocks. |
| Block de minerai | 6 | 3.81 % | Commun | Remplace le bloc par un bloc d'aventurium (20 %), de galactium (30 %) ou d'electronium (50 %), accompagné d'un éclair. |
| Mobs | 6 | 3.81 % | Commun | Invoque 40 monstres aléatoires dans un rayon de 10 blocs autour du bloc. |
| C'est lourd | 5 | 3.18 % | Commun | Fait tomber une enclume sur le joueur depuis 20 blocs de haut. |
| Un véritable monde de ... | 5 | 3.18 % | Commun | Transforme les environs en un « monde » du matériau tiré au sort : aventurium, galactium, electronium, diamant, or, fer, charbon, ou feu/magma, ou neige. |
| Je suis bourré | 4 | 2.54 % | Commun | Donne 15 secondes de nausée au joueur. |
| Tour de mob | 4 | 2.54 % | Commun | Empile 4 à 8 monstres hostiles aléatoires les uns sur les autres. |
| Mauvaise surprise | 3 | 1.91 % | Commun | Aveugle et ralentit le joueur pendant 15 secondes, puis fait apparaître un cercle de monstres hostiles autour de lui. |
| Inventaire chaotique | 3 | 1.91 % | Commun | Mélange aléatoirement tout le contenu de l'inventaire du joueur. |
| Table d'enchant | 3 | 1.91 % | Commun | Place une table d'enchantement entourée de 15 bibliothèques, avec du lapis qui tombe du ciel dessus. |
| Géant | 3 | 1.91 % | Commun | Invoque un géant. |
| J'ai faim | 3 | 1.91 % | Commun | Applique 60 secondes de faim de niveau IV, limite la barre de faim à 10 et annule la saturation. |
| Lapin Tueur | 3 | 1.91 % | Commun | Invoque le lapin tueur, qui poursuit le joueur. |
| Slenderman | 3 | 1.91 % | Commun | Aveugle le joueur pendant 30 secondes et invoque un Enderman qui le poursuit, avec le son de l'Enderman. |
| AventuroBoss | 2 | 1.27 % | Commun | Inscrit le joueur au combat contre le boss AventuroBoss (« Maintenant, bats-toi »). |
| Bedrock | 2 | 1.27 % | Commun | Remplace le bloc par de la bedrock surmontée d'un panneau « Ceci est maintenant ton problème ». |
| One-Shot | 2 | 1.27 % | Commun | Réduit la vie du joueur à 1 point de vie. |
| Grappin ! | 1 | 0.63 % | Rare | Fait apparaître un grappin. |
| Météorite | 1 | 0.63 % | Rare | Appelle une météorite (boule de feu de puissance 7 à 20) qui s'écrase à une soixantaine de blocs du bloc. |
| Durabilité aléatoire | 1 | 0.63 % | Rare | Applique une durabilité aléatoire à chaque objet de l'inventaire du joueur. |
| Orage | 1 | 0.63 % | Rare | Déclenche un orage avec des éclairs aléatoires autour du joueur pendant un moment. |
| Disque Troll | 1 | 0.63 % | Rare | Fait apparaître un disque troll (musique « D1ofAquavibe - The Party Troll »). |
| Baguette Laser ! | 0.75 | 0.48 % | Épique | Fait apparaître une baguette laser. |
| Totem ? | 0.75 | 0.48 % | Épique | Fait apparaître un totem : 80 % de totem classique, 20 % de totem de mortalité. |
| Labyrinthe | 0.7 | 0.44 % | Épique | Génère un labyrinthe de 25x25 blocs centré sur le joueur et l'y téléporte. |
| Server Closed | 0.5 | 0.32 % | Épique | Expulse le joueur du serveur avec le message « Server Closed ». |
| Mjöllnir | 0.5 | 0.32 % | Épique | Fait apparaître Mjöllnir. |
| Oeuf de dragon ! | 0.125 | 0.08 % | Épique | Fait tomber un œuf de dragon depuis 20 blocs au-dessus du bloc. |
| Anneau ! | 0.125 | 0.08 % | Épique | Fait apparaître un anneau au hasard : téléportation, invisibilité, force ou fortune. |
| Vie / 2 | 0 | 0 % | Épique | Impossible en tirage aléatoire (poids 0) : divise par deux la vie maximale du joueur pendant 30 secondes. Ne peut survenir que sur un Lucky Block à événement forcé. |

## Voir aussi

- [Les items](../items/index.md)
