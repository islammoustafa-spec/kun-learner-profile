#!/bin/bash
# usage: dl.sh URL name
curl -s -o "work/raw/g10cnd_$2.png" "$1" && python3 -I -c "from PIL import Image;print(Image.open('work/raw/g10cnd_$2.png').size)"
