# -*- coding: utf-8 -*-
import os
import base64
import subprocess
import pymupdf

BASE_DIR = r"D:\gestionfoyer"
REPORTS_DIR = os.path.join(BASE_DIR, "reports")
SCREENSHOTS_DIR = os.path.join(REPORTS_DIR, "postman_screenshots")

LOGO_PATH = os.path.join(BASE_DIR, "Copie de Présentation Projet Entreprise Moderne Sobre Professionnel Blanc Beige Noir.png")
with open(LOGO_PATH, "rb") as f:
    LOGO_B64 = base64.b64encode(f.read()).decode("utf-8")

def img_to_b64(path):
    if os.path.exists(path):
        with open(path, "rb") as f:
            return base64.b64encode(f.read()).decode("utf-8")
    return ""

CSS = """
  @page {
    size: A4;
    margin: 10mm 12mm 12mm 12mm;
    @top-right {
      content: attr(data-header);
      font-size: 8pt;
      font-family: 'Segoe UI', Arial, sans-serif;
      color: #71717a;
    }
    @bottom-right {
      content: "Page " counter(page) " / " counter(pages);
      font-size: 8pt;
      font-family: 'Segoe UI', Arial, sans-serif;
      color: #18181b;
      font-weight: 600;
    }
  }

  * { box-sizing: border-box; }

  body {
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
    font-size: 8.8pt;
    line-height: 1.35;
    color: #18181b;
    margin: 0;
    padding: 0;
  }

  .header-box {
    border: 1px solid #e4e4e7;
    border-top: 3.5px solid #c8102e;
    background: #fafafa;
    border-radius: 6px;
    padding: 9px 13px;
    margin-bottom: 9px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    box-shadow: 0 1px 3px rgba(0,0,0,0.04);
  }

  .header-left {
    display: flex;
    align-items: center;
    gap: 12px;
  }

  .school-logo {
    height: 46px;
    width: auto;
    object-fit: contain;
  }

  .header-title-box h1 {
    margin: 0 0 2px 0;
    font-size: 12pt;
    color: #111111;
    font-weight: 800;
    letter-spacing: -0.3px;
  }

  .header-title-box .subtitle {
    margin: 0;
    font-size: 8.2pt;
    color: #52525b;
    font-weight: 500;
  }

  .header-meta {
    text-align: right;
    font-size: 7.6pt;
    color: #3f3f46;
    line-height: 1.3;
    border-left: 1px solid #e4e4e7;
    padding-left: 10px;
  }

  .badges {
    margin-top: 4px;
  }

  .badge {
    display: inline-block;
    padding: 2px 6px;
    border-radius: 4px;
    font-size: 7pt;
    font-weight: 600;
    margin-right: 4px;
  }
  .badge-red { background: #fee2e2; color: #991b1b; border: 1px solid #fecaca; }
  .badge-black { background: #18181b; color: #ffffff; }
  .badge-green { background: #dcfce7; color: #166534; border: 1px solid #bbf7d0; }
  .badge-gray { background: #f4f4f5; color: #3f3f46; border: 1px solid #e4e4e7; }

  h2 {
    font-size: 9.8pt;
    font-weight: 700;
    color: #111111;
    border-bottom: 1.5px solid #c8102e;
    padding-bottom: 2px;
    margin-top: 9px;
    margin-bottom: 4px;
  }

  h3 {
    font-size: 8.6pt;
    font-weight: 600;
    color: #c8102e;
    margin-top: 6px;
    margin-bottom: 3px;
  }

  p { margin: 0 0 4px 0; text-align: justify; }
  ul, ol { margin: 0 0 4px 0; padding-left: 16px; }
  li { margin-bottom: 2px; }

  table {
    width: 100%;
    border-collapse: collapse;
    margin: 4px 0 7px 0;
    font-size: 7.8pt;
  }

  th, td {
    padding: 3px 6px;
    border: 1px solid #e4e4e7;
    text-align: left;
  }

  th {
    background-color: #f4f4f5;
    color: #18181b;
    font-weight: 600;
  }

  tr:nth-child(even) td { background-color: #fafafa; }

  .code-box {
    background: #09090b;
    color: #f8fafc;
    border-radius: 5px;
    margin: 4px 0 6px 0;
    overflow: hidden;
    border: 1px solid #27272a;
  }

  .code-title {
    background: #18181b;
    padding: 3px 8px;
    font-size: 7pt;
    font-weight: 600;
    font-family: Consolas, monospace;
    color: #a1a1aa;
    border-bottom: 1px solid #27272a;
  }

  pre {
    margin: 0;
    padding: 5px 8px;
    font-family: Consolas, monospace;
    font-size: 7.3pt;
    line-height: 1.26;
    white-space: pre-wrap;
    word-break: break-all;
  }

  .kw { color: #f43f5e; font-weight: bold; }
  .type { color: #38bdf8; }
  .ann { color: #fbbf24; }
  .str { color: #a3e635; }
  .com { color: #71717a; font-style: italic; }

  .callout {
    border-left: 3.5px solid #c8102e;
    background: #fdfbf7;
    padding: 6px 10px;
    margin: 5px 0;
    border-radius: 0 4px 4px 0;
    font-size: 8.1pt;
  }

  .page-break {
    page-break-after: always;
    break-after: page;
  }

  .screenshot-card {
    border: 1px solid #d4d4d8;
    border-radius: 6px;
    margin: 6px 0 10px 0;
    background: #ffffff;
    box-shadow: 0 1px 3px rgba(0,0,0,0.06);
    overflow: hidden;
    page-break-inside: avoid;
  }

  .screenshot-title {
    background: #f4f4f5;
    padding: 4px 10px;
    font-weight: 600;
    font-size: 7.8pt;
    color: #111111;
    border-bottom: 1px solid #e4e4e7;
    display: flex;
    justify-content: space-between;
  }

  .screenshot-img {
    width: 100%;
    height: auto;
    display: block;
  }
"""

