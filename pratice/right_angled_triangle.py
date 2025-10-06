'''
*
**
***
****
*****
'''



'''
    *
   **
  ***
 ****
*****
'''

lines = 5
for line in range(lines):

    for space in range((lines-1)-line):
        print(' ', end='')
    
    for star in range(line+1):
        print('*', end='')
    
    print()
