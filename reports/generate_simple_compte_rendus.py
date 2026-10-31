# -*- coding: utf-8 -*-
"""
Script de generation des deux comptes rendus pour ESPRIM (Section 4CC1) :
Palette de couleurs ESPRIM : Noir (#111111), Rouge ESPRIM (#c8102e), Gris argent (#71717a), Blanc (#ffffff)
Logo officiel ESPRIM integre en base64.
Collections sous forme de List<...> / ArrayList<...> (au lieu de Set / HashSet).
Sans UML/diagramme de classes et sans problematiques avancees.
"""

import os
import base64
import subprocess
import pymupdf

# Chargement du logo ESPRIM en base64
LOGO_PATH = r"d:\gestionfoyer\Copie de Présentation Projet Entreprise Moderne Sobre Professionnel Blanc Beige Noir.png"
with open(LOGO_PATH, "rb") as f:
    LOGO_B64 = base64.b64encode(f.read()).decode("utf-8")

SHARED_CSS = """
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
    font-size: 9.1pt;
    line-height: 1.38;
    color: #18181b;
    margin: 0;
    padding: 0;
  }

  /* Header Box aux couleurs ESPRIM */
  .header-box {
    border: 1px solid #e4e4e7;
    border-top: 3.5px solid #c8102e;
    background: #fafafa;
    border-radius: 6px;
    padding: 10px 14px;
    margin-bottom: 11px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    box-shadow: 0 1px 3px rgba(0,0,0,0.04);
  }

  .header-left {
    display: flex;
    align-items: center;
    gap: 14px;
  }

  .school-logo {
    height: 48px;
    width: auto;
    object-fit: contain;
  }

  .header-title-box h1 {
    margin: 0 0 2px 0;
    font-size: 13pt;
    color: #111111;
    font-weight: 800;
    letter-spacing: -0.3px;
  }

  .header-title-box .subtitle {
    margin: 0;
    font-size: 8.5pt;
    color: #52525b;
    font-weight: 500;
  }

  .header-meta {
    text-align: right;
    font-size: 7.8pt;
    color: #3f3f46;
    line-height: 1.32;
    border-left: 1px solid #e4e4e7;
    padding-left: 12px;
  }

  .header-meta strong {
    color: #111111;
  }

  .badges {
    margin-top: 4px;
  }

  .badge {
    display: inline-block;
    padding: 2px 6px;
    border-radius: 4px;
    font-size: 7.2pt;
    font-weight: 600;
    margin-right: 4px;
  }
  .badge-red { background: #fee2e2; color: #991b1b; border: 1px solid #fecaca; }
  .badge-black { background: #18181b; color: #ffffff; }
  .badge-gray { background: #f4f4f5; color: #3f3f46; border: 1px solid #e4e4e7; }

  h2 {
    font-size: 10pt;
    font-weight: 700;
    color: #111111;
    border-bottom: 1.5px solid #c8102e;
    padding-bottom: 2px;
    margin-top: 10px;
    margin-bottom: 5px;
  }

  h3 {
    font-size: 8.9pt;
    font-weight: 600;
    color: #c8102e;
    margin-top: 7px;
    margin-bottom: 3px;
  }

  p { margin: 0 0 4px 0; text-align: justify; }
  ul, ol { margin: 0 0 5px 0; padding-left: 17px; }
  li { margin-bottom: 2px; }

  table {
    width: 100%;
    border-collapse: collapse;
    margin: 5px 0 8px 0;
    font-size: 8.1pt;
  }

  th, td {
    padding: 3.5px 6.5px;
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
    margin: 4px 0 7px 0;
    overflow: hidden;
    border: 1px solid #27272a;
  }

  .code-title {
    background: #18181b;
    padding: 3px 8px;
    font-size: 7.2pt;
    font-weight: 600;
    font-family: Consolas, monospace;
    color: #a1a1aa;
    border-bottom: 1px solid #27272a;
  }

  pre {
    margin: 0;
    padding: 5px 8px;
    font-family: Consolas, monospace;
    font-size: 7.5pt;
    line-height: 1.28;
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
    border-top: 1px solid #f4f4f5;
    border-right: 1px solid #f4f4f5;
    border-bottom: 1px solid #f4f4f5;
    padding: 5px 9px;
    font-size: 8.4pt;
    margin: 6px 0;
    border-radius: 0 4px 4px 0;
  }

  .page-break {
    page-break-before: always;
    break-before: page;
  }
"""

