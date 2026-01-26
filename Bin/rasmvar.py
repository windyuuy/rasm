def readfile(filename):
	f=open(filename)
	content=f.read()
	f.close()
	return content
	pass;
		
class linestruct():
	line=None
	indent=0
	strlen=0
	
	def set(self,line):
		self.line=line
		self.strlen=len(line)
	
def testlinelist(linelist):
	listlen=len(linelist)
	for i in range(0,listlen-1):
		print(linelist[i].line,linelist[i].indent)

def organize(content):
	#content=content.lstrip('\n');
	#content=content.lstrip('\r');
	#print(content)
	content=content.split('\n');
	content.append('\n')

	conLen=len(content);
	linelist=[]
	import basesign
	lastindent=basesign.curindent
	theindent=basesign.curindent
	indentsign='\t'
	indenttype=0
	
	for i in range(0,conLen):
		thisline=content[i].lstrip(indentsign)
		if(thisline==''):
			theline=linestruct()
			theline.line=''
			linelist.append(theline)
			continue
		theindent=len(content[i])-len(thisline)
		theline=linestruct()
		theline.set(thisline)
		indentdiff= (theindent-lastindent)
		#print(theindent,lastindent,indentdiff)
		'''
		if(indentdiff>0):
			indenttype=1
		elif(indentdiff<0):
			indenttype=-1
		else:
			indenttype=0
		'''
		
		theline.indent=theindent
		linelist.append(theline)
		#print(theline.line,theline.indent)
		
		indentdiff=abs(indentdiff)
		j=1
		for j in range(1,indentdiff):
			theline=linestruct()
			linelist.append(theline)
		
		lastindent=theindent
	basesign.curindent=theindent
	#testlinelist(linelist)
	return linelist
	
def getOrganized(filename):
	return organize(readfile(filename))
	
class xContent(list):
	xlistcount=-1
	xlistlen=0
	
	def thisline(self):
		return self[self.xlistcount]
		
	def nextLine(self):
		self.xlistcount=self.xlistcount+1
		if(self.xlistcount<self.xlistlen):
			theline=self[self.xlistcount]
			return theline
		else:
			print('xlistcount out of range ')
			self.xlistcount=self.xlistcount-1
			return self[self.xlistcount]
			
	def goback(self):
		self.xlistcount=self.xlistcount-1
		
	def isNotEnd(self):
		return (self.xlistcount<self.xlistlen-1)
	