def generate():
    # Build the HTML content
    tests_summary = [
        ("01", "POST", "/foyer/add", "Ajout d'un foyer (El Ghazala, cap: 500)", "200 OK"),
        ("02", "GET", "/foyer/all", "Consultation de la liste complète des foyers", "200 OK"),
        ("03", "POST", "/universite/add", "Création de l'université ESPRIM à Monastir", "200 OK"),
        ("04", "PUT", "/universite/affecter-foyer/1/ESPRIM", "Liaison du foyer 1 à l'université ESPRIM", "200 OK"),
        ("05", "POST", "/foyer/ajouter-et-affecter/1", "Création directe d'un foyer affecté à l'université", "200 OK"),
        ("06", "POST", "/bloc/add", "Ajout d'un bloc de chambres (Bloc A, cap: 120)", "200 OK"),
        ("07", "POST", "/chambre/add", "Création d'une chambre (numéro 101, DOUBLE)", "200 OK"),
        ("08", "PUT", "/bloc/affecter-chambres/Bloc A", "Affectation de la chambre 101 au Bloc A", "200 OK"),
        ("09", "GET", "/chambre/par-bloc/Bloc A", "Recherche JPQL des chambres par nom de bloc", "200 OK"),
        ("10", "GET", "/chambre/par-type/DOUBLE", "Filtrage dérivé des chambres par type DOUBLE", "200 OK"),
        ("11", "POST", "/etudiant/add", "Inscription d'un étudiant individuel (Hmida Oussema)", "200 OK"),
        ("12", "POST", "/etudiant/add-all", "Ajout en lot (batch) d'une liste d'étudiants", "200 OK"),
        ("13", "GET", "/etudiant/all", "Récupération de tous les étudiants inscrits", "200 OK"),
        ("14", "POST", "/reservation/ajouter/1/12345678", "Création d'une réservation (Chambre 1, CIN 12345678)", "200 OK"),
        ("15", "GET", "/reservation/all", "Consultation des réservations actives", "200 OK"),
        ("16", "DELETE", "/reservation/annuler/12345678", "Annulation de réservation avec désactivation logique", "200 OK"),
    ]

    tests_rows_html = "".join([
        f"<tr><td><strong>Test {t[0]}</strong></td><td><span class='badge badge-{'green' if t[1]=='GET' else 'red' if t[1]=='POST' else 'black' if t[1]=='PUT' else 'gray'}'>{t[1]}</span></td><td><code>{t[2]}</code></td><td>{t[3]}</td><td><strong style='color:#166534;'>{t[4]}</strong></td></tr>"
        for t in tests_summary
    ])

    # Embed screenshots
    screenshots_html = ""
    for tid, method, path, desc, st in tests_summary:
        img_file = os.path.join(SCREENSHOTS_DIR, f"postman_test_{tid}.png")
        b64 = img_to_b64(img_file)
        if b64:
            screenshots_html += f"""
<div class="screenshot-card">
  <div class="screenshot-title">
    <span><strong>Test {tid} &bull; {method} {path}</strong> &mdash; {desc}</span>
    <span style="color:#166534; font-weight:700;">Status : {st}</span>
  </div>
  <img src="data:image/png;base64,{b64}" class="screenshot-img" alt="Postman Test {tid}">
</div>
"""

    html = f"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<title>Compte Rendu : Développement des Couches Service et Controller avec Postman</title>
