rootpath=None
import os
if(rootpath==None):
    Binpath=os.path.realpath(os.sys.argv[0])
    Binpath=os.path.dirname(Binpath)
    rootpath=os.path.dirname(Binpath)
    #print(rootPath)
    