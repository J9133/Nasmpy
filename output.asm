[org 0x8000]
section .data
section .text
start:
	jmp $ 
print:
	lodsb
	cmp al, 0
	je .done
	mov ah, 0x0E
	int 0x10
	jmp print
	.done:
		ret
section .bss
align 16
buffer: resb 256
