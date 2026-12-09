# --------------------
# Author : Serge Zaugg
# Description : misc stuff
# --------------------


# pip install --upgrade git+https://github.com/sergezaugg/10_flunet_preprocessing.git@main
# pip install --upgrade "git+https://github.com/sergezaugg/10_flunet_preprocessing.git@v1.0.4"


"""
docker run -d -p 50112:8501 --name flunet-minidash-cont -e MAINTENANCE_CODE="your-secret-here"                        flunet-minidash:v0.0.0
docker run -d -p 50112:8501 --name flunet-minidash-cont -e MAINTENANCE_CODE="your-secret-here"   -v flunet_data:/data flunet-minidash:v0.0.0

"""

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

