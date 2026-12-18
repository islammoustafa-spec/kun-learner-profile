#!/bin/bash
# usage: dl.sh name url
curl -s -o /home/user/kun-learner-profile/work/raw/g10rar_$1.png "$2"; python3 -c "from PIL import Image;print('$1',Image.open('/home/user/kun-learner-profile/work/raw/g10rar_$1.png').size)"
