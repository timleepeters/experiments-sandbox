#!/usr/bin/env python3

import sys
from datetime import datetime

name = sys.argv[1] if len(sys.argv) > 1 else "World"
timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
print(f"Hello, {name}! ({timestamp})")

# Version 2.0