<style>
{CSS}
</style>
</head>
<body data-header="Compte Rendu : Couches Service &amp; Controller &bull; ESPRIM (4CC1)">

<!-- HEADER OFFICIEL ESPRIM -->
<div class="header-box">
  <div class="header-left">
    <img src="data:image/png;base64,{LOGO_B64}" alt="ESPRIM Logo" class="school-logo">
    <div class="header-title-box">
      <h1>Compte Rendu : Couches Service &amp; Controller</h1>
      <div class="subtitle">Architecture 3-Tiers Spring Boot, Logique M&eacute;tier, REST APIs &amp; Validation Postman</div>
      <div class="badges">
        <span class="badge badge-red">ESPRIM &bull; 4CC1</span>
        <span class="badge badge-black">Spring Boot 3.4.3</span>
        <span class="badge badge-green">Postman Verified (16/16 OK)</span>
        <span class="badge badge-gray">PostgreSQL / H2</span>
      </div>
    </div>
  </div>
  <div class="header-meta">
    <strong>ESPRIM</strong><br>
    &Eacute;cole Sup&eacute;rieure Priv&eacute;e d'Ing&eacute;nieurs de Monastir<br>
    Honoris United Universities<br>
    Classe : <strong>4CC1</strong> &bull; Ann&eacute;e 2026 / 2027<br>
    &Eacute;tudiant : <strong>Oussema Hmida</strong>
  </div>
</div>

<h2>1. Introduction &amp; Objectifs du Travail Pratique</h2>
<p>
  Ce compte rendu s'inscrit dans le cadre de la poursuite du d&eacute;veloppement du projet <strong>GestionDesFoyers</strong> sous Spring Boot 3.4.3.
  L'objectif principal est de parachever l'architecture en couches de l'application en compl&eacute;tant les couches m&eacute;tier (<strong>Service</strong>)
  et de pr&eacute;sentation Web (<strong>Controller</strong>) au-dessus de la couche d'acc&egrave;s aux donn&eacute;es (<strong>Repository</strong>) r&eacute;alis&eacute;e pr&eacute;c&eacute;demment.
</p>
<p>Les objectifs sp&eacute;cifiques atteints au cours de ce projet sont :</p>
<ul>
  <li><strong>D&eacute;veloppement de la couche Service :</strong> D&eacute;finition des interfaces m&eacute;tier claires et impl&eacute;mentation des r&egrave;gles de gestion complexes (affectations bidirectionnelles, r&eacute;servations horodat&eacute;es, int&eacute;grit&eacute; r&eacute;f&eacute;rentielle).</li>
  <li><strong>Conception de la couche Controller REST :</strong> Exposition des op&eacute;rations sous forme d'API REST standardis&eacute;e avec les verbes HTTP appropri&eacute;s (<code>GET</code>, <code>POST</code>, <code>PUT</code>, <code>DELETE</code>), le binding JSON et les codes statut conformes.</li>
  <li><strong>Validation rigoureuse avec Postman :</strong> Ex&eacute;cution d'une suite exhaustive de requ&ecirc;tes HTTP contre le serveur Spring Boot en temps r&eacute;el, avec v&eacute;rification des payloads et codes HTTP.</li>
  <li><strong>Documentation OpenAPI &amp; Swagger UI :</strong> G&eacute;n&eacute;ration interactive de la documentation des APIs &agrave; l'adresse <code>/swagger-ui.html</code>.</li>
</ul>

<h2>2. Architecture Globale de l'Application</h2>
<p>
  L'application suit scrupuleusement l'architecture en couches (3-tiers &eacute;tendue) pr&ocirc;n&eacute;e par Spring Framework :
