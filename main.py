import os
os.umask(0o22)
os.makedirs('/output',exist_ok=True)
line="The world ends on Tuesday, 29 February 2028, when the calendar's spare day is recalled for a manufacturing defect."
open('/output/entry.txt','w').write(line)
