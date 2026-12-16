#!/bin/bash
# save.sh url file-name(q222.webp)
cd /home/user/kun-learner-profile
curl -s -o work/raw/g6cmb_$2.png "$1"
GRADE=6 python3 -I work/tools.py scene work/raw/g6cmb_$2.png "output/grade 6/CMB/$2.webp"
