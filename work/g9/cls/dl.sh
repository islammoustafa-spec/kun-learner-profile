#!/bin/bash
# usage: dl.sh name url
curl -s -o /home/user/kun-learner-profile/work/raw/g9cls_$1.png "$2"
python3 -c "
from PIL import Image
im=Image.open('/home/user/kun-learner-profile/work/raw/g9cls_$1.png');print('$1',im.size);im.thumbnail((800,800));im.convert('RGB').save('/tmp/claude-0/s/365946204365/scratchpad/$1.jpg')"
