# --------------------
# Author : Serge Zaugg
# Description : test function fo CI
# python -m pytest tests/test_smoke.py -v -s
# --------------------

from pathlib import Path

from streamlit.testing.v1 import AppTest

# Project root (one level above tests/)
ROOT = Path(__file__).resolve().parent.parent

def test_streamlit_apps():

    filepath = ROOT / "app.py"

    print(f"Testing {filepath}...")

    app = AppTest.from_file(str(filepath), default_timeout=60).run()
    if app.exception:
        [print(error.message) for error in app.exception]
        raise RuntimeError(f"Streamlit app failed: app.py")

    pg00 = app.switch_page(page_path = "pages/page_landing.py").run()
    if pg00.exception:
        [print(error.message) for error in pg00.exception]
        raise RuntimeError("Streamlit page failed: page_landing.py")

    pg01 = app.switch_page(page_path = "pages/page_disclaimer.py").run()
    if pg01.exception:
        [print(error.message) for error in pg01.exception]
        raise RuntimeError("Streamlit page failed: page_disclaimer.py")

    pg02 = app.switch_page(page_path = "pages/page_info.py").run()
    if pg02.exception:
        [print(error.message) for error in pg02.exception]
        raise RuntimeError("Streamlit page failed: page_info.py")

    pg03 = app.switch_page(page_path = "pages/page_refresh.py").run()
    if pg03.exception:
        [print(error.message) for error in pg03.exception]
        raise RuntimeError("Streamlit page failed: page_refresh.py")



    

