# TP : Eruption solaire et transit de Mercure, à partir des données AIA SDO

## Introduction

__Auteurs:__ **Bilal Bouamer** et **Paul Boyer**

Voici le rapport du TP2 des outils du logiciel libre pour l'ingénieur.
La plupart des scripts sont dans le répertoire `scripts/` et sont à appeler dans le répertoire contenant ce rapport.


## Script get_index.sh
Le script se contente d'appeler `lynx` avec une URL formée par les arguments en entrée:
```bash
lynx -dump -listonly "https://www.dce-cs.fr/data/aia/images/$3/$2/$1/$4/"
```
avec
- `$1` : jour
- `$2` : mois
- `$3` : année
- `$4` : longueur d'onde (lambda)

L'énoncé suggère de télécharger le contenu de la page dans un fichier, puis de l'afficher avec cat.
On aurait pu donc faire:
```bash
lynx -dump -listonly "https://www.dce-cs.fr/data/aia/images/$3/$2/$1/$4/" > temp.txt
cat temp.txt
```

On stocke le résultat de cette commande dans un fichier `scripts/09_05_2016_211`


## Test du script decode_musset.awk

Résultat de `awk -f decode_musset.awk musset_sand.txt`:
```
Quand Voulez-vous Vous Que Je Couche Avec Vous ?
```

La phrase n'a pas de sens: le `-vous` est de trop. On peut corriger ça en ajoutant le tiret comme séparateur de champ (_field separator_, variable `FS`):

```awk
BEGIN { ORS = " "; FS="[- ]" }
{ print $1 }
END { print "? \n" }
```

## Script extract_url.sh

On filtre l'entrée standard avec une expression régulière pour ne garder que les lignes contenant une URL:
```bash
awk '/https:\/\/.*\.jp2/ { print $2 }'
```

Le premier champ (`$1`) est un nombre que l'on ignore. Le second (`$2`) correspond à l'URL, donc c'est lui qu'on affiche.

__Test:__

```bash
% cat scripts/09_05_2016_211 | ./scripts/extract_url.sh | head -5
https://www.dce-cs.fr/data/aia/images/2016/05/09/211/2016_05_09__00_00_10_63__SDO_AIA_AIA_211.jp2
https://www.dce-cs.fr/data/aia/images/2016/05/09/211/2016_05_09__00_00_34_63__SDO_AIA_AIA_211.jp2
https://www.dce-cs.fr/data/aia/images/2016/05/09/211/2016_05_09__00_01_10_63__SDO_AIA_AIA_211.jp2
https://www.dce-cs.fr/data/aia/images/2016/05/09/211/2016_05_09__00_01_46_62__SDO_AIA_AIA_211.jp2
https://www.dce-cs.fr/data/aia/images/2016/05/09/211/2016_05_09__00_02_22_62__SDO_AIA_AIA_211.jp2
```

On obtient bien une liste des URLs.

## Script all.sh

Avec un tube:
```bash
scripts/get_index.sh $1 $2 $3 $4 |scripts/extract_url.sh
```

## Script telecharge_img.sh

On peut parcourir les lignes (avec une URL par ligne) de l'entrée standard et les télécharger les unes après les autres:
```bash
while read -r url; do
	wget -nc -P raw_images/ -q $url
done
```

On aurait aussi pu, si on se contente de télécharger les images, utiliser l'option `-i` de `wget`:
```
       -i file
       --input-file=file
           Read URLs from a local or external file.  If - is specified as
           file, URLs are read from the standard input.  (Use ./- to read
           from a file literally named -.)
```
On aurait
```bash
wget -nc -I raw_images/ -q -i -
```
Mais cette solution ne convient pas si on veut, en plus, afficher quelque chose de spécifique pour chaque URL (ce qui est fait dans la partie suivante).

## Appel à telecharge_img.sh dans all.sh

On ajoute la ligne suivante dans la boucle du script de téléchargement:
```bash
echo $url |awk -F'/' '{ print "./raw_images/" $NF }'
```
Elle permet d'afficher, pour chaque URL, le chemin vers l'image téléchargée.

On ajoute ensuite un nouveau tube dans `all.sh`:
```bash
scripts/get_index.sh $1 $2 $3 $4 |scripts/extract_url.sh |scripts/telecharge_img.sh
```

## Traitement des images

Le script `img_taille_10p.sh` permet de convertir `raw_images/img.jp2` en pgm puis redimensionner `img.pgm` à 10% de sa taille et de la convertir en `img2.jpg` avant d'ouvrir l'image avec la commande `open`.

Le script `scripts/convert_img.sh` automatise ce processus pour chaque liens vers des images, donnés en entrée standard.
Comme pour le script `telecharge_img.sh`, on peut parcourir les lignes de l'entrée standard avec une boucle `for`.
On affiche à chaque fois le chemin vers l'image résultante obtenue:
```bash
    nouveau2=$(echo $nouveau |sed 's/.pgm/.jpg/')
    # ...
    echo $nouveau2
```

## Incrustation de la date et de l'heure

Le script `ecrit_date.sh` lit chaque ligne (donc chaque chemin vers une image) de l'entrée standard et réalise les quatre étapes avant de produire une nouvelle image avec la date et l'heure dans `postproc_images/`.
La variable `count` est utilisée pour les noms des fichiers résultants, et est incrémentée à chaque tour de boucle (pour chaque nouvelle image):

```bash
count=0

while read -r fichier; do
	# ...
	res=postproc_images/$(printf "%05d" $count)".jpg"
    echo $res
	# ...
	count=$(expr $count + 1)
done
```

Les scripts `scripts/convert_img.sh` et `scripts/ecrit_date.sh` permettent de compléter `scripts/all.sh`:
```bash
scripts/get_index.sh $1 $2 $3 $4 |scripts/extract_url.sh |scripts/telecharge_img.sh |scripts/convert_img.sh |scripts/ecrit_date.sh
```

## La vidéo

On a pu tester tous ces scripts, ainsi que la commande `ffmpeg`, pour produire une vidéo. La totalité des images prenait trop de temps à télécharger, donc nous n'avons utiliser qu'une partie de celle-ci. La vidéo était donc un peu courte.

Pour les couleurs, nous avons utilisé un autre gradient, plus lumineux: `soleil_gradient.jpg`.
Le script `colorize.sh` permet de produire une version colorisée des images de `postproc_images` dans un autre dossier `postproc_images2`.