class functree():
	
	def __init__(self):
		self.name=''
		self.realname=''
		self.realContent=[]
		self.realData=[]
		self.SubList=[]
		self.parent=None
		self.realValue=None
		self.initSetList=None
		includedFiles=None
		self.selfinlinetime=0
		self.inlineexittime=0
		isCallable=False
		updataRealname=False
		isFixed=True
		fixedOnce=False
		usedOnce=False
		
	name=''
	realname=''
	realContent=[]
	realData=[]
	SubList=[]
	
	selfinlinetime=0
	inlineexittime=0
	indent=0
	
	isCallable=False
	isFixed=True
	updataRealname=False
	fixedOnce=False
	usedOnce=False
	
	parent=None
	realValue=None
	includedFiles=None
	initSetList=None
	
	i=0
	
	def checkoverSublist(self,varname):
		#print('varname '+varname)
		varnames=varname.split('.')
		#print(varnames)
		subVar=self
		paVar=self
		for varname in varnames:
			paVar=subVar
			subVar=None
			
			for SubList in paVar.SubList:
				if(varname==SubList.name):
					if(SubList.parent.updataRealname==True and SubList.updataRealname==False):
						import basesign
						SubList.realname=basesign.divsign+SubList.name+paVar.realname
					#print(paVar.name)
					#if(paVar.SubList[i].realname==('__'+varname+paVar.realname)):
					subVar=SubList
					subVar.usedOnce=True
					break
			if(subVar==None and len(varnames)>1 and varname==varnames[0]):
				#self.tipE(varname+' is None')
				break
		return subVar
				
	def checkoverDirectlist(self,varname):
		SubResult=self.checkoverSublist(varname)
		if(SubResult!=None):
			return SubResult
		tp=self.parent
		while(tp!=None):
			SubResult=tp.checkoverSublist(varname)
			if(SubResult!=None):
				return SubResult
			tp=tp.parent
		return None
		
	def findVarByName(self,varname):
		SubResult=self.checkoverDirectlist(varname)
		if(SubResult!=None):
			return SubResult
		else:
			SubResult=self.addvarT(varname)
			return SubResult
		return None
		
	def realValueByName(self,varname):
		SubResult=self.findVarByName(varname)
		return SubResult.realValue
		
				
	def executexContent(self,content):
		#print(content.thisline().line)
		while(content.isNotEnd()):
			if(self.executeline(content)==False):
				break;
		pass
		
	def executeContent(self,content):
		theContent=None
		if(type(content)==type([])):
			theContent=xContent(content)
			theContent.xlistlen=len(content)
		else:
			theContent=content
		self.executexContent(theContent)
		
	def findSign(self,word,sign):
		strpos0=word.find('"')
		strpos=word.find("'")
		if(strpos>strpos0 and strpos!=-1):
			strpos=strpos0
		
		signpos=word.find(sign)
		if(signpos<strpos or strpos==-1):
			#signpos+strlen<strpos
			return signpos
			#maybe -1
		else:
			return -1
		pass
		
	def checklinetype(self,theline):
		thisline=theline.line
		if(thisline==None):
			return None
			pass
		else:
			linetype=''
			thisline=thisline.strip(' ');
			thisline=theline.line.rstrip('\t');
			#print(theline.line,theline.strlen,self.indent)
		
		if(thisline==''):
			linetype=self.noneI
		elif(theline.indent>self.indent):
			print('line '+str(self.i)+':\tsomething wrong , indent unexpected !');
		elif(theline.indent<self.indent):
			linetype=self.exitI
			#if > wrong
		elif(thisline[0]=='<' and thisline[theline.strlen-1]=='>'):
			linetype=self.initI
		elif(thisline[0]=='#' and self.findSign(thisline,'<')!=-1):
			linetype=self.copyI
		elif(thisline[0]=='#' and self.findSign(thisline,'<')==-1):
			linetype=self.copyF
		elif(thisline=='jmpback'):
			linetype=self.jmpback
		elif(thisline[0]=='~' or thisline.find('goto ')==0 or thisline.find('jump ')==0):
			linetype=self.jmpM
		#	linetype=self.jmpI
		elif((thisline[0]=='*' and thisline[0:2]!='**') or thisline.find('mark ')==0):
			linetype=self.markM
		elif((self.findSign(thisline,'<')!=-1 and thisline[theline.strlen-1]=='>') or (thisline[0:5]=='call ')):
			linetype=self.callI
		elif(self.isSumOp(thisline)!=False):
			linetype=self.sumI
		elif(self.findSign(thisline,'=')!=-1 and self.findSign(thisline,'==')==-1):
			linetype=self.setI
		elif(thisline[theline.strlen-1]==':'):
			linetype=self.defI
		elif(self.findSign(thisline,':')!=-1):
			linetype=self.defV
		#elif is setting real data
		elif(thisline=='\n'):
			linetype=self.noneI
		elif(thisline=='ret'):
			linetype=self.retS
		else:
			linetype=self.copyT
			
		return linetype
		
	def executeline(self,content):
		theline=content.nextLine()
		#print(theline.line,self.i)
		#print(self.realContent)
		linetype=self.checklinetype(theline)
		if(linetype!=None):
			self.i=self.i+1
			if(linetype==self.defI):
				linetype(content)
			elif(linetype==self.exitI):
				linetype(content)
				return False
				pass
			else:
				linetype(theline)
			return True
		else:
			pass
		pass
	
	def inlineExecute(self,theline):
		pass
		
	def setI(self,theline):
		#print(theline.line,self.name)
		lines=theline.line.split('=')
		lv=None
		rv=None
		lv=self.findVarByName(lines[0])
		if(self.isSum(lines[1])==True):
			line='\t'+'mov '+lv.realValue.realname+','+lines[1]
			self.addline(line)
		else:
			rv=self.findVarByName(lines[1])
			if(rv.realValue==None):
				print('line '+str(self.i)+':\t'+lines[1]+' is not defined in '+theline.line)
				print('\tmaybe you should\'ve used ":" instead of "="')
				#return 
			elif(lv.realValue.realname==rv.realValue.realname):
				pass
			else:
				#print(rv.realname)
				line='\t'+'mov '+lv.realValue.realname+','+rv.realValue.realname
				self.addline(line)
		pass
		
	def defV(self,theline):
		#print(theline.line,self.name)
		theline.line=theline.line.rstrip(' ')
		lines=theline.line.split(':')
		lv=None
		rv=None
		lv=self.findVarByName(lines[0])
		if(self.isRealData(theline)==True):
			#print(theline.line,self.name)
			lv.realValue=lv
			line=lv.realValue.realname+': '+theline.line.split(':')[1]
			self.adddata(line)
		else:
			rv=self.findVarByName(lines[1])
			if(rv.realValue==None):
				print('line '+str(self.i)+':\t'+rv.name+" 's realValue == None")
			lv.realValue=rv.realValue
		pass
		
	def copyT(self,theline):
		#print(theline.line)
		lines=theline.line.split('\t')
		if(len(lines)==1):
			lines=theline.line.split(' ')
		#print(lines)
		cmdhead=lines[0]
		cmdbody=lines[1]
		bodys=cmdbody.split(';')
		if(len(bodys)==2):
			explains=bodys[1]
		else:
			explains=''
		cmdbody=bodys[0]
		bodys=cmdbody.split(',')
		i=0
		for body in bodys:
			if(self.isSum(body)==False):
				body=self.findVarByName(body).realValue.realname
				bodys[i]=body
			i=i+1
		cmdbody=','.join(bodys)
		cmdline=cmdhead+' '+cmdbody+';'+explains
		#self.addline('\t'+theline.line)
		self.addline('\t'+cmdline)
		pass
	
	def defI(self,content):
		theline=content.thisline()
		#print(type(theline.line))
		newvar=self.addvarT(theline.line[0:theline.strlen-1])
		newvar.executexContent(content)
		pass
		
	def initI(self,theline):
		thisline=theline.line[1:theline.strlen-1]
		lines=thisline.split(',')
		pos=0
		linex=[]
		liney=[]
		lineo=[]
		for thisline in lines:
			opsign=None
			pos=pos+1
			tlines=thisline.split(':')
			if(len(tlines)==2):
				opsign=':'
				#print(tlines[1])
				if(tlines[1].find('=')!=-1):
					lines.insert(pos,tlines[1])
					tlines[1]=tlines[1].split('=')[0]
			else:
				tlines=thisline.split('=')
				if(len(tlines)==2):
					opsign='='
				else:
					opsign=''
			lineo.append(opsign)
			linex.append(tlines[0])
			if(len(tlines)==2):
				liney.append(tlines[1])
			else:
				liney.append('')
			if(opsign==':'):
				paraVar=self.findVarByName(tlines[0])
				resline=self.isConst(tlines[1])
				if(resline!=None):
					paraVar.realValue=paraVar
					self.adddata(paraVar.realValue.realname+resline)
				else:
					if(tlines[1].find('<')!=-1):
						nlines=tlines[1].split('<')
						thisVar=self.findVarByName(nlines[0])
					else:
						thisVar=self.findVarByName(tlines[1])
					paraVar.realValue=thisVar.realValue
			else:
				self.findVarByName(tlines[0])
				'''
				print(tlines[0])
				basevar=self.checkoverDirectlist(tlines[0])
				print(type(basevar))
				if(basevar==None):
					basevar=functree()
					basevar.parent=self
					basevar.name=tlines[0]
					basevar.realname='__'+basevar.name+self.realname
					basevar.indent=self.indent+1
					basevar.realValue=basevar
					self.SubList.append(basevar)
				'''
		self.initSetList=[linex,lineo,liney]
		#print(self.initSetList)
		self.realContent.append('')
		#print(self.initSetList)
		pass
	
	def copyI(self,theline):
		#print(theline.line)
		thisline=theline.line.lstrip('#')
		if(thisline.find('<')==-1):
			thisline=thisline+'<>'
		subVar=self.refT(thisline)
		self.extendContent(subVar.realContent)
		pass
		
	def copyF(self,theline):
		thisline=theline.line.lstrip('#')
		lines=thisline.split(' as ')
		endcmd=''
		fullname=''
		if(len(lines)==2):
			endcmd=lines[1]
			thisline=lines[0]
		lines=thisline.split('.',1)
		if(thisline.find('+')!=-1):
			thisline=lines[0].replace('+','.')
		elif(thisline.find('-')!=-1):
			thisline=lines[0].rstrip('-')
		else:
			thisline=lines[0]+'.asm'
		lines.append('')
		cmdline=lines[1]
		cmdlinelen=len(cmdline)

		if(cmdlinelen>=2 and cmdline[cmdlinelen-2:cmdlinelen]=='.*'):
			endcmd=='.*'
			cmdline=cmdline.rstrip('.*')
		
		#is File existed
		fullname=thisline
		tresult=self.fileExistedInFullpath(fullname)
		isFileExisted=tresult
		namepart=tresult
		if(isFileExisted==False):
			print('line '+str(self.i)+':\t'+fullname+" dosen't exists !")
			return False
		else:
			try:
				self.includedFiles.index(namepart)
			except:
				isLoadedModule=False
				srcVar=self.indexfromLoadedModule(namepart)
				if(srcVar==None):
					import urasm
					fullname=namepart+'.asm'
					srcVar=urasm.loadfileToVar(fullname)
					
					import basesign
					basesign.loadedmodule.append(namepart)
					basesign.loadedvar.append(srcVar)
				else:
					#print('is Loaded')
					isLoadedModule=True
					
				if(self.includedFiles==None):
					self.includedFiles=[]
				self.includedFiles.append(namepart)
				subVar=None
				if(cmdline!=''):
					subVar=srcVar.find(cmdline)
				else:
					subVar=srcVar
					if(endcmd=='.*'):
						self.extend(subVar)
						import basesign
						subVar.realname=basesign.divsign+subVar.name+self.parent.realname
					else:
						self.addvarF(subVar)
						import basesign
						subVar.realname=basesign.divsign+subVar.name+self.realname
						if(endcmd!=''):
							subVar.name=endcmd
							import basesign
							subVar.realname=basesign.divsign+endcmd+self.realname
					if(isLoadedModule==False):
						subVar.updataRealname=True
	
	def indexfromLoadedModule(self,fullname):
		import basesign
		loadedmodules=basesign.loadedmodule
		
		ismoduleExisted=None
		namepart=None
		if(fullname.find(':')==-1):
			import basesign
			import urasm
			name=urasm.getVarname(fullname)
			namepart=basesign.curpath+'/'+name
			ismoduleExisted=self.moduleExisted(namepart)
			if(ismoduleExisted==None):
				namepart=basesign.libpath+'/'+name
		else:
			import os
			namepart=os.path.splitext(fullname)[0]
		if(ismoduleExisted==None):
			ismoduleExisted=self.moduleExisted(namepart)
		return ismoduleExisted
		
	def moduleExisted(self,namepart):
		import os
		import basesign
		loadedmodules=basesign.loadedmodule
		loadedvars=basesign.loadedvar
		try:
			index=loadedmodules.index(namepart)
			return loadedvars[index]
		except:
			return None
		
	def tipE(self,tipline):
		print('line '+str(self.i)+':\t'+tipline)
		pass
		
	def fileExistedInFullpath(self,fullname):
		import os
		isFileExisted=False
		name=None
		namepart=None
		if(fullname.find(':')==-1):
			import urasm
			import basesign
			name=urasm.getVarname(fullname)
			namepart=basesign.curpath+'/'+name
			isFileExisted=self.fileExisted(namepart)
			if(isFileExisted==False):
				namepart=basesign.libpath+'/'+name
		else:
			namepart=os.path.splitext(fullname)[0]
		if(isFileExisted==False):
			isFileExisted=self.fileExisted(namepart)
		if(isFileExisted==False):
			return isFileExisted
		else:
			return namepart
			
	def fileExisted(self,namepart):
		fullname=namepart+'.asm'
		import os
		isFileExisted=os.path.exists(fullname)
		if(isFileExisted==False):
			fullname=namepart+'.var'
			isFileExisted=os.path.exists(fullname)
		return isFileExisted
		
	def addvarF(self,srcVar):
		self.SubList.append(srcVar)
		srcVar.parent=self
		
	def extend(self,srcVar):
		self.SubList.extend(srcVar.SubList)
		self.realData.extend(srcVar.realData)
		
	def jmpback(self,theline):
		self.addline('jmp '+self.realname)
		
	def markM(self,theline):
		thisline=theline.line[5:theline.strlen]
		thisline=thisline.lstrip('*')
		thevar=self.findVarByName(thisline)
		self.addline('\t'+thevar.realname+':')
		
	def jmpM(self,theline):
		thisline=theline.line
		if(thisline.find('~')==0):
			thisline=thisline.lstrip('~')
		elif(thisline.find('jump ')==0):
			thisline=thisline.lstrip('jump ')
		elif(thisline[0:5]=='goto'):
			thisline=thisline.lstrip('goto ')
			
		lines=thisline.split(' if')
		thisline=lines[0]
		subVar=self.findVarByName(thisline)
		#print(type(subVar))
		if(len(lines)==2):
			jmptype=lines[1]
			jmptype=jmptype.lstrip(' ')
			import basesign
			jmptypeDict=basesign.jmptypeDict
			realjmp=jmptypeDict[jmptype]
			self.addline('\t'+realjmp+' '+subVar.realname)
		else:
			self.addline('\tjmp '+subVar.realname)
		if(subVar.fixedOnce==False):
			subVar.fixedOnce=True
		pass
		
	def jmpI(self,theline):
		thisline=theline.line
		if(thisline.find('~')==0):
			thisline=thisline.lstrip('~')
		elif(thisline.find('jump ')==0):
			thisline=thisline.lstrip('jump ')
		elif(thisline[0:5]=='goto'):
			thisline=thisline.lstrip('goto ')
			
		lines=thisline.split(' if')
		thisline=lines[0]
		if(thisline.find('>')==-1):
			thisline=thisline+'<>'
		#print(thisline)
		subVar=self.refT(thisline)
		if(len(lines)==2):
			jmptype=lines[1]
			jmptype=jmptype.lstrip(' ')
			import basesign
			jmptypeDict=basesign.jmptypeDict
			realjmp=jmptypeDict[jmptype]
			self.addline('\t'+realjmp+' '+subVar.realname)
		else:
			self.addline('\tjmp '+subVar.realname)
		if(subVar.fixedOnce==False):
			subVar.fixedOnce=True
		pass
		
	def callI(self,theline):
		#print(theline.line)
		if(theline.line.find('call ')==0):
			theline.line=theline.line.lstrip('call ')
		subVar=self.refT(theline.line)
		#print(subVar.name)
		self.addline('\tcall '+subVar.realname)
		if(subVar.isCallable==False):
			subVar.isCallable=True
		if(subVar.fixedOnce==False):
			subVar.fixedOnce=True
		#print(subVar.name,subVar.fixedOnce)
		pass
		
	def retS(self,theline):
		self.isCallable=True
		
	def refT(self,theline):
		thisline=theline.rstrip('>')
		thisline=theline.rstrip('>')
		lines=thisline.split('<')
		subVar=self.findVarByName(lines[0])
		lines.remove(lines[0])
		lines=lines[0].split(',')
		#print(lines)
		linex=None
		liney=None
		lineo=None
		index=0
		if(subVar.initSetList==None or subVar.initSetList[0]==['']):
			listlen=0
			if(lines==['']):
				return subVar
		else:
			listlen=len(subVar.initSetList[0])
		#print(subVar.name)
		#print(subVar.initSetList)
		#print(listlen)
		for thisline in lines:
			tlines=thisline.split('=')
			if(len(tlines)==1):
				tlines=thisline.split(':')
				if(len(tlines)==2):
					lineo=':'
				else:
					lineo=''
					tlines.append('')
			else:
				lineo='='
			tline=tlines[0]
			#print(tlines,lineo,index,listlen)
			objline=None
			if(index<listlen and tline!='' and tline[0]=='.'):
				#print('11111111111111')
				try:
					index=subVar.initSetList[0].index(tline.lstrip('.'),index)
					index=index+1
				except:
					index=listlen
					pass
				objline=tline.lstrip('.')
			else:
				#print('22222222222222')
				if(tline!='' and tline[0]=='.'):
					objline=tline.lstrip('.')
				elif(lineo=='' and tline!=''):
					tlines[1]=tline
					objline=subVar.initSetList[0][index]
				elif(lineo=='' and tline==''):
					objline=subVar.initSetList[0][index]
					tline='.'+objline
				if(tlines[1]==''):
					tlines[1]=subVar.initSetList[2][index]
				index=index+1
			#print('index',index)
			#print(tlines)
			#print(lineo)
			#print(objline)
			if(tlines[1]!=''):
				resline=self.isConst(tlines[1])
			else:
				continue
			paraVar=subVar.findVarByName(objline)
			if(lineo=='=' or (lineo=='' and tline!='')):
				if(resline!=None):
					self.addline('\tmov '+paraVar.realValue.realname+','+tlines[1])
				else:
					#print(tlines[1])
					thisVar=self.findVarByName(tlines[1])
					#print(paraVar.name)
					#print(subVar.initSetList[2][index-1])
					if(subVar.initSetList[2][index-1].find('<')==-1):
						if(paraVar.realValue!=thisVar.realValue):
							self.addline('\tmov '+paraVar.realValue.realname+','+thisVar.realValue.realname)
					else:
						
						nlines=subVar.initSetList[2][index-1].split('<')
						mediaValue=nlines[1].rstrip('>')
						#print(mediaValue)
						if(mediaValue!=thisVar.realValue.realname):
							self.addline('\tmov '+mediaValue+','+thisVar.realValue.realname)
						
						self.addline('\tmov '+paraVar.realValue.realname+','+mediaValue)
			elif(lineo==':'):
				if(resline!=None):
					paraVar.realValue=paraVar
					subVar.adddata(paraVar.realValue.realname+': '+resline)
				else:
					thisVar=self.findVarByName(tlines[1])
					paraVar.realValue=thisVar.realValue
			else:
				print('line '+str(self.i)+':\timpossible')
				pass
		if(index<listlen):
			initlist=subVar.initSetList
			for i in range(index,listlen):
				if(initlist[1][i]=='='):
					objline=initlist[0][i]
					srcline=initlist[2][i]
					paraVar=subVar.findVarByName(objline)
					resline=self.isConst(srcline)
					if(resline!=None):
						self.addline('\tmov '+paraVar.realValue.realname+','+srcline)
					else:
						thisVar=self.findVarByName(srcline)
						if(paraVar.realValue!=thisVar.realValue):
							self.addline('\tmov '+paraVar.realValue.realname+','+thisVar.realValue.realname)
				pass
		return subVar
		
	def isConst(self,theline):
		if(theline[0]=="'" or theline[0]=='"'):
			return ': db '+theline
		elif(theline[0]<='9' and theline[0]>='0'):
			lines=theline.split('.')
			lines.append('')
			import basesign
			typetrans=basesign.typetrans
			line=': '+typetrans[lines[1]]+' '+lines[0]
			return line
		else:
			return None
			
	def isSum(self,theline):
		if(theline[0]<='9' and theline[0]>='0'):
			#lines=theline.split('.')
			#lines.append('')
			#typetrans={'':'','char':'db','wc':'dw','int':'dd'}
			#line=': '+typetrans[lines[1]]+' '+lines[0]
			return True
		elif(len(theline)==1):
			return True
		return False
		
	def isSumOp(self,theline):
		if(theline.find('"')!=-1 or theline.find("'")!=-1):
			return False
		import basesign
		opList=basesign.opList
		#thisline=theline.line
		for i in opList:
			if(theline.find(i)!=-1):
				return i
		return False
		
	def sumI(self,theline):
		thisline=theline.line
		#print(thisline)
		import basesign
		opDict=basesign.opDict
		opList=basesign.opList
		for i in opList:
			j=thisline.find(i)
			if(j!=-1):
				break
		if(j==-1):
			print('line '+str(self.i)+':\tsumI wrong')
		theop=i
		if(thisline[j+1]=='='):
			theop=theop+'='
		elif(thisline[j]==thisline[j+1]):
			theop=theop*2
		
		realop=opDict[theop]
		lines=thisline.split(theop)
		if(lines[0]==''):
				lines[0]=lines[1]
				lines[1]=''
		if(lines[1]!=''):
			if(self.isSum(lines[1])==False):
				subVar=self.findVarByName(lines[1])
				lines[1]=','+subVar.realValue.realname
		objVar=self.findVarByName(lines[0])
		
		self.addline('\t'+realop+' '+objVar.realValue.realname+lines[1])
		
	def addvarT(self,name,realValue=None):
		newvar=functree()
		newvar.parent=self
		newvar.name=name
		import basesign
		newvar.realname=basesign.divsign+newvar.name+self.realname
		newvar.indent=self.indent+1
		if(realValue==None):
			newvar.realValue=newvar
		else:
			newvar.realValue=realValue
		self.SubList.append(newvar)
		return newvar
	
	'''
	def realI(self,theline):
		thisline=theline.line
		parts=thisline.split(':')
		if(self.isRealWord(parts[0])):
			self.adddata(parts[0]+': '+parts[1])
	'''
	
	def noneI(self,theline):
		#self.addline('\n');
		pass
		
	def exitI(self,content):
		content.goback()
		pass
	'''
	def isRealWord(self,keyword):
		ptlen=len(part2)
		if(ptlen==3):
			if(part2[0]=='e'):
				try:
					['a','b','c','d'].index(part2[1])
					['x','h','l'].index(part2[2])
					return True
				except:
					try:
						['si','di','sp','bp'].index(part2[1:2])
						return True
					except:
						return False
		elif(ptlen==2):
			try:
				['a','b','c','d'].index(part2[0])
				['x','h','l'].index(part2[1])
				return True
			except:
				try:
					['si','di','sp','bp'].index(part2[0:1])
					return True
				except:
					try:
						['es','cs','ss','ds','fs','gs'].index(part2[0:1])
						return True
					except:
						return False
	'''
	
	def isRealData(self,theline):
		thisline=theline.line
		setpos=thisline.find(':')
		sign=thisline[setpos+1]
		import basesign
		if(setpos!=-1):
			if(sign=="'" or sign=='"'):
				#print(thisline)
				parts=thisline.split(':')
				theline.line=parts[0]+': db '+parts[1]
				return True
			elif(sign<='9' and sign>='0'):
				if(thisline.find('=')!=-1):
					parts=thisline.split('=')
					parts2=parts[1].split('.')
					try:
						typetrans=basesign.typetrans
						if(len(parts2)==2):
							try:
								parts2[1]=typetrans[parts2[1]]
								tline=parts[0]+':\t'+parts2[1]+'\t'+parts2[0]
							except:
								print('line '+str(self.i)+':\ttype '+parts2[1]+" dosen't exist")
								pass
						else:
							tline=parts[0]+':\t'+'dw'+'\t'+parts2[0]
					except:
						return False
						pass
					theline.line=tline
					return True
				elif(thisline.find(':')!=-1):
					parts=thisline.split(':')
					parts2=parts[1].split('.')
					try:
						typetrans=basesign.typetrans
						if(len(parts2)==2):
							try:
								parts2[1]=typetrans[parts2[1]]
								tline=parts[0]+':\t'+parts2[1]+'\t'+parts2[0]
							except:
								print('line '+str(self.i)+':\ttype '+parts2[1]+" dosen't exist")
								pass
						else:
							tline=parts[0]+':\t'+'dw'+'\t'+parts2[0]
					except:
						return False
						pass
					
					theline.line=tline
					return True
			else:
				'''
				parts=sign.split('=')
				part2=parts[1]
				#////////
				if(self.isRealWord(part2)==True
				'''
				return False
		elif(setpos==-1):
			setpos=thisline.find('=')
			sign=thisline[setpos]
			if(sign<='9' and sign>='0'):
				return True
			else:
				return False
		else:
			return False
			pass
			
		return False
		pass;
		
	def addline(self,realline):
		self.realContent.append(realline)
		
	def extendContent(self,content):
		self.realContent.extend(content)
		
	def adddata(self,realline):
		self.realData.append(realline)
		
	def updataRealnameF(self):
		if(self.parent!=None and self.parent.updataRealname==True and self.updataRealname==False):
			self.updataRealname=True
			import basesign
			self.realname=basesign.divsign+self.name+self.parent.realname
			
		for subVar in self.SubList:
			subVar.updataRealnameF()
			
			
	def getWholeContent(self):
		tempContent=[]
		tempData=[]
		#self.realname='__'+self.name
		#print(self.updataRealname)
		if(self.parent!=None and self.parent.updataRealname==True and self.updataRealname==False):
			self.updataRealname=True
			import basesign
			self.realname=basesign.divsign+self.name+self.parent.realname
		#realValue is not updated as well
		if(self.fixedOnce==True):
			if(self.realContent!=[]):
				tempContent.append(self.realname+':')
			tempContent.extend(self.realContent)
			tempData.extend(self.realData)
			if(self.isCallable):
				#if called once
				tempContent.append('\tret');
			
		#print(len(self.SubList))
		#print(self)
		#input()
		for subVar in self.SubList:
			#print(subVar.name,subVar.fixedOnce)
			if(subVar.usedOnce==True):
				subContent=subVar.getWholeContent()
				#print(subContent)
				#subContent=self.SubList[i].realContent
				tempContent.extend(subContent[0])
				tempData.extend(subContent[1])
		
		if(self.updataRealname==True):
			self.updataRealname=False
		return [tempContent,tempData]
		
	def getWholeDoc(self):
		tempContent=self.getWholeContent()
		wholeContent=tempContent[0]+tempContent[1]
		#print(wholeContent)
		tempDoc='\n'.join(list(wholeContent))+'\n'
		return tempDoc
	