HTML_CR1 = """<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<title>Compte Rendu : Spring Data JPA - Entit&eacute;s + Associations</title>
<style>
/*CSS*/
</style>
</head>
<body data-header="Compte Rendu : Spring Data JPA - Entit&eacute;s + Associations &bull; ESPRIM (4CC1)">

<div class="header-box">
  <div class="header-left">
    <img src="data:image/png;base64,/*LOGO_B64*/" alt="ESPRIM Logo" class="school-logo">
    <div class="header-title-box">
      <h1>Compte Rendu : Spring Data JPA</h1>
      <div class="subtitle">Entit&eacute;s &amp; Associations &bull; Projet Gestion Foyer Universitaire</div>
      <div class="badges">
        <span class="badge badge-red">ESPRIM &bull; 4CC1</span>
        <span class="badge badge-black">Spring Boot 3.4.3</span>
        <span class="badge badge-gray">PostgreSQL</span>
      </div>
    </div>
  </div>
  <div class="header-meta">
    <strong>ESPRIM</strong><br>
    &Eacute;cole Sup&eacute;rieure Priv&eacute;e d'Ing&eacute;nieurs de Monastir<br>
    Honoris United Universities<br>
    Classe : <strong>4CC1</strong> &bull; Ann&eacute;e 2026 / 2027
  </div>
</div>

<h2>1. Objectif du TP</h2>
<p>
  L'objectif de ce travail pratique est de mod&eacute;liser et d'impl&eacute;menter la persistance des donn&eacute;es pour l'application
  <strong>Gestion de Foyer Universitaire</strong> &agrave; l'aide de <strong>Spring Data JPA</strong> et <strong>PostgreSQL</strong> :
</p>
<ul>
  <li>D&eacute;finir les <strong>Entit&eacute;s JPA</strong> correspondant aux besoins du syst&egrave;me avec leurs attributs et cl&eacute;s primaires.</li>
  <li>Mettre en place les <strong>Associations JPA</strong> (<code>@OneToOne</code>, <code>@OneToMany</code>, <code>@ManyToOne</code>, <code>@ManyToMany</code>).</li>
  <li>Sp&eacute;cifier le c&ocirc;t&eacute; propri&eacute;taire de chaque relation avec <code>@JoinColumn</code> ou <code>@JoinTable</code> et le c&ocirc;t&eacute; inverse avec <code>mappedBy</code>.</li>
  <li>Utiliser des collections de type <code>List&lt;...&gt;</code> initialis&eacute;es avec <code>new ArrayList&lt;&gt;()</code>.</li>
  <li>Configurer PostgreSQL et valider la cr&eacute;ation automatique du sch&eacute;ma par Hibernate.</li>
</ul>

<h2>2. Les Entit&eacute;s du Domaine</h2>
<p>Le syst&egrave;me comprend 6 entit&eacute;s persistantes et une &eacute;num&eacute;ration :</p>
<table>
  <thead>
    <tr>
      <th>Entit&eacute;</th>
      <th>Cl&eacute; Primaire</th>
      <th>Attributs</th>
      <th>R&ocirc;le M&eacute;tier</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Universite</strong></td>
      <td><code>idUniversite</code> (Long - Auto)</td>
      <td>nomUniversite, adresse</td>
      <td>&Eacute;tablissement universitaire de rattachement</td>
    </tr>
    <tr>
      <td><strong>Foyer</strong></td>
      <td><code>idFoyer</code> (Long - Auto)</td>
      <td>nomFoyer, capaciteFoyer</td>
      <td>Foyer d'h&eacute;bergement associ&eacute; &agrave; l'universit&eacute;</td>
    </tr>
    <tr>
      <td><strong>Bloc</strong></td>
      <td><code>idBloc</code> (Long - Auto)</td>
      <td>nomBloc, capaciteBloc</td>
      <td>B&acirc;timent du foyer abritant les chambres</td>
    </tr>
    <tr>
      <td><strong>Chambre</strong></td>
      <td><code>idChambre</code> (Long - Auto)</td>
      <td>numeroChambre, typeC (enum)</td>
      <td>Chambre d'h&eacute;bergement</td>
    </tr>
    <tr>
      <td><strong>TypeChambre</strong></td>
      <td><em>&Eacute;num&eacute;ration</em></td>
      <td>SIMPLE, DOUBLE, TRIPLE</td>
      <td>Capacit&eacute; contractuelle de la chambre</td>
    </tr>
    <tr>
      <td><strong>Etudiant</strong></td>
      <td><code>idEtudiant</code> (Long - Auto)</td>
      <td>nomEt, prenomEt, cin, ecole, dateNaissance</td>
      <td>&Eacute;tudiant r&eacute;sidant au foyer</td>
    </tr>
    <tr>
      <td><strong>Reservation</strong></td>
      <td><code>idReservation</code> (String - Cl&eacute; m&eacute;tier)</td>
      <td>anneeUniversitaire, estValide</td>
      <td>R&eacute;servation annuelle d'une place en chambre</td>
    </tr>
  </tbody>
</table>

<h2>3. Code des Entit&eacute;s JPA</h2>

<div class="code-box">
  <div class="code-title">TypeChambre.java &amp; Universite.java</div>
  <pre><span class="com">// TypeChambre.java</span>
<span class="kw">package</span> tn.esprit.gestionfoyer.entity;
<span class="kw">public enum</span> <span class="type">TypeChambre</span> { SIMPLE, DOUBLE, TRIPLE }

<span class="com">// Universite.java</span>
<span class="kw">package</span> tn.esprit.gestionfoyer.entity;
<span class="kw">import</span> jakarta.persistence.*;
<span class="kw">import</span> lombok.*;
<span class="kw">import</span> java.io.Serializable;

<span class="ann">@Entity</span> <span class="ann">@Getter</span> <span class="ann">@Setter</span> <span class="ann">@NoArgsConstructor</span> <span class="ann">@AllArgsConstructor</span> <span class="ann">@Builder</span> <span class="ann">@ToString</span>
<span class="kw">public class</span> <span class="type">Universite</span> <span class="kw">implements</span> <span class="type">Serializable</span> {
    <span class="ann">@Id</span> <span class="ann">@GeneratedValue</span>(strategy = GenerationType.IDENTITY)
    <span class="kw">private</span> <span class="type">Long</span> idUniversite;
    <span class="kw">private</span> <span class="type">String</span> nomUniversite;
    <span class="kw">private</span> <span class="type">String</span> adresse;

    <span class="ann">@OneToOne</span>(cascade = CascadeType.ALL)
    <span class="ann">@JoinColumn</span>(name = <span class="str">"id_foyer"</span>) <span class="com">// Cl&eacute; &eacute;trang&egrave;re vers Foyer</span>
    <span class="kw">private</span> <span class="type">Foyer</span> foyer;
}</pre>
</div>

<div class="page-break"></div>

<div class="code-box">
  <div class="code-title">Foyer.java &amp; Bloc.java</div>
  <pre><span class="com">// Foyer.java</span>
<span class="ann">@Entity</span> <span class="ann">@Getter</span> <span class="ann">@Setter</span> <span class="ann">@NoArgsConstructor</span> <span class="ann">@AllArgsConstructor</span> <span class="ann">@Builder</span>
<span class="ann">@ToString</span>(exclude = {<span class="str">"universite"</span>, <span class="str">"blocs"</span>})
<span class="kw">public class</span> <span class="type">Foyer</span> <span class="kw">implements</span> <span class="type">Serializable</span> {
    <span class="ann">@Id</span> <span class="ann">@GeneratedValue</span>(strategy = GenerationType.IDENTITY)
    <span class="kw">private</span> <span class="type">Long</span> idFoyer;
    <span class="kw">private</span> <span class="type">String</span> nomFoyer;
    <span class="kw">private</span> <span class="type">Long</span> capaciteFoyer;

    <span class="ann">@OneToOne</span>(mappedBy = <span class="str">"foyer"</span>)
    <span class="kw">private</span> <span class="type">Universite</span> universite;

    <span class="ann">@JsonIgnore</span>
    <span class="ann">@OneToMany</span>(mappedBy = <span class="str">"foyer"</span>, cascade = CascadeType.ALL)
    <span class="ann">@Builder.Default</span>
    <span class="kw">private</span> <span class="type">List</span>&lt;<span class="type">Bloc</span>&gt; blocs = <span class="kw">new</span> <span class="type">ArrayList</span>&lt;&gt;();
}

<span class="com">// Bloc.java</span>
<span class="ann">@Entity</span> <span class="ann">@Getter</span> <span class="ann">@Setter</span> <span class="ann">@NoArgsConstructor</span> <span class="ann">@AllArgsConstructor</span> <span class="ann">@Builder</span>
<span class="ann">@ToString</span>(exclude = {<span class="str">"foyer"</span>, <span class="str">"chambres"</span>})
<span class="kw">public class</span> <span class="type">Bloc</span> <span class="kw">implements</span> <span class="type">Serializable</span> {
    <span class="ann">@Id</span> <span class="ann">@GeneratedValue</span>(strategy = GenerationType.IDENTITY)
    <span class="kw">private</span> <span class="type">Long</span> idBloc;
    <span class="kw">private</span> <span class="type">String</span> nomBloc;
    <span class="kw">private</span> <span class="type">Long</span> capaciteBloc;

    <span class="ann">@ManyToOne</span>
    <span class="ann">@JoinColumn</span>(name = <span class="str">"id_foyer"</span>)
    <span class="kw">private</span> <span class="type">Foyer</span> foyer;

    <span class="ann">@JsonIgnore</span>
    <span class="ann">@OneToMany</span>(mappedBy = <span class="str">"bloc"</span>, cascade = CascadeType.ALL)
    <span class="ann">@Builder.Default</span>
    <span class="kw">private</span> <span class="type">List</span>&lt;<span class="type">Chambre</span>&gt; chambres = <span class="kw">new</span> <span class="type">ArrayList</span>&lt;&gt;();
}</pre>
</div>

<div class="code-box">
  <div class="code-title">Chambre.java, Etudiant.java &amp; Reservation.java</div>
  <pre><span class="com">// Chambre.java</span>
<span class="ann">@Entity</span> <span class="ann">@Getter</span> <span class="ann">@Setter</span> <span class="ann">@NoArgsConstructor</span> <span class="ann">@AllArgsConstructor</span> <span class="ann">@Builder</span>
<span class="ann">@ToString</span>(exclude = {<span class="str">"bloc"</span>, <span class="str">"reservations"</span>})
<span class="kw">public class</span> <span class="type">Chambre</span> <span class="kw">implements</span> <span class="type">Serializable</span> {
    <span class="ann">@Id</span> <span class="ann">@GeneratedValue</span>(strategy = GenerationType.IDENTITY)
    <span class="kw">private</span> <span class="type">Long</span> idChambre;
    <span class="kw">private</span> <span class="type">Long</span> numeroChambre;

    <span class="ann">@Enumerated</span>(EnumType.STRING)
    <span class="kw">private</span> <span class="type">TypeChambre</span> typeC;

    <span class="ann">@ManyToOne</span>
    <span class="ann">@JoinColumn</span>(name = <span class="str">"id_bloc"</span>)
    <span class="kw">private</span> <span class="type">Bloc</span> bloc;

    <span class="ann">@OneToMany</span>(cascade = CascadeType.ALL)
    <span class="ann">@JoinColumn</span>(name = <span class="str">"id_chambre"</span>) <span class="com">// Unidirectionnel : FK dans table reservation</span>
    <span class="ann">@Builder.Default</span>
    <span class="kw">private</span> <span class="type">List</span>&lt;<span class="type">Reservation</span>&gt; reservations = <span class="kw">new</span> <span class="type">ArrayList</span>&lt;&gt;();
}

<span class="com">// Etudiant.java</span>
<span class="ann">@Entity</span> <span class="ann">@Getter</span> <span class="ann">@Setter</span> <span class="ann">@NoArgsConstructor</span> <span class="ann">@AllArgsConstructor</span> <span class="ann">@Builder</span>
<span class="ann">@ToString</span>(exclude = <span class="str">"reservations"</span>)
<span class="kw">public class</span> <span class="type">Etudiant</span> <span class="kw">implements</span> <span class="type">Serializable</span> {
    <span class="ann">@Id</span> <span class="ann">@GeneratedValue</span>(strategy = GenerationType.IDENTITY)
    <span class="kw">private</span> <span class="type">Long</span> idEtudiant;
    <span class="kw">private</span> <span class="type">String</span> nomEt;
    <span class="kw">private</span> <span class="type">String</span> prenomEt;
    <span class="kw">private</span> <span class="type">Long</span> cin;
    <span class="kw">private</span> <span class="type">String</span> ecole;
    <span class="ann">@JsonFormat</span>(pattern = <span class="str">"yyyy-MM-dd"</span>)
    <span class="kw">private</span> <span class="type">LocalDate</span> dateNaissance;

    <span class="ann">@JsonIgnore</span>
    <span class="ann">@ManyToMany</span>(mappedBy = <span class="str">"etudiants"</span>, cascade = CascadeType.ALL)
    <span class="ann">@Builder.Default</span>
    <span class="kw">private</span> <span class="type">List</span>&lt;<span class="type">Reservation</span>&gt; reservations = <span class="kw">new</span> <span class="type">ArrayList</span>&lt;&gt;();
}

<span class="com">// Reservation.java</span>
<span class="ann">@Entity</span> <span class="ann">@Getter</span> <span class="ann">@Setter</span> <span class="ann">@NoArgsConstructor</span> <span class="ann">@AllArgsConstructor</span> <span class="ann">@Builder</span>
<span class="ann">@ToString</span>(exclude = <span class="str">"etudiants"</span>)
<span class="kw">public class</span> <span class="type">Reservation</span> <span class="kw">implements</span> <span class="type">Serializable</span> {
    <span class="ann">@Id</span>
    <span class="kw">private</span> <span class="type">String</span> idReservation; <span class="com">// Cl&eacute; m&eacute;tier</span>
    <span class="kw">private</span> <span class="type">LocalDate</span> anneeUniversitaire;
    <span class="kw">private</span> <span class="type">Boolean</span> estValide;

    <span class="ann">@ManyToMany</span>(cascade = CascadeType.ALL)
    <span class="ann">@JoinTable</span>(
            name = <span class="str">"reservation_etudiant"</span>,
            joinColumns = <span class="ann">@JoinColumn</span>(name = <span class="str">"reservation_id"</span>),
            inverseJoinColumns = <span class="ann">@JoinColumn</span>(name = <span class="str">"etudiant_id"</span>)
    )
    <span class="ann">@Builder.Default</span>
    <span class="kw">private</span> <span class="type">List</span>&lt;<span class="type">Etudiant</span>&gt; etudiants = <span class="kw">new</span> <span class="type">ArrayList</span>&lt;&gt;();
}</pre>
</div>

<h2>4. Les Associations JPA</h2>
<table>
  <thead>
    <tr>
      <th>Association</th>
      <th>Type JPA</th>
      <th>C&ocirc;t&eacute; Propri&eacute;taire</th>
      <th>C&ocirc;t&eacute; Inverse</th>
      <th>Mappage Relationnel</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Universite &harr; Foyer</strong></td>
      <td><code>@OneToOne</code></td>
      <td><code>Universite</code> (avec <code>@JoinColumn</code>)</td>
      <td><code>Foyer</code> (<code>mappedBy = "foyer"</code>)</td>
      <td>Colonne <code>id_foyer</code> dans table <code>universite</code></td>
    </tr>
    <tr>
      <td><strong>Foyer &harr; Bloc</strong></td>
      <td><code>@OneToMany</code> / <code>@ManyToOne</code></td>
      <td><code>Bloc</code> (avec <code>@JoinColumn</code>)</td>
      <td><code>Foyer</code> (<code>mappedBy = "foyer"</code>)</td>
      <td>Colonne <code>id_foyer</code> dans table <code>bloc</code></td>
    </tr>
    <tr>
      <td><strong>Bloc &harr; Chambre</strong></td>
      <td><code>@OneToMany</code> / <code>@ManyToOne</code></td>
      <td><code>Chambre</code> (avec <code>@JoinColumn</code>)</td>
      <td><code>Bloc</code> (<code>mappedBy = "bloc"</code>)</td>
      <td>Colonne <code>id_bloc</code> dans table <code>chambre</code></td>
    </tr>
    <tr>
      <td><strong>Chambre &rarr; Reservation</strong></td>
      <td><code>@OneToMany</code></td>
      <td><code>Chambre</code> (unidirectionnelle)</td>
      <td><em>Aucun</em></td>
      <td>Colonne <code>id_chambre</code> dans table <code>reservation</code></td>
    </tr>
    <tr>
      <td><strong>Reservation &harr; Etudiant</strong></td>
      <td><code>@ManyToMany</code></td>
      <td><code>Reservation</code> (avec <code>@JoinTable</code>)</td>
      <td><code>Etudiant</code> (<code>mappedBy = "etudiants"</code>)</td>
      <td>Table de jointure <code>reservation_etudiant</code></td>
    </tr>
  </tbody>
</table>

<h2>5. Configuration &amp; Base de Donn&eacute;es</h2>
<p>
  La connexion PostgreSQL est param&eacute;tr&eacute;e dans <code>src/main/resources/application.properties</code> :
</p>
<div class="code-box">
  <div class="code-title">application.properties</div>
  <pre>spring.datasource.url=jdbc:postgresql://localhost:5432/gestion_foyer
spring.datasource.username=postgres
spring.datasource.password=94124764a
spring.jpa.hibernate.ddl-auto=update
spring.jpa.show-sql=true</pre>
</div>
<p>
  Avec <code>ddl-auto=update</code>, Hibernate a cr&eacute;&eacute; les 7 tables relationnelles :
  <code>universite</code>, <code>foyer</code>, <code>bloc</code>, <code>chambre</code>, <code>reservation</code>, <code>etudiant</code>
  et la table associative <code>reservation_etudiant</code> avec leurs cl&eacute;s primaires et &eacute;trang&egrave;res.
</p>

<h2>6. Conclusion</h2>
<p>
  Les entit&eacute;s et leurs associations sont correctement mod&eacute;lis&eacute;es avec <code>List&lt;...&gt;</code> et op&eacute;rationnelles sous PostgreSQL.
  Le socle JPA est pr&ecirc;t pour la suite des d&eacute;veloppements (Repositories, Services et Controllers).
</p>

</body>
</html>
"""

