#/bin/bash

while read -r ancien; do
	nouveau=$(printf "images/"; (echo $ancien |awk -F'/' '{ print $NF }' |sed 's/.jp2/.pgm/'))
	opj_decompress -i $ancien -o $nouveau &> /dev/null
	nouveau2=$(echo $nouveau |sed 's/.pgm/.jpg/')
	convert $nouveau -resize "10%" $nouveau2 &> /dev/null
	rm $nouveau
	echo $nouveau2
done
