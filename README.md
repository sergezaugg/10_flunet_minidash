# Global Influenza Monitor

[![Python package tests](https://github.com/sergezaugg/10_flunet_minidash/actions/workflows/st_smoke_test.yml/badge.svg)](https://github.com/sergezaugg/10_flunet_minidash/actions/workflows/st_smoke_test.yml)
[![Docker build](https://github.com/sergezaugg/10_flunet_minidash/actions/workflows/docker-publish.yml/badge.svg)](https://github.com/sergezaugg/10_flunet_minidash/actions/workflows/docker-publish.yml)
![Python](https://img.shields.io/badge/python-3.12-blue)
[![GitHub tag](https://img.shields.io/github/v/tag/sergezaugg/10_flunet_minidash)](https://github.com/sergezaugg/10_flunet_minidash/tags)
![License](https://img.shields.io/badge/license-MIT-green)
[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://flunet-monitor.streamlit.app/)

### Features
- Global influenza surveillance overview
- Geo overview with maps
- Identification of recent activity 

### Preview
<img src="pics/app_screenshot.png" width="500">

### Dependencies
- Python 3.12 
- Streamlit
- Plotly
- github.com/sergezaugg/10_flunet_preprocessing

### Dependencies Data Source
- FluNet API (`https://xmart-api-public.who.int/FLUMART/VIW_FNT?$format=csv`)

### Installation
1. Clone the repository  
2. Create and activate a Python venv
3. Install dependencies with ```pip install -r requirements.txt```

### Set a maintenance code (facultative)
1. Create a file ```.streamlit/secrets.toml``` with one key: ```refreshcode```
2. The value is a string with you code.
3. This is needed to access the data refresh button in running app

### Usage (Easy with VS Code)
1. Open this repo with "Open Folder..."
2. Activate virtual environment (CTRL-SHIFT-P, "Python Select Interpreter") 
3. Open a terminal and type: ```streamlit run app.py```

### Usage (With CMD terminal under windows)
1. Open cmd and navigate to root dir of this repo
3. Activate venv with ```[full-path-to-venv-dir]\Scripts\activate.bat```
4. type: ```streamlit run app.py```

### Project Structure
```text
coming soon ...
```

### Credits
- Data provided by the [WHO FluNet](https://www.who.int/tools/flunet) 
- Web-app concept, analytics and implementation by Serge Zaugg ([Pollito-ML](https://github.com/sergezaugg))

### License
[MIT © 2026 Serge Zaugg](LICENSE)



