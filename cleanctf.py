#!/usr/bin/env python3

import os

cwd=os.getcwd()

cwd_all=os.listdir()

for i in cwd_all:
    item=os.path.join(cwd, i)
    if os.path.isfile(item) and str(i)[0]!=".":
        try:
            os.remove(item)
        except Exception as e:
            print(f"Could not delete {i}: {e}")
