#!/bin/bash
# gc.sh url n q letters
cd /home/user/kun-learner-profile
curl -s -o work/raw/g3grd_g$2.png "$1" && python3 -I work/grd/cut2.py work/raw/g3grd_g$2.png "output/grade 3/GRD" q$3 $4
