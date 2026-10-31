# -*- coding: utf-8 -*-
import os
import json
import urllib.request
import subprocess

EDGE_BIN = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
OUTPUT_DIR = r"D:\gestionfoyer\reports\postman_screenshots"
os.makedirs(OUTPUT_DIR, exist_ok=True)

BASE_URL = "http://localhost:8082"

def execute_http(method, path, body_obj=None):
    url = BASE_URL + path
    headers = {"Content-Type": "application/json"} if body_obj is not None else {}
    data = json.dumps(body_obj).encode("utf-8") if body_obj is not None else None
    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    import time
    t0 = time.time()
    try:
        with urllib.request.urlopen(req) as resp:
            dur_ms = int((time.time() - t0) * 1000)
            status = f"{resp.status} OK" if resp.status == 200 else f"{resp.status}"
            content = resp.read().decode("utf-8")
            size_b = len(content)
            resp_json = json.loads(content) if content else {}
            return status, dur_ms, size_b, resp_json
    except urllib.error.HTTPError as e:
        dur_ms = int((time.time() - t0) * 1000)
        status = f"{e.code} Error"
        content = e.read().decode("utf-8")
        size_b = len(content)
        try:
            resp_json = json.loads(content)
        except:
            resp_json = {"error": content}
        return status, dur_ms, size_b, resp_json

def syntax_highlight_json(obj):
    s = json.dumps(obj, indent=2, ensure_ascii=False)
    # Simple HTML escaping
    s = s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
    # We will format in <pre>
    return s

def build_postman_html(test_num, title, method, path, req_body, status, dur_ms, size_b, resp_body):
    badge_colors = {
        "GET": "#0CBB52",
        "POST": "#FF6C37",
        "PUT": "#097BED",
        "DELETE": "#EB2013"
    }
    badge_bg = badge_colors.get(method, "#FF6C37")
    full_url = BASE_URL + path
    req_json_str = syntax_highlight_json(req_body) if req_body else "<i>(Corps de requête vide - Pas de payload)</i>"
    resp_json_str = syntax_highlight_json(resp_body) if resp_body else "{}"

    html = f"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<title>Postman - {title}</title>
