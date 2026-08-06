import os
import sys
print('cwd', os.getcwd())
print('sys.path', sys.path)
import modules1 as m
print('file', m.__file__)
print('has square', hasattr(m, 'square'))
print('attrs', [n for n in dir(m) if n in ('square','cube','circle_area','circle_circumference','pi')])
