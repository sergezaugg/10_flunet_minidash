# --------------------
# Author : Serge Zaugg
# Description : misc stuff
# --------------------

# pip install --upgrade git+https://github.com/sergezaugg/10_flunet_preprocessing.git@main
# pip install --upgrade "git+https://github.com/sergezaugg/10_flunet_preprocessing.git@v1.0.4"
# pip uninstall flunet_preproc 
# pip install --upgrade https://github.com/sergezaugg/10_flunet_preprocessing/releases/download/v1.0.7.2/flunet_preproc-1.0.7.2-py3-none-any.whl


# ---------------------------
# pip install ruff

# my routine
# ruff check . --select I --fix  # Import sorting
# ruff check . --select F --fix  # Unused imports, undefined variables
# ruff format --check .
# ruff format .

# just re-format
# ruff format --check app.py
# ruff format my_script.py

# chek and fix all problems
# ruff check .
# ruff check . --fix

# check imports
# ruff check app.py --select I
# ruff check app.py --select I --fix
# ruff check . --select I --fix
#
# ruff rule SIM118