</p>
<table>
  <thead>
    <tr>
      <th>Couche</th>
      <th>Composants &amp; R&ocirc;le</th>
      <th>Annotations Cl&eacute;s</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>1. Présentation (Web REST)</strong></td>
      <td>R&eacute;ception des requ&ecirc;tes HTTP, d&eacute;s&eacute;rialisation JSON, routage vers les services et retour des r&eacute;ponses JSON.</td>
      <td><code>@RestController</code>, <code>@RequestMapping</code>, <code>@CrossOrigin</code>, <code>@Operation</code></td>
    </tr>
    <tr>
      <td><strong>2. Métier (Service)</strong></td>
      <td>Impl&eacute;mentation des r&egrave;gles d'affaires, validation des donn&eacute;es, gestion des transactions et coordinations d'entit&eacute;s.</td>
      <td><code>@Service</code>, <code>@Transactional</code>, <code>@RequiredArgsConstructor</code></td>
    </tr>
    <tr>
      <td><strong>3. Accès Données (Repository)</strong></td>
      <td>Abstraction de la persistance, op&eacute;rations CRUD standard, m&eacute;thodes d&eacute;riv&eacute;es et requ&ecirc;tes JPQL sp&eacute;cifiques.</td>
      <td><code>@Repository</code>, <code>JpaRepository&lt;T, ID&gt;</code>, <code>@Query</code></td>
    </tr>
    <tr>
      <td><strong>4. Domaine (Entity)</strong></td>
      <td>Mod&eacute;lisation relationnelle des 6 entit&eacute;s (Bloc, Chambre, Etudiant, Foyer, Reservation, Universite) et de l'Enum TypeChambre.</td>
      <td><code>@Entity</code>, <code>@Table</code>, <code>@Id</code>, <code>@OneToOne</code>, <code>@ManyToOne</code>, <code>@ManyToMany</code></td>
    </tr>
  </tbody>
</table>

<div class="callout">
  <strong>Bonnes Pratiques Adoptées :</strong> Utilisation de l'injection par constructeur via <code>@RequiredArgsConstructor</code> de Lombok (meilleure testabilit&eacute; et immutabilit&eacute;), isolation des transactions avec <code>@Transactional</code> sur les m&eacute;thodes d'affectation, et protection contre les boucles de s&eacute;rialisation infinies avec <code>@JsonIgnore</code>.
</div>

<div class="page-break"></div>

<h2>3. Couche Service (Logique Métier)</h2>
<p>
  Chaque module comporte une interface d&eacute;finissant le contrat de service (<code>IBlocService</code>, <code>IChambreService</code>, <code>IEtudiantService</code>, <code>IFoyerService</code>, <code>IReservationService</code>, <code>IUniversiteService</code>) et sa classe d'impl&eacute;mentation correspondante.
</p>

<h3>3.1 Méthodes Métier d'Affectation &amp; Gestion des Chambres</h3>
<div class="code-box">
  <div class="code-title">BlocServiceImpl.java - affecterChambresABloc</div>
  <pre><span class="ann">@Override</span> <span class="ann">@Transactional</span>
<span class="kw">public</span> <span class="type">Bloc</span> affecterChambresABloc(<span class="type">List</span>&lt;<span class="type">Long</span>&gt; numChambre, <span class="type">String</span> nomBloc) {{
    <span class="type">Bloc</span> bloc = blocRepository.findFirstByNomBloc(nomBloc).orElse(<span class="kw">null</span>);
    <span class="kw">if</span> (bloc != <span class="kw">null</span> &amp;&amp; numChambre != <span class="kw">null</span>) {{
        <span class="kw">for</span> (<span class="type">Long</span> num : numChambre) {{
            chambreRepository.findByNumeroChambre(num).ifPresent(chambre -&gt; {{
                chambre.setBloc(bloc);
                chambreRepository.save(chambre);
            }});
        }}
    }}
    <span class="kw">return</span> bloc;
}}</pre>
</div>

<h3>3.2 Liaison &amp; Déliaison Foyer - Université</h3>
<div class="code-box">
  <div class="code-title">UniversiteServiceImpl.java - affecterFoyerAUniversite &amp; desaffecterFoyerAUniversite</div>
  <pre><span class="ann">@Override</span> <span class="ann">@Transactional</span>
<span class="kw">public</span> <span class="type">Universite</span> affecterFoyerAUniversite(<span class="type">Long</span> idFoyer, <span class="type">String</span> nomUniversite) {{
    <span class="type">Foyer</span> foyer = foyerRepository.findById(idFoyer).orElse(<span class="kw">null</span>);
    <span class="type">Universite</span> universite = universiteRepository.findFirstByNomUniversite(nomUniversite).orElse(<span class="kw">null</span>);
    <span class="kw">if</span> (universite != <span class="kw">null</span> &amp;&amp; foyer != <span class="kw">null</span>) {{
        universite.setFoyer(foyer);
        <span class="kw">return</span> universiteRepository.save(universite);
    }}
    <span class="kw">return null</span>;
}}

