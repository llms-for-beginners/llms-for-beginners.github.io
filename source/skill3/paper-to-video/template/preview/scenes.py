from blocks import *
CH=['Problem','Idea 1','Idea 2','Together']                         # rail along the top: 4 to 7 short names
kit.SEC={0:'#DDE1E8',1:TX['blue'],2:TX['green'],3:TX['orange']}      # one accent color per chapter
META={'s00':(-1,'','Title'),'s01':(0,'The problem','A short heading')}  # scene: (chapter index, small pill, heading). -1 is the title slide
FIG={}
def s00(b): title_slide(b[0],['A plain question,','over one or two lines?'],['The paper’s real title'],'Team or first authors','Institution, month and year',[('Paper','arxiv.org/abs/0000.00000')])
def s01(b):
    label(960,500,'draw the problem here',cue(0,'problem'))
