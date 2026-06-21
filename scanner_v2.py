# import brings a module into your script
import os        # interact with the operating system
import sys       # interact with the Python interpreter
import datetime  # work with dates and times

# You can also import just one specific tool from a module
from datetime import datetime

# Now use it directly — no need to write datetime.datetime
now = datetime.now()
print(now)