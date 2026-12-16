#!/bin/bash
# usage: dl.sh URL qN
cd /home/user/kun-learner-profile
curl -s -o work/raw/g6inf_$2.png "$1" && GRADE=6 python3 -I work/tools.py scene work/raw/g6inf_$2.png "output/grade 6/INF/$2.webp" && echo done
