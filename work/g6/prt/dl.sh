#!/bin/bash
# usage: dl.sh name url qfile
cd /home/user/kun-learner-profile
curl -s -o work/raw/g6prt/$1.png "$2" && GRADE=6 python3 -I work/tools.py scene work/raw/g6prt/$1.png "output/grade 6/PRT/$3.webp" && echo ok
