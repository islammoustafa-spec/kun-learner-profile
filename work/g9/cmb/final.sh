cd /home/user/kun-learner-profile
while read n a b c d ch; do
 CH=${ch:-104} python3 work/g9/cmb/draw.py q work/raw/g9cmb$n.png /tmp/claude-0/s/365946204365/scratchpad/f$n.png $a $b $c $d
 python3 -c "from PIL import Image;Image.open('/tmp/claude-0/s/365946204365/scratchpad/f$n.png').convert('RGB').resize((1672,941)).save('output/grade 9/CMB/q$n.webp',quality=90)"
done < work/g9/cmb/bx.txt
