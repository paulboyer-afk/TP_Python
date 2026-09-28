#!/bin/bash

scripts/get_index.sh $1 $2 $3 $4 |scripts/extract_url.sh |scripts/telecharge_img.sh |scripts/convert_img.sh |scripts/ecrit_date.sh
