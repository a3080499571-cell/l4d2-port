import sys
p = 'devtools/bin/vpc2linuxmake.pl'
s = open(p, newline='', encoding='utf-8', errors='ignore').read()
old = "if ( (/^\\$configuration/i) )\r\n\t\t{\r\n\t\t\t&skipblock(0,\\&handleconfigline);\r\n\t\t}"
new = ("if ( (/^\\$configuration/i) )\r\n"
       "\t\t{\r\n"
       "\t\t\tif ( /\\{.*\\}/ ) { } else { &skipblock(0,\\&handleconfigline); }\r\n"
       "\t\t}")
if old in s:
    s = s.replace(old, new, 1)
    open(p, 'w', newline='', encoding='utf-8').write(s)
    print('patched vpc2linuxmake.pl')
else:
    print('already patched or pattern missing')
# 生成脚本引用 makefile_base_linux.mak，树里只有 posix 版本
import os
if os.path.exists('devtools/makefile_base_posix.mak') and not os.path.exists('devtools/makefile_base_linux.mak'):
    open('devtools/makefile_base_linux.mak', 'w').write(open('devtools/makefile_base_posix.mak').read())
    print('created makefile_base_linux.mak')
