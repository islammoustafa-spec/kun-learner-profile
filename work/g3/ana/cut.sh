#!/bin/bash
# usage: cut.sh q letters thr
cd /home/user/kun-learner-profile/work
GRADE=3 python3 -I ana/cut2.py raw/ana3-g$1.png "/home/user/kun-learner-profile/output/grade 3/ANA" q$1 $2 $3
