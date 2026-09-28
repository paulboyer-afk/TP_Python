#!/bin/bash

while read -r ligne; do
	convert postproc_images/$ligne -colorspace gray soleil_gradient.jpg -clut postproc_images2/$ligne
done
