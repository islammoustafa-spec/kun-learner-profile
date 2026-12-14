#!/bin/bash
# usage: dl.sh url name outq
cd /home/user/kun-learner-profile
curl -s -o work/raw/grd_$2.png "$1" && python3 -I work/tools.py scene work/raw/grd_$2.png "output/grade 2/GRD/$3.webp"
