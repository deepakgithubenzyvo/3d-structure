from fastapi import FastAPI, Response
from fastapi.responses import HTMLResponse
import requests

app = FastAPI()

@app.get("/view_structure", response_class=HTMLResponse)
def view_structure():
    # Get structure data from your API
    pdb_url = "http://192.168.29.72:5602/design_structure?numpdb=5"
    pdb_data = requests.get(pdb_url).text

    # Serve HTML page embedding 3Dmol.js, with structure loaded from API
    html_content = f"""
    <html>
    <head>
        <script src="https://3dmol.org/build/3Dmol-min.js"></script>
    </head>
    <body>
    <div id='viewer' style='width: 500px; height: 500px;'></div>
    <script>
        let element = document.getElementById('viewer');
        let config = {{ backgroundColor: 'white' }};
        let viewer = $3Dmol.createViewer(element, config);
        viewer.addModel(`{pdb_data}`, 'pdb');
        viewer.setStyle({{}},{{cartoon:{{color:'spectrum'}}}});
        viewer.zoomTo();
        viewer.render();
    </script>
    </body>
    </html>
    """
    return HTMLResponse(content=html_content)