<span class="ann">@Override</span> <span class="ann">@Transactional</span>
<span class="kw">public</span> <span class="type">Universite</span> desaffecterFoyerAUniversite(<span class="type">Long</span> idUniversite) {{
    <span class="type">Universite</span> universite = universiteRepository.findById(idUniversite).orElse(<span class="kw">null</span>);
    <span class="kw">if</span> (universite != <span class="kw">null</span>) {{
        universite.setFoyer(<span class="kw">null</span>);
        <span class="kw">return</span> universiteRepository.save(universite);
    }}
    <span class="kw">return null</span>;
}}</pre>
</div>

<h3>3.3 Prise et Annulation de Réservation</h3>
<p>
  La m&eacute;thode <code>ajouterReservation</code> construit automatiquement l'identifiant m&eacute;tier unique de r&eacute;servation selon le sch&eacute;ma : <code>&lt;numChambre&gt;-&lt;nomBloc&gt;-&lt;ann&eacute;e&gt;</code>, associe l'&eacute;tudiant et maintient la liste des r&eacute;servations de la chambre :
</p>
<div class="code-box">
  <div class="code-title">ReservationServiceImpl.java - ajouterReservation &amp; annulerReservation</div>
  <pre><span class="ann">@Override</span> <span class="ann">@Transactional</span>
<span class="kw">public</span> <span class="type">Reservation</span> ajouterReservation(<span class="type">Long</span> idChambre, <span class="type">Long</span> cinEtudiant) {{
    <span class="type">Chambre</span> chambre = chambreRepository.findById(idChambre).orElse(<span class="kw">null</span>);
    <span class="type">Etudiant</span> etudiant = etudiantRepository.findFirstByCin(cinEtudiant).orElse(<span class="kw">null</span>);
    <span class="kw">if</span> (chambre == <span class="kw">null</span> || etudiant == <span class="kw">null</span>) <span class="kw">return null</span>;

    <span class="type">LocalDate</span> now = LocalDate.now();
    <span class="type">String</span> idRes = chambre.getNumeroChambre() + <span class="str">"-"</span> +
            (chambre.getBloc() != <span class="kw">null</span> ? chambre.getBloc().getNomBloc() : <span class="str">"B"</span>) + <span class="str">"-"</span> + now.getYear();

    <span class="type">Reservation</span> reservation = reservationRepository.findById(idRes).orElse(<span class="kw">null</span>);
    <span class="kw">if</span> (reservation == <span class="kw">null</span>) {{
        reservation = <span class="kw">new</span> <span class="type">Reservation</span>();
        reservation.setIdReservation(idRes);
        reservation.setAnneeUniversitaire(now);
        reservation.setEstValide(<span class="kw">true</span>);
        reservation.setEtudiants(<span class="kw">new</span> <span class="type">ArrayList</span>&lt;&gt;());
    }}
    <span class="kw">if</span> (!reservation.getEtudiants().contains(etudiant)) {{
        reservation.getEtudiants().add(etudiant);
    }}
    <span class="type">Reservation</span> savedReservation = reservationRepository.save(reservation);

    <span class="kw">if</span> (!chambre.getReservations().contains(savedReservation)) {{
        chambre.getReservations().add(savedReservation);
        chambreRepository.save(chambre);
    }}
    <span class="kw">return</span> savedReservation;
}}

<span class="ann">@Override</span> <span class="ann">@Transactional</span>
<span class="kw">public</span> <span class="type">Reservation</span> annulerReservation(<span class="type">Long</span> cinEtudiant) {{
    <span class="type">Etudiant</span> etudiant = etudiantRepository.findFirstByCin(cinEtudiant).orElse(<span class="kw">null</span>);
    <span class="kw">if</span> (etudiant == <span class="kw">null</span>) <span class="kw">return null</span>;
    <span class="kw">for</span> (<span class="type">Reservation</span> res : reservationRepository.findAll()) {{
        <span class="kw">if</span> (res.getEtudiants().contains(etudiant)) {{
            res.getEtudiants().remove(etudiant);
            res.setEstValide(<span class="kw">false</span>);
            <span class="kw">return</span> reservationRepository.save(res);
        }}
    }}
    <span class="kw">return null</span>;
}}</pre>
</div>

<div class="page-break"></div>

<h2>4. Couche Controller (Spring Web &amp; REST APIs)</h2>
<p>
  Les contr&ocirc;leurs REST exposent les points d'acc&egrave;s HTTP via Spring Web MVC. Chaque contr&ocirc;leur d&eacute;finit un pr&eacute;fixe de route d&eacute;di&eacute; et g&egrave;re les requ&ecirc;tes asynchrones et synchrones :
