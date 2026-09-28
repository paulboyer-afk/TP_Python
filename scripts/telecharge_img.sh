#!/bin/bash

while read -r url; do
	wget -nc -P raw_images/ -q $url
	echo $url |awk -F'/' '{ print "./raw_images/" $NF }'
done
