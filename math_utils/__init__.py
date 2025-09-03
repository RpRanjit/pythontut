from .add_f import add
from .subtract_f import subtract

# print(__name__)
# print("Add and subtract file is imported")

# if we want to export only those file that is required use in case we use import *
__all__ =["add", "subtract"]