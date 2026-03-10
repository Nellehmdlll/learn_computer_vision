# Apprentissage de la Vision par Ordinateur (Computer Vision)

Ce dépôt est une collection de scripts Python utilisant la bibliothèque **OpenCV** permettant de comprendre et de mettre en pratique les concepts fondamentaux de la vision par ordinateur et du traitement d'images.

## 📂 Structure du projet

Le projet est divisé en plusieurs sous-dossiers, chacun couvrant une technique spécifique de traitement d'images :

- **`convolution/`** : Application de filtres et noyaux de convolution basiques.
- **`filtre_gaussien/`** : Floutage d'image pour la réduction de bruit via des filtres gaussiens.
- **`sobel/`** : Détection de contours et calcul des gradients de l'image (dérivées en X et en Y) à l'aide des filtres de Sobel.
- **`laplacien/`** : Utilisation du filtre Laplacien pour la détection des zones de changement rapide d'intensité (contours). Attention : le Laplacien est très sensible au bruit.
- **`detection_de_contours/`** : Autres algorithmes classiques pour détecter des contours (Canny, etc.).
- **`bonne_pipeline1.py`** : Script consolidant plusieurs de ces étapes en un pipeline de traitement d'image complet (ex: Lecture -> Flou -> Détection de contours).

## 🚀 Prérequis et Installation

Vous aurez besoin de Python et d'OpenCV pour exécuter ces scripts.

```bash
# Installation des dépendances via pip
python -m pip install opencv-python
```

## 💻 Exécution

Pour exécuter n'importe quel script, placez-vous de préférence dans son dossier (pour que les scripts puissent trouver leurs images associées) et lancez-le avec Python. Par exemple :

```bash
cd laplacien
python laplacien.py
```

*Note : Les scripts affichant des images contiennent un `cv2.waitKey(0)`. Il vous suffira de sélectionner la fenêtre de l'image et d'appuyer sur n'importe quelle touche de votre clavier pour la fermer et terminer l'exécution du script.*
