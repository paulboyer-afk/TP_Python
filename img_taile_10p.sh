#/bin/bash

opj_decompress -i raw_images/img.jp2 -o raw_images/img.pgm
convert raw_images/img.pgm -resize "10%" raw_images/img2.pgm
open raw_images/img2.pgm
