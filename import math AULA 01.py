#import math
#num = int(input('digite um numero:'))
#raiz = math.sqrt(num)
#print('a raiz de {} é {}'.format(num, raiz))

from math import sqrt, floor, ceil
num = int(input('digite um numero:'))
raiz = sqrt(num)
print('a raiz de {} é {}'.format(num, ceil(raiz)))