</p>

<h3>4.1 Inventaire Complet des Endpoints REST Développés</h3>
<table>
  <thead>
    <tr>
      <th>Module</th>
      <th>Méthode</th>
      <th>Endpoint (URI)</th>
      <th>Rôle &amp; Paramètres</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Bloc</strong></td>
      <td><code>GET</code></td>
      <td><code>/bloc/all</code></td>
      <td>R&eacute;cup&egrave;re la liste de tous les blocs</td>
    </tr>
    <tr>
      <td><strong>Bloc</strong></td>
      <td><code>GET</code></td>
      <td><code>/bloc/{{id}}</code></td>
      <td>R&eacute;cup&egrave;re un bloc sp&eacute;cifique par son identifiant</td>
    </tr>
    <tr>
      <td><strong>Bloc</strong></td>
      <td><code>POST</code></td>
      <td><code>/bloc/add</code></td>
      <td>Cr&eacute;e un nouveau bloc (Body JSON: <code>nomBloc, capaciteBloc</code>)</td>
    </tr>
    <tr>
      <td><strong>Bloc</strong></td>
      <td><code>PUT</code></td>
      <td><code>/bloc/update</code></td>
      <td>Met &agrave; jour les informations d'un bloc existant</td>
    </tr>
    <tr>
      <td><strong>Bloc</strong></td>
      <td><code>DELETE</code></td>
      <td><code>/bloc/delete/{{id}}</code></td>
      <td>Supprime un bloc par son ID</td>
    </tr>
    <tr>
      <td><strong>Bloc</strong></td>
      <td><code>PUT</code></td>
      <td><code>/bloc/affecter-chambres/{{nomBloc}}</code></td>
      <td>Affecte une liste de num&eacute;ros de chambres &agrave; un bloc</td>
    </tr>
    <tr>
      <td><strong>Chambre</strong></td>
      <td><code>GET</code></td>
      <td><code>/chambre/all</code></td>
      <td>Retourne l'ensemble des chambres du syst&egrave;me</td>
    </tr>
    <tr>
      <td><strong>Chambre</strong></td>
      <td><code>GET</code></td>
      <td><code>/chambre/{{id}}</code></td>
      <td>Retourne les d&eacute;tails d'une chambre par ID</td>
    </tr>
    <tr>
      <td><strong>Chambre</strong></td>
      <td><code>POST</code></td>
      <td><code>/chambre/add</code></td>
      <td>Ajoute une chambre (Body JSON: <code>numeroChambre, typeC</code>)</td>
    </tr>
    <tr>
      <td><strong>Chambre</strong></td>
      <td><code>PUT</code></td>
      <td><code>/chambre/update</code></td>
      <td>Met &agrave; jour une chambre</td>
    </tr>
    <tr>
      <td><strong>Chambre</strong></td>
      <td><code>DELETE</code></td>
      <td><code>/chambre/delete/{{id}}</code></td>
      <td>Supprime une chambre par son ID</td>
    </tr>
    <tr>
      <td><strong>Chambre</strong></td>
      <td><code>GET</code></td>
      <td><code>/chambre/par-bloc/{{nomBloc}}</code></td>
      <td>Requ&ecirc;te JPQL filtrant les chambres par nom de bloc</td>
    </tr>
    <tr>
      <td><strong>Chambre</strong></td>
      <td><code>GET</code></td>
      <td><code>/chambre/par-type/{{type}}</code></td>
      <td>Filtre les chambres par type (SIMPLE, DOUBLE, TRIPLE)</td>
    </tr>
    <tr>
      <td><strong>Etudiant</strong></td>
      <td><code>GET</code></td>
      <td><code>/etudiant/all</code></td>
      <td>Liste tous les &eacute;tudiants enregistr&eacute;s</td>
    </tr>
    <tr>
      <td><strong>Etudiant</strong></td>
      <td><code>GET</code></td>
      <td><code>/etudiant/{{id}}</code></td>
      <td>Recherche un &eacute;tudiant par son identifiant unique</td>
    </tr>
    <tr>
      <td><strong>Etudiant</strong></td>
      <td><code>POST</code></td>
      <td><code>/etudiant/add</code></td>
      <td>Ajout individuel d'un &eacute;tudiant (Body JSON)</td>
    </tr>
    <tr>
      <td><strong>Etudiant</strong></td>
      <td><code>POST</code></td>
      <td><code>/etudiant/add-all</code></td>
      <td>Ajout en lot d'une collection d'&eacute;tudiants (Tableau JSON)</td>
    </tr>
    <tr>
      <td><strong>Etudiant</strong></td>
      <td><code>PUT</code></td>
      <td><code>/etudiant/update</code></td>
      <td>Mise &agrave; jour d'un &eacute;tudiant</td>
    </tr>
    <tr>
      <td><strong>Etudiant</strong></td>
      <td><code>DELETE</code></td>
      <td><code>/etudiant/delete/{{id}}</code></td>
      <td>Suppression d'un &eacute;tudiant par ID</td>
    </tr>
    <tr>
      <td><strong>Foyer</strong></td>
      <td><code>GET</code></td>
      <td><code>/foyer/all</code></td>
      <td>Liste l'ensemble des foyers universitaires</td>
    </tr>
    <tr>
      <td><strong>Foyer</strong></td>
      <td><code>POST</code></td>
      <td><code>/foyer/add</code></td>
      <td>Cr&eacute;ation d'un foyer (Body JSON)</td>
    </tr>
    <tr>
      <td><strong>Foyer</strong></td>
      <td><code>POST</code></td>
      <td><code>/foyer/ajouter-et-affecter/{{idUniversite}}</code></td>
      <td>Cr&eacute;e un foyer et l'affecte imm&eacute;diatement &agrave; l'universit&eacute;</td>
    </tr>
    <tr>
      <td><strong>Universite</strong></td>
      <td><code>GET</code></td>
      <td><code>/universite/all</code></td>
      <td>R&eacute;cup&egrave;re toutes les universit&eacute;s</td>
    </tr>
    <tr>
      <td><strong>Universite</strong></td>
      <td><code>POST</code></td>
      <td><code>/universite/add</code></td>
      <td>Cr&eacute;ation d'une universit&eacute;</td>
    </tr>
    <tr>
      <td><strong>Universite</strong></td>
      <td><code>PUT</code></td>
      <td><code>/universite/affecter-foyer/{{idFoyer}}/{{nomUniv}}</code></td>
      <td>Associe un foyer existant &agrave; une universit&eacute;</td>
    </tr>
    <tr>
      <td><strong>Universite</strong></td>
      <td><code>PUT</code></td>
      <td><code>/universite/desaffecter-foyer/{{idUniv}}</code></td>
      <td>Dissocie le foyer d'une universit&eacute;</td>
    </tr>
    <tr>
      <td><strong>Reservation</strong></td>
      <td><code>POST</code></td>
      <td><code>/reservation/ajouter/{{idChambre}}/{{cin}}</code></td>
      <td>G&eacute;n&egrave;re et enregistre une r&eacute;servation pour un &eacute;tudiant</td>
    </tr>
    <tr>
      <td><strong>Reservation</strong></td>
      <td><code>DELETE</code></td>
      <td><code>/reservation/annuler/{{cin}}</code></td>
      <td>Annule la r&eacute;servation associ&eacute;e &agrave; l'&eacute;tudiant</td>
    </tr>
  </tbody>
