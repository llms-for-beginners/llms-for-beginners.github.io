from kit import *
# One function per scene id. b[i] is the second at which narration line i starts, so tie every reveal to it.
CH=['1 Idea','2 Method','3 Results']                      # chapter rail
META={'s00':(-1,'','Title'),'s01':(2,'Section 3','Same size, better scores')}   # id: (chapter index, pill, scene title)
FIG={'s01':'Table 1'}                                    # id: paper figure or table it is based on
def s00(b):
    title_slide(b[0],'Example Paper Title','Its subtitle, if it has one','First Author, Second Author, et al.','Institution, Month Year',[('Paper','arxiv.org/abs/0000.00000'),('Code','github.com/owner/repo')])
def s01(b):
    with al(ez(b[0])): pair(90,230,760,'Knowledge',57.4,60.4,b[0]+.3)
    with al(ez(b[0]+1)): tb(90,520,300,90,'Memory','recalls phrases','t'); line([(390,565),(486,565)],MUT,3,1,True); tb(490,520,300,90,'Attention','connects words','g')
    with al(ez(b[1])): code(1030,200,800,[(1,4)],[((3,),b[1]+.5,99)])
    note('From the paper\'s Table 1.')
