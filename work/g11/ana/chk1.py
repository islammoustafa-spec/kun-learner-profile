from icons11 import *
def sheet(ics,p,cols=6,cell=330):
    rows=(len(ics)+cols-1)//cols; W=Image.new('RGB',(cols*cell,rows*cell),(242,242,242))
    for i,ic in enumerate(ics):
        ic=bbox_crop(ic); ic.thumbnail((cell-20,cell-20)); W.paste(ic,((i%cols)*cell+10,(i//cols)*cell+10),ic)
    W.save('/tmp/claude-0/s/365946204365/scratchpad/ana11/'+p)
sheet([cube1(),cube_slices(),cube8(),f_flag(300,0),f_flag(300,135),f_key(N_(520),400,90),f_key(N_(520),400,225),f_key(N_(520),400,315),
 shape6('sq',220,'fill'),shape6('tri',220,'hollow'),shape6('ci',220,'stripe'),shape6('heart',220,'stripe'),shape6('star',220,'fill'),shape6('hex',220,'hollow'),
 shape8('pen',300,False,True,180),shape8('ar',300,True,False,90),cell_sq(300,4),cell_sq(300,2),cell_ci(300,4),cell_ci(300,1)],'i2.png')
sheet([pattern6('snow','wedge',300),pattern6('win','wedge',300),pattern6('snow','full',300),pattern6('win','full',300),pattern6('win','half',300),
 map_icon('rect',400,300),map_icon('round',400,400),map_icon('rect',400,300,True),map_icon('round',400,400,True)],'i3.png')
