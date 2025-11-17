[org 0x8000]
section .data
i dw "hello world"
b dw "world"
l db 6
k db 3
c db 9
a dw "hello "
section .text
start:
	jmp $ 
section .bss
align 16
buffer: resb 256
