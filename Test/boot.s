_boot:
	org 07c00h;
	mov ax,cs
	mov ds,ax
	mov es,ax
	mov ax,_mode_40x25_16_klk_boot
	call _setDisplayMode_klk_boot
	mov ax,_hello_boot
	mov bp,ax
	mov cx,5
	mov al,01h
	call _Teletype_klk_boot
	call _readCursorInfo_klk_boot
	call _recheck_boot
	jmp $;
_Teletype_klk_boot:

	mov ah,13h
	mov bx,000ch

	int 10h;
	ret
_readCursorInfo_klk_boot:
	mov ah,03h;
	int 10h;
	ret
_setDisplayMode_klk_boot:

	int 10h;
	ret
_checkKeyboardInput_klk_boot:
	mov ah,01h;
	int 16h;
	ret
_readKey_klk_boot:
	mov ah,00h;
	int 16h;
	ret
_showKey_klk_boot:

	mov ah,0ah
	int 10h;
	ret
_putCursorForward_klk_boot:
	inc dl

	mov ah,02h
	int 10h;
	ret
_recheck_boot:
	call _checkKeyboardInput_klk_boot
	je _recheck_boot
	cmp al,70;
	je _recheck_boot
	call _readKey_klk_boot
	mov cx,1
	call _showKey_klk_boot
	call _putCursorForward_klk_boot
	jmp _recheck_boot
	ret
_hello_boot:  db "hello"
_KEY_ENTER_boot: 	dw	13
_mode_40x25_16_typetext: 	dw	0007h
