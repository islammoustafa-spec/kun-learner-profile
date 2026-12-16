#!/bin/bash
# usage: dl.sh URL name [q]  -> raw png; if q given also scene webp
cd /home/user/kun-learner-profile
curl -s -o work/raw/g6trn_$2.png "$1" && { [ -n "$3" ] && GRADE=6 python3 -I work/tools.py scene work/raw/g6trn_$2.png "output/grade 6/TRN/$3.webp"; echo done; }
