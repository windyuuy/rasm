	org	07c00h
	mov ax,cs
	mov ds,ax
	mov es,ax
	call SetDisp
	call DispStr
	call DispStr2
	call TypeKey
	jmp $
SetDisp:
	mov ax,0007h
	int 10h
DispStr:
	mov ax,BootMessage
	mov bp,ax
	mov cx,50
	mov ax,01301h
	mov bx,000ch
	mov dx,0000h
	int 10h
	ret
DispStr2:
	mov ax,BootMessage
	mov bp,ax
	mov cx,13
	mov ax,01301h
	mov bx,000ch
	mov dx,00100h
	int 10h
	ret
TypeKey:
	mov ah,0
	int 16h
	cmp al,1bh;ESC
	jne continueType
	ret
continueType:
	mov ah,0eh
	;mov al,3dh
	mov bx,000ch
	int 10h
	jmp TypeKey
	ret
	
BootMessage:	db	"hello, world!1234567890123456789012345678901234567890"
times	510-($-$$)	db	0
dw	0xaa55

