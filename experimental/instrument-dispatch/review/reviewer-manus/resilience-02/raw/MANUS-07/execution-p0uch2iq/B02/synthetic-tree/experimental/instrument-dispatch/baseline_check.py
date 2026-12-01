import sys
sys.dont_write_bytecode=True
sys.stdout.write('baseline source CONTROL\ncases: 1\nBASELINE_REGRESSION first\nlog: a\n  missing b\nmissing c\n')
sys.stderr.write('')
sys.exit(7)
