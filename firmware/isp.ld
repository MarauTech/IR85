ENTRY(start)
SECTIONS {
 .text 0x40090000 : { *(.literal*) *(.text*) . = ALIGN(4); }
 .data 0x3ffb0000 : { *(.rodata*) *(.data*) . = ALIGN(4); }
 /DISCARD/ : { *(.comment*) *(.xt*) *(.note*) }
}