HTML_CR2 = """<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<title>Compte Rendu : Spring Data JPA et Spring Web</title>
<style>
/*CSS*/
</style>
</head>
<body data-header="Compte Rendu : Spring Data JPA et Spring Web &bull; ESPRIM (4CC1)">

<div class="header-box">
  <div class="header-left">
    <img src="data:image/png;base64,/*LOGO_B64*/" alt="ESPRIM Logo" class="school-logo">
    <div class="header-title-box">
      <h1>Compte Rendu : Spring Data JPA &amp; Spring Web</h1>
      <div class="subtitle">Entit&eacute;s, Repositories, Services et Controllers &bull; Projet Gestion Foyer</div>
      <div class="badges">
        <span class="badge badge-red">ESPRIM &bull; 4CC1</span>
        <span class="badge badge-black">Spring Boot 3.4.3</span>
        <span class="badge badge-gray">Swagger UI</span>
      </div>
    </div>
  </div>
  <div class="header-meta">
    <strong>ESPRIM</strong><br>
    &Eacute;cole Sup&eacute;rieure Priv&eacute;e d'Ing&eacute;nieurs de Monastir<br>
    Honoris United Universities<br>
    Classe : <strong>4CC1</strong> &bull; Ann&eacute;e 2026 / 2027
  </div>
</div>

<h2>1. Objectif du TP</h2>
<p>
  Ce travail pratique a pour objectif de concevoir l'architecture en couches de l'application <strong>Gestion Foyer</strong> :
</p>
<ul>
  <li><strong>Couche Acc&egrave;s aux Donn&eacute;es :</strong> Impl&eacute;mentation des interfaces <code>Repository</code> h&eacute;ritant de <code>JpaRepository</code> avec m&eacute;thodes d&eacute;riv&eacute;es et requ&ecirc;te JPQL <code>@Query</code>.</li>
  <li><strong>Couche M&eacute;tier :</strong> D&eacute;veloppement des <strong>Services</strong> (Interfaces et Classes d'impl&eacute;mentation), injection par constructeur avec <code>@RequiredArgsConstructor</code>, gestion transactionnelle (<code>@Transactional</code>) et m&eacute;thodes d'affectation m&eacute;tier.</li>
  <li><strong>Couche Web REST :</strong> Cr&eacute;ation des <strong>REST Controllers</strong> (<code>@RestController</code>, <code>@GetMapping</code>, <code>@PostMapping</code>, etc.) et documentation avec <strong>Swagger UI (OpenAPI)</strong>.</li>
</ul>

<h2>2. Couche Repositories (Spring Data JPA)</h2>
<p>
  Chaque entit&eacute; poss&egrave;de son interface &eacute;tendant <code>JpaRepository</code> pour assurer les op&eacute;rations de base et les requ&ecirc;tes sp&eacute;cifiques :
</p>

<div class="code-box">
  <div class="code-title">Exemples de Repositories JPA</div>
  <pre><span class="com">// ChambreRepository.java</span>
<span class="ann">@Repository</span>
<span class="kw">public interface</span> <span class="type">ChambreRepository</span> <span class="kw">extends</span> <span class="type">JpaRepository</span>&lt;<span class="type">Chambre</span>, <span class="type">Long</span>&gt; {
    <span class="type">Optional</span>&lt;<span class="type">Chambre</span>&gt; findByNumeroChambre(<span class="type">Long</span> numeroChambre);
    <span class="type">List</span>&lt;<span class="type">Chambre</span>&gt; findByTypeC(<span class="type">TypeChambre</span> typeC);
    <span class="type">List</span>&lt;<span class="type">Chambre</span>&gt; findByBlocIdBloc(<span class="type">Long</span> idBloc);

    <span class="com">// Requ&ecirc;te JPQL avec @Query</span>
    <span class="ann">@Query</span>(<span class="str">"SELECT c FROM Chambre c WHERE c.bloc.nomBloc = :nomBloc"</span>)
    <span class="type">List</span>&lt;<span class="type">Chambre</span>&gt; findByNomBloc(<span class="ann">@Param</span>(<span class="str">"nomBloc"</span>) <span class="type">String</span> nomBloc);
}

<span class="com">// BlocRepository.java &amp; EtudiantRepository.java &amp; ReservationRepository.java</span>
<span class="ann">@Repository</span>
<span class="kw">public interface</span> <span class="type">BlocRepository</span> <span class="kw">extends</span> <span class="type">JpaRepository</span>&lt;<span class="type">Bloc</span>, <span class="type">Long</span>&gt; {
    <span class="type">Optional</span>&lt;<span class="type">Bloc</span>&gt; findByNomBloc(<span class="type">String</span> nomBloc);
    <span class="type">List</span>&lt;<span class="type">Bloc</span>&gt; findByFoyerIdFoyer(<span class="type">Long</span> idFoyer);
}

<span class="ann">@Repository</span>
<span class="kw">public interface</span> <span class="type">EtudiantRepository</span> <span class="kw">extends</span> <span class="type">JpaRepository</span>&lt;<span class="type">Etudiant</span>, <span class="type">Long</span>&gt; {
    <span class="type">Optional</span>&lt;<span class="type">Etudiant</span>&gt; findByCin(<span class="type">Long</span> cin);
}

<span class="ann">@Repository</span>
<span class="kw">public interface</span> <span class="type">ReservationRepository</span> <span class="kw">extends</span> <span class="type">JpaRepository</span>&lt;<span class="type">Reservation</span>, <span class="type">String</span>&gt; {
    <span class="type">List</span>&lt;<span class="type">Reservation</span>&gt; findByEstValide(<span class="type">Boolean</span> estValide);
}</pre>
</div>

<div class="page-break"></div>

<h2>3. Couche Services (Logique M&eacute;tier)</h2>
<p>
  Les services impl&eacute;mentent les r&egrave;gles m&eacute;tier et sont annot&eacute;s avec <code>@Service</code> et <code>@Transactional</code> si n&eacute;cessaire.
</p>

<div class="code-box">
  <div class="code-title">BlocServiceImpl.java - affecterChambresABloc</div>
  <pre><span class="ann">@Override</span> <span class="ann">@Transactional</span>
<span class="kw">public</span> <span class="type">Bloc</span> affecterChambresABloc(<span class="type">List</span>&lt;<span class="type">Long</span>&gt; numChambre, <span class="type">String</span> nomBloc) {
    <span class="type">Bloc</span> bloc = blocRepository.findByNomBloc(nomBloc).orElse(<span class="kw">null</span>);
    <span class="kw">if</span> (bloc != <span class="kw">null</span> &amp;&amp; numChambre != <span class="kw">null</span>) {
        <span class="kw">for</span> (<span class="type">Long</span> num : numChambre) {
            chambreRepository.findByNumeroChambre(num).ifPresent(chambre -&gt; {
                chambre.setBloc(bloc);
                chambreRepository.save(chambre);
            });
        }
    }
    <span class="kw">return</span> bloc;
}</pre>
</div>

<div class="code-box">
  <div class="code-title">UniversiteServiceImpl.java - affecter &amp; desaffecter Foyer</div>
  <pre><span class="ann">@Override</span> <span class="ann">@Transactional</span>
<span class="kw">public</span> <span class="type">Universite</span> affecterFoyerAUniversite(<span class="type">Long</span> idFoyer, <span class="type">String</span> nomUniversite) {
    <span class="type">Foyer</span> foyer = foyerRepository.findById(idFoyer).orElse(<span class="kw">null</span>);
    <span class="type">Universite</span> universite = universiteRepository.findByNomUniversite(nomUniversite).orElse(<span class="kw">null</span>);
    <span class="kw">if</span> (universite != <span class="kw">null</span> &amp;&amp; foyer != <span class="kw">null</span>) {
        universite.setFoyer(foyer);
        <span class="kw">return</span> universiteRepository.save(universite);
    }
    <span class="kw">return</span> <span class="kw">null</span>;
}

<span class="ann">@Override</span> <span class="ann">@Transactional</span>
<span class="kw">public</span> <span class="type">Universite</span> desaffecterFoyerAUniversite(<span class="type">Long</span> idUniversite) {
    <span class="type">Universite</span> universite = universiteRepository.findById(idUniversite).orElse(<span class="kw">null</span>);
    <span class="kw">if</span> (universite != <span class="kw">null</span>) {
        universite.setFoyer(<span class="kw">null</span>);
        <span class="kw">return</span> universiteRepository.save(universite);
    }
    <span class="kw">return</span> <span class="kw">null</span>;
}</pre>
</div>

<div class="code-box">
  <div class="code-title">ReservationServiceImpl.java - ajouterReservation &amp; annulerReservation</div>
  <pre><span class="ann">@Override</span> <span class="ann">@Transactional</span>
<span class="kw">public</span> <span class="type">Reservation</span> ajouterReservation(<span class="type">Long</span> idChambre, <span class="type">Long</span> cinEtudiant) {
    <span class="type">Chambre</span> chambre = chambreRepository.findById(idChambre).orElse(<span class="kw">null</span>);
    <span class="type">Etudiant</span> etudiant = etudiantRepository.findByCin(cinEtudiant).orElse(<span class="kw">null</span>);
    <span class="kw">if</span> (chambre == <span class="kw">null</span> || etudiant == <span class="kw">null</span>) <span class="kw">return</span> <span class="kw">null</span>;

    <span class="type">LocalDate</span> now = LocalDate.now();
    <span class="type">String</span> idRes = chambre.getNumeroChambre() + <span class="str">"-"</span> +
            (chambre.getBloc() != <span class="kw">null</span> ? chambre.getBloc().getNomBloc() : <span class="str">"B"</span>) + <span class="str">"-"</span> + now.getYear();

    <span class="type">Reservation</span> reservation = reservationRepository.findById(idRes).orElseGet(() -&gt;
            Reservation.builder().idReservation(idRes).anneeUniversitaire(now).estValide(<span class="kw">true</span>).build()
    );
    reservation.getEtudiants().add(etudiant);
    <span class="type">Reservation</span> saved = reservationRepository.save(reservation);
    chambre.getReservations().add(saved);
    chambreRepository.save(chambre);
    <span class="kw">return</span> saved;
}

<span class="ann">@Override</span> <span class="ann">@Transactional</span>
<span class="kw">public</span> <span class="type">Reservation</span> annulerReservation(<span class="type">Long</span> cinEtudiant) {
    <span class="type">Etudiant</span> etudiant = etudiantRepository.findByCin(cinEtudiant).orElse(<span class="kw">null</span>);
    <span class="kw">if</span> (etudiant == <span class="kw">null</span>) <span class="kw">return</span> <span class="kw">null</span>;
    <span class="kw">for</span> (<span class="type">Reservation</span> res : reservationRepository.findAll()) {
        <span class="kw">if</span> (res.getEtudiants().contains(etudiant)) {
            res.getEtudiants().remove(etudiant);
            res.setEstValide(<span class="kw">false</span>);
            <span class="kw">return</span> reservationRepository.save(res);
        }
    }
    <span class="kw">return</span> <span class="kw">null</span>;
}</pre>
</div>

<div class="page-break"></div>

<h2>4. Couche Web REST (Controllers)</h2>
<p>
  Les contr&ocirc;leurs REST exposent les points d'acc&egrave;s HTTP :
</p>

<div class="code-box">
  <div class="code-title">ChambreRestController.java</div>
  <pre><span class="ann">@RestController</span>
<span class="ann">@RequestMapping</span>(<span class="str">"/chambre"</span>)
<span class="ann">@RequiredArgsConstructor</span>
<span class="ann">@Tag</span>(name = <span class="str">"Gestion Chambre"</span>, description = <span class="str">"Endpoints pour la gestion des chambres"</span>)
<span class="kw">public class</span> <span class="type">ChambreRestController</span> {

    <span class="kw">private final</span> <span class="type">IChambreService</span> chambreService;

    <span class="ann">@GetMapping</span>(<span class="str">"/all"</span>)
    <span class="ann">@Operation</span>(summary = <span class="str">"R&eacute;cup&eacute;rer toutes les chambres"</span>)
    <span class="kw">public</span> <span class="type">List</span>&lt;<span class="type">Chambre</span>&gt; getChambres() { <span class="kw">return</span> chambreService.retrieveAllChambres(); }

    <span class="ann">@GetMapping</span>(<span class="str">"/{id}"</span>)
    <span class="ann">@Operation</span>(summary = <span class="str">"R&eacute;cup&eacute;rer une chambre par ID"</span>)
    <span class="kw">public</span> <span class="type">Chambre</span> getChambre(<span class="ann">@PathVariable</span>(<span class="str">"id"</span>) <span class="type">Long</span> id) { <span class="kw">return</span> chambreService.retrieveChambre(id); }

    <span class="ann">@PostMapping</span>(<span class="str">"/add"</span>)
    <span class="ann">@Operation</span>(summary = <span class="str">"Ajouter une chambre"</span>)
    <span class="kw">public</span> <span class="type">Chambre</span> addChambre(<span class="ann">@RequestBody</span> <span class="type">Chambre</span> c) { <span class="kw">return</span> chambreService.addChambre(c); }

    <span class="ann">@PutMapping</span>(<span class="str">"/update"</span>)
    <span class="ann">@Operation</span>(summary = <span class="str">"Mettre &agrave; jour une chambre"</span>)
    <span class="kw">public</span> <span class="type">Chambre</span> updateChambre(<span class="ann">@RequestBody</span> <span class="type">Chambre</span> c) { <span class="kw">return</span> chambreService.updateChambre(c); }

    <span class="ann">@DeleteMapping</span>(<span class="str">"/delete/{id}"</span>)
    <span class="ann">@Operation</span>(summary = <span class="str">"Supprimer une chambre par ID"</span>)
    <span class="kw">public void</span> deleteChambre(<span class="ann">@PathVariable</span>(<span class="str">"id"</span>) <span class="type">Long</span> id) { chambreService.removeChambre(id); }

    <span class="ann">@GetMapping</span>(<span class="str">"/par-bloc/{nomBloc}"</span>)
    <span class="ann">@Operation</span>(summary = <span class="str">"R&eacute;cup&eacute;rer les chambres par nom de bloc"</span>)
    <span class="kw">public</span> <span class="type">List</span>&lt;<span class="type">Chambre</span>&gt; getChambresParNomBloc(<span class="ann">@PathVariable</span>(<span class="str">"nomBloc"</span>) <span class="type">String</span> nomBloc) {
        <span class="kw">return</span> chambreService.getChambresParNomBloc(nomBloc);
    }

    <span class="ann">@GetMapping</span>(<span class="str">"/par-type/{type}"</span>)
    <span class="ann">@Operation</span>(summary = <span class="str">"R&eacute;cup&eacute;rer les chambres par type"</span>)
    <span class="kw">public</span> <span class="type">List</span>&lt;<span class="type">Chambre</span>&gt; getChambresParType(<span class="ann">@PathVariable</span>(<span class="str">"type"</span>) <span class="type">TypeChambre</span> type) {
        <span class="kw">return</span> chambreService.getChambresParType(type);
    }
}</pre>
</div>

<div class="page-break"></div>

<h3>4.1 R&eacute;sum&eacute; des Endpoints REST</h3>
<table>
  <thead>
    <tr>
      <th>Module</th>
      <th>M&eacute;thode HTTP</th>
      <th>URL</th>
      <th>Action M&eacute;tier</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Bloc</strong></td>
      <td>GET / POST / PUT / DELETE</td>
      <td><code>/bloc/all</code>, <code>/bloc/{id}</code>, <code>/bloc/add</code>, <code>/bloc/delete/{id}</code></td>
      <td>CRUD complet</td>
    </tr>
    <tr>
      <td><strong>Bloc</strong></td>
      <td>PUT</td>
      <td><code>/bloc/affecter-chambres/{nomBloc}</code></td>
      <td>Affecte une liste de num&eacute;ros de chambres &agrave; un bloc</td>
    </tr>
    <tr>
      <td><strong>Chambre</strong></td>
      <td>GET / POST / PUT / DELETE</td>
      <td><code>/chambre/all</code>, <code>/chambre/add</code>, <code>/chambre/par-bloc/{nom}</code></td>
      <td>CRUD &amp; filtres par bloc ou type</td>
    </tr>
    <tr>
      <td><strong>Etudiant</strong></td>
      <td>GET / POST / PUT / DELETE</td>
      <td><code>/etudiant/all</code>, <code>/etudiant/add-all</code></td>
      <td>Gestion et ajout en lot d'&eacute;tudiants</td>
    </tr>
    <tr>
      <td><strong>Foyer</strong></td>
      <td>POST</td>
      <td><code>/foyer/add-affecter/{idUniversite}</code></td>
      <td>Ajout et affectation directe &agrave; l'universit&eacute;</td>
    </tr>
    <tr>
      <td><strong>Reservation</strong></td>
      <td>POST / DELETE</td>
      <td><code>/reservation/ajouter/{idChambre}/{cin}</code>, <code>/reservation/annuler/{cin}</code></td>
      <td>Prise et annulation de r&eacute;servations</td>
    </tr>
    <tr>
      <td><strong>Universite</strong></td>
      <td>PUT</td>
      <td><code>/universite/affecter-foyer/{idFoyer}/{nomUniv}</code>, <code>/universite/desaffecter/{id}</code></td>
      <td>Liaison/d&eacute;liaison de foyer</td>
    </tr>
  </tbody>
</table>

<h2>5. Documentation &amp; Validation Swagger UI</h2>
<p>
  L'application int&egrave;gre Springdoc OpenAPI avec une interface Swagger UI accessible sur :
  <br><code>http://localhost:8082/swagger-ui.html</code>.
  Elle permet de tester directement tous les endpoints REST (GET, POST, PUT, DELETE) et de v&eacute;rifier les retours JSON et codes HTTP.
</p>

<h2>6. Conclusion</h2>
<p>
  L'architecture Spring Boot 3 a &eacute;t&eacute; compl&eacute;t&eacute;e avec succ&egrave;s. Les couches Repository, Service et Controller
  assurent une s&eacute;paration nette des responsabilit&eacute;s et fournissent des APIs RESTful compl&egrave;tes pour le syst&egrave;me de gestion de foyer.
</p>

</body>
</html>
"""

