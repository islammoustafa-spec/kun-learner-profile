cd /home/user/kun-learner-profile
while read n raw a b c d; do
 CH=$(( (d-b-110)/4 )); [ $CH -gt 130 ] && CH=130
 CW=$(( CH*2 )); [ $CW -gt 260 ] && CW=260
 CH=$CH CW=$CW python3 work/g10/cmb/draw.py q work/raw/$raw.png /tmp/claude-0/s/365946204365/scratchpad/c/f$n.png $a $b $c $d
 python3 -c "from PIL import Image;Image.open('/tmp/claude-0/s/365946204365/scratchpad/c/f$n.png').convert('RGB').resize((1672,941)).save('output/grade 10/CMB/q$n.webp',quality=90)"
done < work/g10/cmb/bx.txt
