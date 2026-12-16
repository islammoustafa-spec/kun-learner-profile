#!/bin/bash
# dl.sh name url outpath
cd /home/user/kun-learner-profile
curl -s -o work/raw/g6equ_$1.png "$2" && GRADE=6 python3 -I work/tools.py scene work/raw/g6equ_$1.png "$3" && echo ok
