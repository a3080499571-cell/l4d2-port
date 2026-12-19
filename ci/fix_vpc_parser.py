import re, sys
p = 'devtools/bin/vpc2linuxmake.pl'
s = open(p, newline='', encoding='utf-8', errors='ignore').read()
pat = re.compile(r'if \( \(\/\^\$configuration\/i\) \)\s*\{\s*&skipblock\(0,\\&handleconfigline\);\s*\}', re.S)
m = pat.search(s)
if not m:
    print('pattern not found; no change'); sys.exit(0)
rep = ('if ( (/^\\$configuration/i) )\r\n'
       '\t\t{\r\n'
       '\t\t\tif ( /\\{.*\\}/ ) { } else { &skipblock(0,\\&handleconfigline); }\r\n'
       '\t\t}')
s2 = s[:m.start()] + rep + s[m.end():]
open(p, 'w', newline='', encoding='utf-8').write(s2)
print('patched vpc2linuxmake.pl:', bool(s2 != s))
