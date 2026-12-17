#!/bin/bash
# usage: save.sh <qN> <url> <creationid>
cd /home/user/kun-learner-profile
curl -s -o work/raw/g9inf_$1_$3.png "$2" && GRADE=9 python3 -I work/tools.py scene work/raw/g9inf_$1_$3.png "output/grade 9/INF/$1.webp" && echo ok
