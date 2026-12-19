#!/bin/bash
curl -s -o /home/user/kun-learner-profile/work/raw/g11rar_$1.png "$2"; python3 -I -c "from PIL import Image;print('$1',Image.open('/home/user/kun-learner-profile/work/raw/g11rar_$1.png').size)"
