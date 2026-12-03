# Global Influenza Monitor

### Features
- Global influenza surveillance overview
- Geo overview with maps
- Identification of recent activity 

### Preview
<img src="pics/app_screenshot.png" width="500">

### Dependencies
- Python 3.12 
- Streamlit 1.64.0
- Plotly 7.1.0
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



