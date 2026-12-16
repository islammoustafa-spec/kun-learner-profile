from glib import *
S=lambda p: stripes(.075)
def T(spec):
    k=spec[0]
    if k=='tri': return tri(spec[1]=='up', {'plain':None,'striped':stripes(.075),'dotted':dotpat()}[spec[2]])
    if k=='dots': return dots_tile(spec[1])
    if k=='tool': return tool(spec[1])
    if k=='clock': return clock(spec[1])
    if k=='sms': return sms(spec[1],spec[2])
    if k=='bars': return bars(spec[1])
    if k=='plane': return plane(spec[1],spec[2])
    if k=='tbox': return toolbox(spec[1],{'plain':None,'striped':stripes(.07),'dotted':dotpat(.1,.028)}[spec[2]])
    if k=='basket': return basket(spec[1],{'plain':None,'checked':checks(.07)}[spec[2]])
    raise KeyError(k)
tri_=lambda d,p:('tri',d,p)
ITEMS={}
# panel: list rows of specs (None = empty); answers a-d
ITEMS[41]=dict(n=2,rows=[[tri_('up','plain'),tri_('down','plain')],[tri_('up','striped'),None]],
  ans=[tri_('down','striped'),tri_('up','striped'),tri_('down','plain'),tri_('down','dotted')],key=0)
d=lambda n:('dots',n)
ITEMS[42]=dict(n=3,rows=[[d(1),d(2),d(4)],[d(3),d(6),d(12)],[d(5),d(10),None]],ans=[d(15),d(12),d(10),d(20)],key=3)
tl=lambda k:('tool',k)
ITEMS[43]=dict(n=3,rows=[[tl('compass'),tl('map'),tl('lantern')],[tl('lantern'),tl('compass'),tl('map')],[tl('map'),tl('lantern'),None]],
  ans=[tl('lantern'),('tool','backpack'),tl('compass'),tl('map')],key=2)
ITEMS[44]=dict(n=3,rows=[[d(2),d(3),d(6)],[d(4),d(2),d(8)],[d(3),d(3),None]],ans=[d(6),d(9),d(3),d(12)],key=1)
ITEMS[45]=dict(n=3,rows=[[d(12),d(3),d(4)],[d(20),d(4),d(5)],[d(18),d(6),None]],ans=[d(3),d(12),d(9),d(6)],key=0)
c_=lambda h:('clock',h)
ITEMS[46]=dict(n=3,rows=[[c_(1),c_(3),c_(5)],[c_(3),c_(5),c_(7)],[c_(5),c_(7),None]],ans=[c_(11),c_(7),c_(8),c_(9)],key=3)
s_=lambda a,b:('sms',a,b)
ITEMS[47]=dict(n=3,rows=[[s_('moon','big'),s_('sun','mid'),s_('star','small')],[s_('star','mid'),s_('moon','small'),s_('sun','big')],[s_('sun','small'),s_('star','big'),None]],
  ans=[s_('moon','small'),s_('moon','big'),s_('moon','mid'),s_('star','mid')],key=2)
b_=lambda *a:('bars',tuple(a))
ITEMS[48]=dict(n=3,rows=[[b_('top','right'),b_('right','bottom'),b_('right')],[b_('left','top'),b_('top','bottom'),b_('top')],[b_('bottom','left'),b_('left','right'),None]],
  ans=[b_('left','right'),b_('left'),b_('bottom','left','right'),b_('bottom','right')],key=1)
p_=lambda a,n:('plane',a,n)
ITEMS[49]=dict(n=3,rows=[[p_('up',1),p_('left',2),p_('down',4)],[p_('left',2),p_('down',4),p_('right',8)],[p_('down',4),p_('right',8),None]],
  ans=[p_('up',16),p_('up',12),p_('right',16),p_('down',16)],key=0)
x_=lambda s,p:('tbox',s,p)
ITEMS[50]=dict(n=2,rows=[[x_('small','plain'),x_('big','plain')],[x_('small','striped'),None]],
  ans=[x_('small','striped'),x_('big','plain'),x_('big','dotted'),x_('big','striped')],key=3)
bk=lambda s,p:('basket',s,p)
ITEMS[0]=dict(n=2,rows=[[bk('small','plain'),bk('big','plain')],[bk('small','checked'),None]],ans=[],key=None)
