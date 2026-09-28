#!/bin/bash

scripts/get_index.sh $1 $2 $3 $4 |scripts/extract_url.sh |scripts/telecharge_img.sh
scripts/get_index.sh $1 $2 $3 $4 |scripts/extract_url.sh |awk -F'/' '{ system(""); print "./raw_images/" $NF  }'