def generate():
    os.makedirs("d:/gestionfoyer/reports", exist_ok=True)
    edge_bin = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"

    # 1. Compte Rendu 1
    html1 = HTML_CR1.replace("/*CSS*/", SHARED_CSS).replace("/*LOGO_B64*/", LOGO_B64)
    path_html1 = "d:/gestionfoyer/reports/cr1_simple.html"
    pdf1 = "d:/gestionfoyer/Compte_Rendu_1_Spring_Data_JPA_Entites_Associations.pdf"
    with open(path_html1, "w", encoding="utf-8") as f:
        f.write(html1)
    
    cmd1 = [edge_bin, "--headless", "--disable-gpu", "--no-pdf-header-footer", f"--print-to-pdf={pdf1}", f"file:///{os.path.abspath(path_html1).replace(os.sep, '/')}"]
    subprocess.run(cmd1, capture_output=True)
    if os.path.exists(pdf1):
        doc1 = pymupdf.open(pdf1)
        print(f"CR1 OK: {pdf1} | {len(doc1)} pages | {os.path.getsize(pdf1)/1024:.1f} KB")
        doc1.close()

    # 2. Compte Rendu 2
    html2 = HTML_CR2.replace("/*CSS*/", SHARED_CSS).replace("/*LOGO_B64*/", LOGO_B64)
    path_html2 = "d:/gestionfoyer/reports/cr2_simple.html"
    pdf2 = "d:/gestionfoyer/Compte_Rendu_2_Mise_en_oeuvre_Spring_Data_JPA_Spring_Web.pdf"
    with open(path_html2, "w", encoding="utf-8") as f:
        f.write(html2)
    
    cmd2 = [edge_bin, "--headless", "--disable-gpu", "--no-pdf-header-footer", f"--print-to-pdf={pdf2}", f"file:///{os.path.abspath(path_html2).replace(os.sep, '/')}"]
    subprocess.run(cmd2, capture_output=True)
    if os.path.exists(pdf2):
        doc2 = pymupdf.open(pdf2)
        print(f"CR2 OK: {pdf2} | {len(doc2)} pages | {os.path.getsize(pdf2)/1024:.1f} KB")
        doc2.close()

if __name__ == "__main__":
    generate()
