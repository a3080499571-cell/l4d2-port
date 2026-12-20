import os
p = 'devtools/bin/vpc2linuxmake.pl'
s = open(p, newline='', encoding='utf-8', errors='ignore').read()
old = "if ( (/^\\$configuration/i) )\r\n\t\t{\r\n\t\t\t&skipblock(0,\\&handleconfigline);\r\n\t\t}"
new = ("if ( (/^\\$configuration/i) )\r\n"
       "\t\t{\r\n"
       "\t\t\tif ( /\\{.*\\}/ ) { } else { &skipblock(0,\\&handleconfigline); }\r\n"
       "\t\t}")
if old in s:
    open(p, 'w', newline='', encoding='utf-8').write(s.replace(old, new, 1))
    print('patched vpc2linuxmake.pl')
else:
    print('vpc2linuxmake.pl: already patched / pattern missing')
# 生成脚本引用 makefile_base_linux.mak（树里只有 posix 版本），并按生成规则修正 OBJ_DIR
if os.path.exists('devtools/makefile_base_posix.mak'):
    base = open('devtools/makefile_base_posix.mak', encoding='utf-8', errors='ignore').read()
    base = base.replace('OBJ_DIR = ./obj_$(NAME)_$(TARGET_PLATFORM)$(TARGET_PLATFORM_EXT)/$(CFG)', 'OBJ_DIR = $(PROJDIR)/obj')
    open('devtools/makefile_base_linux.mak', 'w', encoding='utf-8').write(base)
    print('wrote patched makefile_base_linux.mak (OBJ_DIR=PROJDIR/obj)')
