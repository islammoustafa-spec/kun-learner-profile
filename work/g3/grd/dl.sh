#!/bin/bash
# usage: dl.sh url name outfile  (scene)
cd /home/user/kun-learner-profile
curl -s -o work/raw/g3grd_$2.png "$1" && GRADE=3 python3 -I work/tools.py scene work/raw/g3grd_$2.png "output/grade 3/GRD/$3.webp"
