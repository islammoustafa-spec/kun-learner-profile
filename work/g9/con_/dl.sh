#!/bin/bash
# usage: dl.sh name url
curl -s -o /home/user/kun-learner-profile/work/raw/$1.png "$2" && python3 -I -c "
from PIL import Image;im=Image.open('/home/user/kun-learner-profile/work/raw/$1.png');print(im.size)"
