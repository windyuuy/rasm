	org	07c00h
	mov ax,cs
	mov ds,ax
	mov es,ax
	;call SetDisp
	call DispStr
	call DispStr2
	jmp $
SetDisp:
	mov ax,0007h
	int 10h
	ret
	
DispStr:
	mov ax,BootMessage
	mov bp,ax
	mov cx,13
	mov ax,01301h
	mov bx,000ch
	mov dx,0000h
	int 10h
	
	mov ah,02h
	mov dx,0100h
	int 10h
	ret
DispStr2:

	mov ah,03h
	int 10h
recheck:
	mov ah,01h
	int 16h
	je	recheck
	cmp al,70h
	je recheck
	mov ah,00h
	int 16h
	
	cmp al,13
	jne showkeychar
nextline:
	inc dh
	mov dl,0
	jmp setcurpos
showkeychar:
	mov ah,0ah
	mov cx,1h
	int 10h
	
	inc dl
setcurpos:
	mov ah,02h
	int 10h
	
showend:
	
	cmp al,'q'
	jne recheck
	ret
BootMessage:	db	"hello, world!"
times	510-($-$$)	db	0
dw	0xaa55
