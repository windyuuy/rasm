# 说明文档

简介: rasm, 一种新的汇编语言，以简约强类型语法编写等价汇编，直接操作硬件

用例说明:

```nasm
 // 起始地址
org    07c00h
// 寄存器赋值
ax=cs
ds=ax
es=ax
#typetext as klk
hello:"hello"
// 调用方法时指定参数名赋值
klk.setDisplayMode<.mode=klk.mode_40x25_16>
klk.Teletype<hello,5>
klk.readCursorInfo<>
// 定义方法
recheck:
    klk.checkKeyboardInput<>
    ~recheck if 0
    cmp al,70
    ~recheck if 0
    klk.readKey<>
    klk.showKey<.times=1>
    klk.putCursorForward<>
    ~recheck
// 调用方法
recheck<>

// 定义常量别名
KEY_ENTER:13
// 定义寄存器别名
key_buff:al

jmp $
```