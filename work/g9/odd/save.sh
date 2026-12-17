#!/bin/bash
# usage: save.sh url rawname qN
cd /home/user/kun-learner-profile
curl -s -o work/raw/$2.png "$1" && GRADE=9 python3 -I work/tools.py scene work/raw/$2.png "output/grade 9/ODD/$3.webp"
