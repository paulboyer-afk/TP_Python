#!/bin/bash

count=0

while read -r fichier; do
	fichier2=$(basename $fichier |sed -r 's/_([0-9]*)_([0-9]*)__SDO_AIA_AIA_([0-9]*)\.jpg//')
	fichier3=$(echo $fichier2 |sed -r 's/__/ /')
	date=$(echo $fichier3 |awk '{print $1}'|sed -r 's/([0-9]*)_([0-9]*)_([0-9]*)/\3\/\2\/\1/')
	heure=$(echo $fichier3 |awk '{print $2}'|sed -r 's/([0-9]*)_([0-9]*)/\1:\2/')
	res=postproc_images/$(printf "%05d" $count)".jpg"
	echo $res
	convert $fichier -pointsize 20 -fill white -draw "text 0,20 '$date $heure'" $res
	count=$(expr $count + 1)
done
