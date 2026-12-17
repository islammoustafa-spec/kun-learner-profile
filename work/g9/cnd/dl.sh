#!/bin/bash
# usage: dl.sh URL name -> work/raw/g9cnd_name.png
curl -s -o "work/raw/g9cnd_$2.png" "$1" && python3 -I -c "from PIL import Image;print(Image.open('work/raw/g9cnd_$2.png').size)"