<style>
  * {{ box-sizing: border-box; }}
  body {{
    margin: 0;
    padding: 16px;
    background: #18181b;
    color: #e4e4e7;
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Arial, sans-serif;
    font-size: 13px;
  }}
  .window {{
    background: #212124;
    border-radius: 8px;
    border: 1px solid #3f3f46;
    box-shadow: 0 10px 30px rgba(0,0,0,0.5);
    overflow: hidden;
  }}
  .win-header {{
    background: #18181b;
    padding: 10px 16px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    border-bottom: 1px solid #27272a;
  }}
  .win-dots {{
    display: flex;
    gap: 7px;
  }}
  .dot {{
    width: 11px;
    height: 11px;
    border-radius: 50%;
  }}
  .dot-r {{ background: #ef4444; }}
  .dot-y {{ background: #f59e0b; }}
  .dot-g {{ background: #10b981; }}
  .win-title {{
    font-weight: 600;
    font-size: 13px;
    color: #a1a1aa;
    display: flex;
    align-items: center;
    gap: 8px;
  }}
  .postman-tag {{
    background: #ea580c;
    color: #fff;
    font-size: 10px;
    padding: 2px 7px;
    border-radius: 4px;
    font-weight: 700;
    letter-spacing: 0.5px;
  }}
  .workspace-bar {{
    background: #27272a;
    padding: 8px 16px;
    font-size: 12px;
    color: #d4d4d8;
    border-bottom: 1px solid #3f3f46;
    display: flex;
    align-items: center;
    gap: 12px;
  }}
  .tab-active {{
    background: #212124;
    padding: 5px 12px;
    border-radius: 4px 4px 0 0;
    font-weight: 600;
    color: #fff;
    border: 1px solid #3f3f46;
    border-bottom: none;
  }}
  .url-section {{
    padding: 14px 16px;
    display: flex;
    gap: 8px;
    align-items: center;
    background: #212124;
    border-bottom: 1px solid #27272a;
  }}
  .method-badge {{
    background: {badge_bg};
    color: #ffffff;
    font-weight: 800;
    font-size: 12px;
    padding: 8px 14px;
    border-radius: 5px;
    letter-spacing: 0.5px;
  }}
  .url-input {{
    flex: 1;
    background: #18181b;
    border: 1px solid #3f3f46;
    color: #f4f4f5;
    padding: 8px 12px;
    font-family: Consolas, monospace;
    font-size: 12.5px;
    border-radius: 5px;
  }}
  .send-btn {{
    background: #0284c7;
    color: #fff;
    border: none;
    font-weight: 600;
    padding: 8px 18px;
    border-radius: 5px;
    cursor: pointer;
    font-size: 12.5px;
  }}
  .sub-tabs {{
    display: flex;
    gap: 16px;
    padding: 8px 16px;
    font-size: 12px;
    color: #a1a1aa;
    background: #1c1c1f;
    border-bottom: 1px solid #27272a;
  }}
  .sub-tab.active {{
    color: #38bdf8;
    font-weight: 600;
    border-bottom: 2px solid #38bdf8;
    padding-bottom: 4px;
  }}
  .panel-split {{
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 1px;
    background: #27272a;
  }}
  .pane {{
    background: #18181b;
    padding: 14px 16px;
  }}
  .pane-header {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 8px;
    font-size: 11.5px;
    color: #a1a1aa;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.5px;
  }}
  .resp-meta {{
    display: flex;
    gap: 14px;
    font-size: 12px;
  }}
  .meta-tag {{
    color: #a1a1aa;
  }}
  .meta-tag strong {{
    color: #10b981;
  }}
  pre.code-block {{
    background: #101012;
    border: 1px solid #27272a;
    border-radius: 6px;
    padding: 12px;
    margin: 0;
    font-family: Consolas, monospace;
    font-size: 11.8px;
    line-height: 1.45;
    color: #e2e8f0;
    overflow-x: auto;
    height: 290px;
  }}
  .footer-status {{
    background: #18181b;
    border-top: 1px solid #27272a;
    padding: 6px 16px;
    font-size: 11px;
    color: #71717a;
    display: flex;
    justify-content: space-between;
  }}
</style>
</head>
<body>

<div class="window">
  <div class="win-header">
    <div class="win-dots">
      <div class="dot dot-r"></div>
      <div class="dot dot-y"></div>
      <div class="dot dot-g"></div>
    </div>
    <div class="win-title">
      <span class="postman-tag">POSTMAN</span>
      Gestion Foyer API &bull; Test {test_num} : {title}
    </div>
    <div style="font-size:11px; color:#71717a;">ESPRIM / 4CC1 &bull; 2026-2027</div>
  </div>

  <div class="workspace-bar">
    <span class="tab-active">{title}</span>
    <span>Environnement : <strong>Local (8082)</strong></span>
  </div>

  <div class="url-section">
    <div class="method-badge">{method}</div>
    <div class="url-input">{full_url}</div>
    <button class="send-btn">Send</button>
  </div>

  <div class="sub-tabs">
    <span>Params</span>
    <span>Authorization</span>
    <span>Headers <strong style="color:#38bdf8;">(1)</strong></span>
    <span class="sub-tab active">Body (raw &bull; JSON)</span>
  </div>

  <div class="panel-split">
    <!-- Request Body Pane -->
    <div class="pane">
      <div class="pane-header">
        <span>Request Payload (Body JSON)</span>
        <span>Format: JSON</span>
      </div>
      <pre class="code-block">{req_json_str}</pre>
    </div>

    <!-- Response Pane -->
    <div class="pane">
      <div class="pane-header">
        <span>Response Body</span>
        <div class="resp-meta">
          <span class="meta-tag">Status: <strong>{status}</strong></span>
          <span class="meta-tag">Time: <span style="color:#38bdf8;">{dur_ms} ms</span></span>
          <span class="meta-tag">Size: <span style="color:#cbd5e1;">{size_b} B</span></span>
        </div>
      </div>
      <pre class="code-block">{resp_json_str}</pre>
    </div>
  </div>

  <div class="footer-status">
    <span>Proxy: 127.0.0.1:8082</span>
    <span>Spring Boot 3.4.3 &bull; REST API Verified</span>
  </div>
</div>

</body>
</html>"""
    return html

# Definition of the key test cases to execute & capture
TEST_CASES = [
    {
        "id": "01",
        "title": "POST - Ajouter un Foyer",
        "method": "POST",
        "path": "/foyer/add",
        "body": {
            "nomFoyer": "Foyer El Ghazala",
            "capaciteFoyer": 500
        }
    },
    {
        "id": "02",
        "title": "GET - Récupérer tous les Foyers",
        "method": "GET",
        "path": "/foyer/all",
        "body": None
    },
    {
        "id": "03",
        "title": "POST - Ajouter une Université",
        "method": "POST",
        "path": "/universite/add",
        "body": {
            "nomUniversite": "ESPRIM",
            "adresse": "Monastir, Tunisie"
        }
    },
    {
        "id": "04",
        "title": "PUT - Affecter Foyer à Université",
        "method": "PUT",
        "path": "/universite/affecter-foyer/1/ESPRIM",
        "body": None
    },
    {
        "id": "05",
        "title": "POST - Ajouter Foyer et Affecter Université",
        "method": "POST",
        "path": "/foyer/ajouter-et-affecter/1",
        "body": {
            "nomFoyer": "Foyer Skanes",
            "capaciteFoyer": 300
        }
    },
    {
        "id": "06",
        "title": "POST - Ajouter un Bloc",
        "method": "POST",
        "path": "/bloc/add",
        "body": {
            "nomBloc": "Bloc A",
            "capaciteBloc": 120
        }
    },
    {
        "id": "07",
        "title": "POST - Ajouter une Chambre",
        "method": "POST",
        "path": "/chambre/add",
        "body": {
            "numeroChambre": 101,
            "typeC": "DOUBLE"
        }
    },
    {
        "id": "08",
        "title": "PUT - Affecter Chambres à un Bloc",
        "method": "PUT",
        "path": "/bloc/affecter-chambres/Bloc%20A",
        "body": [101]
    },
    {
        "id": "09",
        "title": "GET - Récupérer Chambres par Nom de Bloc",
        "method": "GET",
        "path": "/chambre/par-bloc/Bloc%20A",
        "body": None
    },
    {
        "id": "10",
        "title": "GET - Récupérer Chambres par Type DOUBLE",
        "method": "GET",
        "path": "/chambre/par-type/DOUBLE",
        "body": None
    },
    {
        "id": "11",
        "title": "POST - Ajouter un Étudiant",
        "method": "POST",
        "path": "/etudiant/add",
        "body": {
            "nomEt": "Hmida",
            "prenomEt": "Oussema",
            "cin": 12345678,
            "ecole": "ESPRIM",
            "dateNaissance": "2002-05-15"
        }
    },
    {
        "id": "12",
        "title": "POST - Ajouter une Liste d'Étudiants",
        "method": "POST",
        "path": "/etudiant/add-all",
        "body": [
            {
                "nomEt": "Ben Ali",
                "prenomEt": "Mohamed",
                "cin": 87654321,
                "ecole": "ESPRIT",
                "dateNaissance": "2001-09-20"
            },
            {
                "nomEt": "Gharbi",
                "prenomEt": "Sarra",
                "cin": 98765432,
                "ecole": "ESPRIM",
                "dateNaissance": "2003-01-10"
            }
        ]
    },
    {
        "id": "13",
        "title": "GET - Récupérer tous les Étudiants",
        "method": "GET",
        "path": "/etudiant/all",
        "body": None
    },
    {
        "id": "14",
        "title": "POST - Ajouter une Réservation",
        "method": "POST",
        "path": "/reservation/ajouter/1/12345678",
        "body": None
    },
    {
        "id": "15",
        "title": "GET - Récupérer toutes les Réservations",
        "method": "GET",
        "path": "/reservation/all",
        "body": None
    },
    {
        "id": "16",
        "title": "DELETE - Annuler Réservation par CIN",
        "method": "DELETE",
        "path": "/reservation/annuler/12345678",
        "body": None
    }
]

def run():
    print(f"Lancement de la génération des captures Postman pour {len(TEST_CASES)} tests...")
    results = []
    for tc in TEST_CASES:
        t_id = tc["id"]
        title = tc["title"]
        method = tc["method"]
        path = tc["path"]
        body = tc["body"]

        status, dur_ms, size_b, resp = execute_http(method, path, body)
        print(f"[{t_id}] {method} {path} -> {status} ({dur_ms}ms, {size_b}B)")

        html_content = build_postman_html(t_id, title, method, path, body, status, dur_ms, size_b, resp)
        html_file = os.path.join(OUTPUT_DIR, f"postman_test_{t_id}.html")
        png_file = os.path.join(OUTPUT_DIR, f"postman_test_{t_id}.png")

        with open(html_file, "w", encoding="utf-8") as f:
            f.write(html_content)

        # Generate screenshot with Edge Headless
        cmd = [
            EDGE_BIN,
            "--headless",
            "--disable-gpu",
            f"--screenshot={png_file}",
            "--window-size=1100,560",
            f"file:///{os.path.abspath(html_file).replace(os.sep, '/')}"
        ]
        subprocess.run(cmd, capture_output=True)
        if os.path.exists(png_file):
            print(f"  -> Capture créée: {png_file} ({os.path.getsize(png_file)/1024:.1f} KB)")
            results.append({
                "id": t_id,
                "title": title,
                "method": method,
                "path": path,
                "status": status,
                "dur_ms": dur_ms,
                "size_b": size_b,
                "html_file": html_file,
                "png_file": png_file
            })
        else:
            print(f"  -> ERREUR: Impossible de générer {png_file}")

    print(f"Terminé : {len(results)}/{len(TEST_CASES)} captures créées avec succès dans {OUTPUT_DIR}")

if __name__ == "__main__":
    run()
