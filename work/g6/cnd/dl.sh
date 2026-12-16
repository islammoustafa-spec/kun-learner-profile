#!/bin/bash
# usage: dl.sh URL name  -> work/raw/g6cnd_name.png
curl -s -o "work/raw/g6cnd_$2.png" "$1" && python3 -c "from PIL import Image;print(Image.open('work/raw/g6cnd_$2.png').size)"