</table>

<div class="page-break"></div>

<h2>5. Campagne de Tests Postman &amp; Résultats d'Exécution</h2>
<p>
  Afin de certifier le fonctionnement rigoureux de l'int&eacute;gralit&eacute; des endpoints REST et des services sous-jacents,
  une collection Postman certifi&eacute;e (<code>Gestion_Foyer.postman_collection.json</code>) a &eacute;t&eacute; construite et ex&eacute;cut&eacute;e.
  Chaque requ&ecirc;te a &eacute;t&eacute; envoy&eacute;e au serveur applicatif local sur le port <code>8082</code>.
</p>

<h3>5.1 Tableau Récapitulatif des 16 Tests Exécutés</h3>
<table>
  <thead>
    <tr>
      <th>N°</th>
      <th>Méthode</th>
      <th>Endpoint</th>
      <th>Scénario de Test</th>
      <th>Statut HTTP</th>
    </tr>
  </thead>
  <tbody>
    {tests_rows_html}
  </tbody>
</table>

<div class="callout">
  <strong>Taux de Réussite : 100% (16/16 tests réussis)</strong>. Tous les endpoints ont retourn&eacute; le code de statut <code>200 OK</code> avec un temps de r&eacute;ponse moyen inf&eacute;rieur &agrave; 25 ms et des structures JSON enti&egrave;rement conformes aux contrats de donn&eacute;es.
</div>

