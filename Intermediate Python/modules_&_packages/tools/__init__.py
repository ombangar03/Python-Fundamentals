# What is __init__.py?
# __init__.py is a special Python file used in regular packages.
# When Python imports a package, its __init__.py file is executed.

# The file can be empty. It can also contain code to set up the
#  package or make certain functions easier to import

from .calculators import multiply, square

# The . means from the current package.