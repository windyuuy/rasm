import urasm
import os
import sys
argv=sys.argv
fullname=argv[1]
fullname=fullname.replace('\\','/')
fullname=fullname.replace('//','/')
urasm.prescan(fullname)
