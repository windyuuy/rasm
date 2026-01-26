
def getVarname(filename):
	import os
	varname=os.path.basename(filename)
	varname=os.path.splitext(varname)[0]
	return varname
	
def saveVarToASM(thevar,fullname):
	theDoc=None
	try:
		theDoc=thevar.getWholeDoc()
	except:
		pass
	if(theDoc!=None):
		fp=open(fullname,'w')
		fp.write(theDoc)
		fp.close()
	else:
		print('rasm : compile unsuccessful or file is just empty or even doesn\'t exists ');
	pass

def initVar(theVar,name):
	theVar.name=name
	import basesign
	theVar.realname=basesign.divsign+theVar.name
	
	basesigns=basesign.basesign
	import rasmvar
	for sign in basesigns:
		basevar=rasmvar.functree()
		basevar.realname=sign
		basevar.name=sign
		basevar.realValue=basevar
		theVar.addvarT(sign,basevar)

def loadfileToVar(filename):
	#print(filename)
	import os
	import rasmvar
	namepart=os.path.splitext(filename)[0]
	varfilename=namepart+'.var'
	rootVar=None
	if(os.path.exists(varfilename)):
		af=open(varfilename,'rb')
		afmodifyTime=af.readline()
		import pickle
		if(os.path.exists(filename)==False):
			rootVar=pickle.load(af)
		else:
			fileinfo=os.stat(filename)
			modifyTime=repr(fileinfo.st_mtime)
			#print(afmodifyTime.decode('utf-8'))
			#print(modifyTime)
			#print(modifyTime==afmodifyTime.decode('utf-8'))
			if(afmodifyTime.decode('utf-8')==(modifyTime+'\n')):
				rootVar=pickle.load(af)
		af.close()
	if(rootVar==None and os.path.exists(filename)):
		#print('load from asm file')
		linelist=rasmvar.getOrganized(filename)
		#testlinelist(linelist)

		dirname=os.path.dirname(filename)
		if(dirname!=''):
			os.chdir(dirname)
			import basesign
			basesign.curpath=dirname
		name_ext=os.path.basename(filename)
		filebasename=os.path.splitext(name_ext)[0]

		rootVar=rasmvar.functree()
		initVar(rootVar,filebasename)
		rootVar.executeContent(linelist)
		rootVar.fixedOnce=True
		
		if(basesign.toCreateVar):
			saveVar(rootVar,filename)
			if(basesign.recordVarHistory):
				#print(basesign.curpath+'/'+rootVar.name)
				rf=open(basesign.VarHistoryrecordPath,'a+')
				filelist=rf.read()
				filelists=filelist.split('\n')
				nametorecord=basesign.curpath+'/'+rootVar.name
				try:
					filelists.index(nametorecord)
				except:
					filelists.append(nametorecord)
					filelist=''.join(filelists)
					rf.write(filelist+'\n')
				rf.close()
		
	elif(rootVar==None):
		print('rasm : there is no such source file '+filename)
	return rootVar
	
def saveVar(theVar,filename):
	import pickle
	import basesign
	import os
	if(os.path.exists(filename)):
		fileinfo=os.stat(filename)
		modifyTime=repr(fileinfo.st_mtime)
		af=open(basesign.curpath+'/'+theVar.name+'.var','wb')
		af.write(str.encode(modifyTime+'\n','utf-8'))
		pickle.dump(theVar,af,2)
		af.close()
	
def prescan(filename):
	import os
	
	import basesign
	if(os.path.isdir(basesign.CachesPath)==False):
		os.mkdir(basesign.CachesPath)
	if(os.path.exists(filename)==False):
		rf=open(basesign.VarHistoryrecordPath,'w')
		rf.close()
	
	cwd=os.getcwd()
	rootVar=loadfileToVar(filename)
	#saveVar(rootVar,filename)
	#filename=filename.replace('.','.rn')
	filename=os.path.splitext(filename)[0]+basesign.asmextname
	if(basesign.toCreateAsm==True):
		saveVarToASM(rootVar,filename)
	if(os.path.exists(filename)):
		os.system('nasm '+filename)
	
	os.chdir(cwd)
	
def excuteContent(filename,content):
	import rasmvar
	import os
	if(filename!=''):
		filebasename=getVarname(filename)
	else:
		filebasename='temp'
	rootVar=rasmvar.functree()
	initVar(rootVar,filebasename)
	rootVar.executeContent(rasmvar.organize(content))
	
def cleanVarFiles():
	import basesign
	rf=open(basesign.VarHistoryrecordPath,'r')
	filelist=rf.read()
	filelists=filelist.split('\n')
	unremovedlist=[]
	import os
	for filename in filelists:
		try:
			#print(filename)
			if(os.path.exists(filename+'.var')):
				os.remove(filename+'.var')
			else:
				unremovedlist.append(filename)
		except:
			unremovedlist.append(filename)
			print('remove '+filename+' failed ')
			pass
	rf.close()
	#filelist=''.join(unremovedlist)
	#rf=open(basesign.VarHistoryrecordPath,'w')
	#rf.write(filelist)
	#rf.close()
	rf=open(basesign.VarHistoryrecordPath,'w')
	rf.close()
	pass
	
def cleanVarhis():
	import basesign
	rf=open(basesign.VarHistoryrecordPath,'w')
	rf.close()
	pass
	
#processfixeddata
	
#def processlinebyline
	
#def copyinlinebody