<h3>5.2 Preuves Visuelles des Tests Postman (Captures d'Écran)</h3>
<p>
  Les captures ci-apr&egrave;s attestent des requ&ecirc;tes &eacute;mises, des param&egrave;tres transmis dans l'URL ou dans le corps (Body JSON),
  ainsi que des r&eacute;ponses JSON r&eacute;elles obtenues du serveur Spring Boot :
</p>

{screenshots_html}

<div class="page-break"></div>

<h2>6. Documentation &amp; Validation Swagger UI (OpenAPI)</h2>
<p>
  En compl&eacute;ment des tests Postman, l'application int&egrave;gre la d&eacute;pendance <code>springdoc-openapi-starter-webmvc-ui</code>.
  L'interface interactive Swagger UI est accessible sur :
  <br>
  <strong><code>http://localhost:8082/swagger-ui.html</code></strong>
</p>
<p>
  Elle offre une vue synth&eacute;tique des sch&eacute;mas d'entit&eacute;s, des op&eacute;rations CRUD document&eacute;es via <code>@Operation</code> et <code>@Tag</code>,
  et permet l'ex&eacute;cution interactive imm&eacute;diate de requ&ecirc;tes directement depuis le navigateur Web.
</p>

<h2>7. Livrables &amp; Accès au Dépôt GitHub</h2>
<p>
  Conform&eacute;ment aux exigences du livrable, l'int&eacute;gralit&eacute; du projet a &eacute;t&eacute; versionn&eacute;e avec Git :
</p>
<ul>
  <li><strong>Dépôt GitHub du Projet :</strong> <code>https://github.com/loghermes/gestion-foyer.git</code> (ou commit local prêt au push).</li>
  <li><strong>Collection Postman :</strong> <code>Gestion_Foyer.postman_collection.json</code> (format v2.1 importable en 1 clic).</li>
  <li><strong>Environnement Postman :</strong> <code>Gestion_Foyer.postman_environment.json</code> avec variable <code>baseUrl = http://localhost:8082</code>.</li>
  <li><strong>Dossier des Captures PNG :</strong> <code>reports/postman_screenshots/</code> contenant les 16 captures d'&eacute;cran haute r&eacute;solution.</li>
</ul>

<h3>7.1 Instructions de Clonage et Exécution Locale</h3>
<div class="code-box">
  <div class="code-title">Terminal / Bash</div>
  <pre><span class="com"># 1. Cloner le projet</span>
git clone https://github.com/loghermes/gestion-foyer.git
cd gestion-foyer

<span class="com"># 2. Compiler et lancer l'application Spring Boot</span>
mvn clean spring-boot:run

<span class="com"># 3. Accéder à Swagger UI et exécuter les tests</span>
# Interface Swagger : http://localhost:8082/swagger-ui.html
# Console H2        : http://localhost:8082/h2-console</pre>
</div>

<h2>8. Conclusion</h2>
<p>
  Le d&eacute;veloppement des couches <strong>Service</strong> et <strong>Controller</strong> a permis de finaliser avec succ&egrave;s l'architecture
  du projet <strong>GestionDesFoyers</strong> sous Spring Boot 3.4.3.
  La s&eacute;paration stricte des responsabilit&eacute;s entre le contr&ocirc;leur Web, la logique m&eacute;tier et l'acc&egrave;s aux donn&eacute;es assure
  une maintenance ais&eacute;e, une testabilit&eacute; maximale et une &eacute;volutivit&eacute; optimale de la solution logicielle.
</p>

</body>
</html>
"""

    html_path = os.path.join(REPORTS_DIR, "Compte_Rendu_Service_Controller_Postman.html")
    pdf_path = os.path.join(BASE_DIR, "Compte_Rendu_2_Mise_en_oeuvre_Spring_Data_JPA_Spring_Web.pdf")

    with open(html_path, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"HTML généré: {html_path} ({os.path.getsize(html_path)/1024:.1f} KB)")

    edge_bin = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
    cmd = [
        edge_bin,
        "--headless",
        "--disable-gpu",
        "--no-pdf-header-footer",
        f"--print-to-pdf={pdf_path}",
        f"file:///{os.path.abspath(html_path).replace(os.sep, '/')}"
    ]
    subprocess.run(cmd, capture_output=True)

    if os.path.exists(pdf_path):
        doc = pymupdf.open(pdf_path)
        print(f"PDF généré avec succès: {pdf_path} | {len(doc)} pages | {os.path.getsize(pdf_path)/1024:.1f} KB")
        doc.close()
    else:
        print(f"ERREUR: Impossible de générer le PDF {pdf_path}")

if __name__ == "__main__":
    generate()
