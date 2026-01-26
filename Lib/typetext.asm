Teletype:
	<string:bp<ax>,strlength:cx,x:dh,y:dl,mode:al=01h>
	#interrupt
	#interrupt.int10<.ah=13h,.bx=000ch>
	
readCursorInfo:
	mov ah,03h
	int 10h
	
mode_40x25_16:
	0007h
	
setDisplayMode:
	<mode:ax>
	int 10h
	
checkKeyboardInput:
	mov ah,01h
	int 16h

readKey:
	mov ah,00h
	int 16h
	
showKey:
	<times:cx,buffer:al>
	ah=0ah
	int 10h
	
setCursorPos:
	<x:dl,y:dh>
	ah=02h
	int 10h
	
putCursorForward:
	dl++
	#setCursorPos<>
	