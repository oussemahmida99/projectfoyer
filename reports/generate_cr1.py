# -*- coding: utf-8 -*-
"""
Script de generation haute qualite du Compte Rendu 1 :
Spring Data JPA - Entites + Associations
"""

import os
import subprocess
import pymupdf

HTML_CR1 = """<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<title>Compte Rendu : Spring Data JPA - Entit&eacute;s + Associations</title>
<style>
  @page {
    size: A4;
    margin: 16mm 16mm 18mm 16mm;
    @top-left {
      content: "ESPRIT \u2022 4\u00e8me Ann\u00e9e Ing\u00e9nieur en Informatique";
      font-size: 8pt;
      font-family: 'Segoe UI', Arial, sans-serif;
      color: #94a3b8;
      text-transform: uppercase;
      letter-spacing: 0.5px;
    }
    @top-right {
      content: "Spring Data JPA : Entit\u00e9s & Associations";
      font-size: 8pt;
      font-family: 'Segoe UI', Arial, sans-serif;
      color: #94a3b8;
      font-weight: 600;
    }
    @bottom-left {
      content: "Projet Gestion Foyer Universitaire \u2022 Technologies Java & Spring Boot";
      font-size: 8pt;
      font-family: 'Segoe UI', Arial, sans-serif;
      color: #94a3b8;
    }
    @bottom-right {
      content: "Page " counter(page) " / " counter(pages);
      font-size: 8pt;
      font-family: 'Segoe UI', Arial, sans-serif;
      color: #0f172a;
      font-weight: bold;
    }
  }

  @page:first {
    margin: 0;
    @top-left { content: ""; }
    @top-right { content: ""; }
    @bottom-left { content: ""; }
    @bottom-right { content: ""; }
  }

  * { box-sizing: border-box; }

  body {
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
    font-size: 9.8pt;
    line-height: 1.55;
    color: #1e293b;
    background-color: #ffffff;
    margin: 0;
    padding: 0;
  }

  /* Cover Page */
  .cover-page {
    width: 100%;
    min-height: 100vh;
    padding: 35mm 25mm 25mm 25mm;
    background: linear-gradient(145deg, #0f172a 0%, #1e1b4b 50%, #31104b 100%);
    color: #ffffff;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    page-break-after: always;
    break-after: page;
  }

  .cover-header {
    border-bottom: 2px solid rgba(255, 255, 255, 0.15);
    padding-bottom: 20px;
  }

  .cover-institution {
    font-size: 13pt;
    font-weight: 700;
    letter-spacing: 1.5px;
    text-transform: uppercase;
    color: #e0e7ff;
    margin: 0 0 6px 0;
  }

  .cover-department {
    font-size: 9.5pt;
    color: #a5b4fc;
    letter-spacing: 0.5px;
    margin: 0;
  }

  .cover-body {
    margin-top: 35px;
    margin-bottom: 35px;
  }

  .cover-badge-category {
    display: inline-block;
    background: rgba(99, 102, 241, 0.25);
    border: 1px solid rgba(165, 180, 252, 0.4);
    color: #c7d2fe;
    padding: 6px 14px;
    border-radius: 9999px;
    font-size: 8.5pt;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 1px;
    margin-bottom: 18px;
  }

  .cover-title {
    font-size: 26pt;
    font-weight: 800;
    line-height: 1.18;
    color: #ffffff;
    margin: 0 0 14px 0;
  }

  .cover-title span {
    background: linear-gradient(90deg, #818cf8, #c084fc, #38bdf8);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
  }

  .cover-subtitle {
    font-size: 11.5pt;
    color: #cbd5e1;
    line-height: 1.5;
    max-width: 650px;
    margin: 0;
    font-weight: 300;
  }

  .tech-pills {
    display: flex;
    flex-wrap: wrap;
    gap: 8px;
    margin-top: 22px;
  }

  .tech-pill {
    background: rgba(255, 255, 255, 0.1);
    border: 1px solid rgba(255, 255, 255, 0.2);
    color: #f1f5f9;
    padding: 4px 10px;
    border-radius: 6px;
    font-size: 8pt;
    font-weight: 500;
  }

  .cover-meta {
    border-top: 1px solid rgba(255, 255, 255, 0.15);
    padding-top: 22px;
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 20px;
  }

  .meta-box h4 {
    margin: 0 0 5px 0;
    font-size: 7.5pt;
    text-transform: uppercase;
    letter-spacing: 1px;
    color: #94a3b8;
    font-weight: 600;
  }

  .meta-box p {
    margin: 0;
    font-size: 10pt;
    font-weight: 600;
    color: #f8fafc;
  }

  .meta-box span {
    font-size: 8.5pt;
    color: #cbd5e1;
    font-weight: 400;
  }

  .page-break {
    page-break-before: always;
    break-before: page;
  }

  h1, h2, h3, h4 {
    color: #0f172a;
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
  }

  h1 {
    font-size: 17pt;
    font-weight: 800;
    border-bottom: 2.5px solid #4f46e5;
    padding-bottom: 7px;
    margin-top: 26px;
    margin-bottom: 14px;
    display: flex;
    align-items: center;
    gap: 10px;
  }

  .h1-num {
    background: #4f46e5;
    color: white;
    font-size: 10.5pt;
    font-weight: 700;
    padding: 3px 9px;
    border-radius: 6px;
  }

  h2 {
    font-size: 12.5pt;
    font-weight: 700;
    color: #1e1b4b;
    margin-top: 20px;
    margin-bottom: 9px;
    border-left: 4px solid #6366f1;
    padding-left: 10px;
  }

  h3 {
    font-size: 10.5pt;
    font-weight: 600;
    color: #334155;
    margin-top: 14px;
    margin-bottom: 6px;
  }

  p {
    margin: 0 0 9px 0;
    text-align: justify;
  }

  .callout {
    border-radius: 8px;
    padding: 11px 15px;
    margin: 12px 0;
    font-size: 9.1pt;
    line-height: 1.5;
  }

  .callout-info {
    background-color: #eff6ff;
    border-left: 4px solid #3b82f6;
    color: #1e40af;
  }

  .callout-tip {
    background-color: #ecfdf5;
    border-left: 4px solid #10b981;
    color: #065f46;
  }

  .callout-warning {
    background-color: #fffbeb;
    border-left: 4px solid #f59e0b;
    color: #92400e;
  }

  .callout-title {
    font-weight: 700;
    margin-bottom: 4px;
    display: flex;
    align-items: center;
    gap: 6px;
    font-size: 9.3pt;
  }

  .code-container {
    background: #0f172a;
    border-radius: 8px;
    margin: 11px 0 14px 0;
    overflow: hidden;
    box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1);
  }

  .code-header {
    background: #1e293b;
    padding: 6px 14px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    border-bottom: 1px solid #334155;
  }

  .code-filename {
    color: #e2e8f0;
    font-size: 8pt;
    font-weight: 600;
    font-family: Consolas, monospace;
    display: flex;
    align-items: center;
    gap: 6px;
  }

  .code-badge {
    background: #312e81;
    color: #c7d2fe;
    font-size: 7pt;
    font-weight: 700;
    padding: 2px 7px;
    border-radius: 4px;
    text-transform: uppercase;
  }

  pre {
    margin: 0;
    padding: 11px 14px;
    font-family: Consolas, "Courier New", monospace;
    font-size: 8.3pt;
    line-height: 1.45;
    color: #f8fafc;
    overflow-x: auto;
    white-space: pre-wrap;
    word-break: break-all;
  }

  .kw { color: #f43f5e; font-weight: bold; }
  .type { color: #38bdf8; }
  .ann { color: #fbbf24; font-weight: 600; }
  .str { color: #a3e635; }
  .com { color: #64748b; font-style: italic; }

  table {
    width: 100%;
    border-collapse: collapse;
    margin: 12px 0;
    font-size: 8.6pt;
    background: #ffffff;
    box-shadow: 0 1px 3px 0 rgba(0, 0, 0, 0.05);
    border-radius: 6px;
    overflow: hidden;
  }

  th, td {
    padding: 7px 10px;
    text-align: left;
    border-bottom: 1px solid #e2e8f0;
  }

  th {
    background-color: #f8fafc;
    color: #334155;
    font-weight: 700;
    font-size: 8.1pt;
    text-transform: uppercase;
    letter-spacing: 0.5px;
    border-top: 1px solid #e2e8f0;
  }

  tr:nth-child(even) td { background-color: #fbfcfe; }
  tr:hover td { background-color: #f1f5f9; }

  .badge-pk {
    background: #dbeafe;
    color: #1e40af;
    padding: 2px 6px;
    border-radius: 4px;
    font-weight: 700;
    font-size: 7pt;
  }

  .badge-fk {
    background: #fef3c7;
    color: #92400e;
    padding: 2px 6px;
    border-radius: 4px;
    font-weight: 700;
    font-size: 7pt;
  }

  .toc-container {
    background: #f8fafc;
    border: 1px solid #e2e8f0;
    border-radius: 10px;
    padding: 18px 22px;
    margin: 18px 0 26px 0;
  }

  .toc-title {
    font-size: 13pt;
    font-weight: 800;
    color: #0f172a;
    margin: 0 0 12px 0;
    border-bottom: 2px solid #cbd5e1;
    padding-bottom: 6px;
  }

  .toc-list { list-style: none; padding: 0; margin: 0; }
  .toc-item {
    display: flex;
    justify-content: space-between;
    padding: 4px 0;
    border-bottom: 1px dotted #cbd5e1;
    font-size: 9.3pt;
  }
  .toc-item.sec { font-weight: 700; color: #1e1b4b; margin-top: 6px; }
  .toc-item.sub { padding-left: 18px; font-size: 8.6pt; color: #475569; }

  .diagram-box {
    text-align: center;
    background: #ffffff;
    border: 1px solid #cbd5e1;
    border-radius: 8px;
    padding: 12px;
    margin: 14px 0;
  }

  .diagram-caption {
    font-size: 8.1pt;
    color: #64748b;
    margin-top: 7px;
    font-style: italic;
  }

  .grid-2 {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 12px;
  }

  .card-summary {
    background: #f8fafc;
    border: 1px solid #e2e8f0;
    border-radius: 8px;
    padding: 10px 12px;
  }
  .card-summary h4 { margin: 0 0 6px 0; font-size: 9.2pt; color: #1e1b4b; }
  .card-summary code { font-size: 8pt; background: #e2e8f0; padding: 2px 5px; border-radius: 4px; }
</style>
</head>
<body>

<!-- ================= COVER PAGE ================= -->
<div class="cover-page">
  <div class="cover-header">
    <div class="cover-institution">ESPRIT &bull; &Eacute;COLE SUP&Eacute;RIEURE PRIV&Eacute;E D'ING&Eacute;NIERIE ET DE TECHNOLOGIES</div>
    <div class="cover-department">D&eacute;partement G&eacute;nie Logiciel &amp; Informatique &bull; Ann&eacute;e Universitaire 2024 / 2025</div>
  </div>

  <div class="cover-body">
    <div class="cover-badge-category">Rapport de Travaux Pratiques &amp; Ing&eacute;nierie Logicielle</div>
    <h1 class="cover-title">Spring Data JPA<br><span>Entit&eacute;s &amp; Associations</span></h1>
    <p class="cover-subtitle">
      Mod&eacute;lisation du domaine m&eacute;tier, mappage Objet-Relationnel (ORM) avec Hibernate 6 / Jakarta Persistence,
      ma&icirc;trise des associations unidirectionnelles / bidirectionnelles et r&eacute;solution des probl&eacute;matiques de cascade et de s&eacute;rialisation.
    </p>

    <div class="tech-pills">
      <span class="tech-pill">Java 17 LTS</span>
      <span class="tech-pill">Spring Boot 3.4.3</span>
      <span class="tech-pill">Spring Data JPA</span>
      <span class="tech-pill">Hibernate 6</span>
      <span class="tech-pill">PostgreSQL 16</span>
      <span class="tech-pill">Lombok</span>
    </div>
  </div>

  <div class="cover-meta">
    <div class="meta-box">
      <h4>Module &amp; Cadre</h4>
      <p>Technologies Java &amp; Framework Spring Boot</p>
      <span>Projet d'Atelier : Syst&egrave;me de Gestion de Foyer Universitaire</span>
    </div>
    <div class="meta-box">
      <h4>R&eacute;alis&eacute; par</h4>
      <p>&Eacute;tudiant Ing&eacute;nieur en Informatique</p>
      <span>Classe : 4&egrave;me Ann&eacute;e Ing&eacute;nieur (ESPRIT)</span>
    </div>
  </div>
</div>

<!-- ================= TABLE OF CONTENTS ================= -->
<div class="toc-container">
  <div class="toc-title">Table des Mati&egrave;res</div>
  <ul class="toc-list">
    <li class="toc-item sec"><span>1. Introduction &amp; Contexte G&eacute;n&eacute;ral du Projet</span><span>03</span></li>
    <li class="toc-item sub"><span>1.1 Contexte et Enjeux de l'Application "Gestion Foyer"</span><span>03</span></li>
    <li class="toc-item sub"><span>1.2 Objectifs P&eacute;dagogiques &amp; Comp&eacute;tences M&eacute;tier</span><span>03</span></li>
    <li class="toc-item sub"><span>1.3 Environnement Technologique &amp; D&eacute;pendances Maven</span><span>04</span></li>
    <li class="toc-item sec"><span>2. Mod&eacute;lisation M&eacute;tier &amp; Diagramme de Classes UML</span><span>04</span></li>
    <li class="toc-item sub"><span>2.1 Description des Entit&eacute;s du Domaine</span><span>04</span></li>
    <li class="toc-item sub"><span>2.2 Diagramme de Classes M&eacute;tier (UML 2.5)</span><span>05</span></li>
    <li class="toc-item sub"><span>2.3 Matrice des Multiplicit&eacute;s et Sens de Navigation</span><span>06</span></li>
    <li class="toc-item sec"><span>3. Mappage Objet-Relationnel (ORM) des Entit&eacute;s</span><span>06</span></li>
    <li class="toc-item sub"><span>3.1 R&ocirc;le Fondamental des Annotations JPA &amp; Lombok</span><span>06</span></li>
    <li class="toc-item sub"><span>3.2 L'&Eacute;num&eacute;ration TypeChambre (@Enumerated)</span><span>07</span></li>
    <li class="toc-item sub"><span>3.3 Entit&eacute;s Universite, Foyer, Bloc &amp; Chambre</span><span>07</span></li>
    <li class="toc-item sub"><span>3.4 Entit&eacute;s Etudiant &amp; Reservation</span><span>09</span></li>
    <li class="toc-item sec"><span>4. Mise en &OElig;uvre Approfondie des Associations JPA</span><span>11</span></li>
    <li class="toc-item sub"><span>4.1 Concept de C&ocirc;t&eacute; Propri&eacute;taire (Owner) vs C&ocirc;t&eacute; Inverse (mappedBy)</span><span>11</span></li>
    <li class="toc-item sub"><span>4.2 Association One-to-One : Universite &harr; Foyer</span><span>11</span></li>
    <li class="toc-item sub"><span>4.3 Association One-to-Many / Many-to-One : Foyer &harr; Bloc</span><span>12</span></li>
    <li class="toc-item sub"><span>4.4 Association One-to-Many / Many-to-One : Bloc &harr; Chambre</span><span>13</span></li>
    <li class="toc-item sub"><span>4.5 Association One-to-Many Unidirectionnelle : Chambre &rarr; Reservation</span><span>14</span></li>
    <li class="toc-item sub"><span>4.6 Association Many-to-Many : Reservation &harr; Etudiant (@JoinTable)</span><span>15</span></li>
    <li class="toc-item sub"><span>4.7 Gestion des Cascades (CascadeType.ALL) &amp; Cycle de Vie</span><span>16</span></li>
    <li class="toc-item sec"><span>5. Probl&eacute;matiques Avanc&eacute;es &amp; Bonnes Pratiques de Persistance</span><span>17</span></li>
    <li class="toc-item sub"><span>5.1 Pr&eacute;vention des Boucles Infinies (StackOverflowError) &amp; @JsonIgnore</span><span>17</span></li>
    <li class="toc-item sub"><span>5.2 Exclusion des Associations dans Lombok @ToString</span><span>17</span></li>
    <li class="toc-item sub"><span>5.3 Initialisation S&eacute;curis&eacute;e des Collections avec @Builder.Default</span><span>18</span></li>
    <li class="toc-item sec"><span>6. Configuration de la Persistance &amp; Sch&eacute;ma Relationnel G&eacute;n&eacute;r&eacute;</span><span>18</span></li>
    <li class="toc-item sub"><span>6.1 Configuration PostgreSQL (application.properties)</span><span>18</span></li>
    <li class="toc-item sub"><span>6.2 DDL Hibernate &amp; Sch&eacute;ma Relationnel PostgreSQL</span><span>19</span></li>
    <li class="toc-item sec"><span>7. Conclusion &amp; Bilan de l'Atelier</span><span>20</span></li>
  </ul>
</div>

<!-- ================= SECTION 1 ================= -->
<h1><span class="h1-num">1</span> Introduction &amp; Contexte G&eacute;n&eacute;ral du Projet</h1>

<h2>1.1 Contexte et Enjeux de l'Application "Gestion Foyer"</h2>
<p>
  Dans le cadre de la gestion des infrastructures d'h&eacute;bergement universitaire, les &eacute;tablissements d'enseignement sup&eacute;rieur
  sont confront&eacute;s &agrave; des d&eacute;fis organisationnels majeurs : attribution des foyers aux campus universitaires, segmentation des b&acirc;timents en blocs,
  gestion fine des capacit&eacute;s d'accueil des chambres selon leur typologie (simple, double ou triple), et tra&ccedil;abilit&eacute; rigoureuse des r&eacute;servations annuelles
  effectu&eacute;es par les &eacute;tudiants.
</p>
<p>
  Le projet <strong>Gestion Foyer</strong> s'inscrit dans cette dynamique en fournissant une solution backend moderne,
  hautement performante et &eacute;volutive, d&eacute;velopp&eacute;e avec le framework <strong>Spring Boot 3</strong> et l'&eacute;cosyst&egrave;me <strong>Spring Data JPA</strong>.
  Ce premier compte rendu est d&eacute;di&eacute; au socle fondamental du syst&egrave;me : la couche de persistance, la mod&eacute;lisation objet du domaine et le mappage
  relationnel rigoureux des entit&eacute;s et de leurs interactions complexes.
</p>

<h2>1.2 Objectifs P&eacute;dagogiques &amp; Comp&eacute;tences M&eacute;tier</h2>
<p>La r&eacute;alisation de ce travail pratique vise l'acquisition et la consolidation des comp&eacute;tences cl&eacute;s suivantes :</p>
<ul>
  <li><strong>Conception d'un mod&egrave;le de domaine riche :</strong> Traduire des exigences m&eacute;tier complexes en un diagramme de classes UML coh&eacute;rent et normalis&eacute;.</li>
  <li><strong>Mappage Objet-Relationnel (ORM) standardis&eacute; :</strong> Ma&icirc;triser les sp&eacute;cifications <code>Jakarta Persistence API (JPA)</code> et son fournisseur Hibernate 6 sous Spring Boot 3.</li>
  <li><strong>Impl&eacute;mentation compl&egrave;te des cardinalit&eacute;s :</strong> Mettre en &oelig;uvre avec pr&eacute;cision l'ensemble des types d'associations JPA (<code>@OneToOne</code>, <code>@OneToMany</code>, <code>@ManyToOne</code>, <code>@ManyToMany</code>).</li>
  <li><strong>Ma&icirc;trise de la bidirectionnalit&eacute; :</strong> Identifier rigoureusement le c&ocirc;t&eacute; propri&eacute;taire (Owner) d&eacute;tenant la cl&eacute; &eacute;trang&egrave;re physique via <code>@JoinColumn</code> ou <code>@JoinTable</code>, et le c&ocirc;t&eacute; inverse caract&eacute;ris&eacute; par l'attribut <code>mappedBy</code>.</li>
  <li><strong>Gestion des cascades et int&eacute;grit&eacute; :</strong> D&eacute;finir les strat&eacute;gies de propagation des op&eacute;rations (<code>CascadeType.ALL</code>) pour garantir la coh&eacute;rence transactionnelle de la base de donn&eacute;es.</li>
  <li><strong>R&eacute;solution des &eacute;cueils de s&eacute;rialisation :</strong> Anticiper et neutraliser les r&eacute;cursions infinies (<code>StackOverflowError</code>) g&eacute;n&eacute;r&eacute;es par Jackson et Lombok gr&acirc;ce &agrave; <code>@JsonIgnore</code> et <code>@ToString(exclude = ...)</code>.</li>
</ul>

<h2>1.3 Environnement Technologique &amp; D&eacute;pendances Maven</h2>
<p>
  L'application repose sur un ensemble de technologies &eacute;prouv&eacute;es dans le monde professionnel Java d'entreprise.
  Le fichier <code>pom.xml</code> int&egrave;gre les d&eacute;pendances cl&eacute;s n&eacute;cessaires &agrave; la persistance et &agrave; la productivit&eacute; du code :
</p>

<table>
  <thead>
    <tr>
      <th>Composant</th>
      <th>Version / Sp&eacute;cification</th>
      <th>R&ocirc;le &amp; Utilit&eacute; dans le Projet</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Spring Boot Starter Data JPA</strong></td>
      <td>3.4.3 (Jakarta EE 10)</td>
      <td>Fournit Spring Data JPA, Hibernate 6, HikariCP (pool de connexions) et l'API transactionnelle Jakarta.</td>
    </tr>
    <tr>
      <td><strong>PostgreSQL JDBC Driver</strong></td>
      <td>Runtime PostgreSQL Driver</td>
      <td>Pilote de communication haute performance avec le SGBD relationnel PostgreSQL.</td>
    </tr>
    <tr>
      <td><strong>Project Lombok</strong></td>
      <td>1.18.x (Annotation Processor)</td>
      <td>G&eacute;n&eacute;ration automatis&eacute;e &agrave; la compilation des getters, setters, constructeurs, builders et m&eacute;thodes toString.</td>
    </tr>
    <tr>
      <td><strong>Java Development Kit (JDK)</strong></td>
      <td>Java 17 LTS</td>
      <td>Plateforme d'ex&eacute;cution moderne avec support natif des Records, Pattern Matching et performances de la JVM.</td>
    </tr>
  </tbody>
</table>

<!-- ================= SECTION 2 ================= -->
<div class="page-break"></div>
<h1><span class="h1-num">2</span> Mod&eacute;lisation M&eacute;tier &amp; Diagramme de Classes UML</h1>

<h2>2.1 Description des Entit&eacute;s du Domaine</h2>
<p>
  Le domaine m&eacute;tier s'articule autour de six entit&eacute;s principales et d'une &eacute;num&eacute;ration, refl&eacute;tant fid&egrave;lement le fonctionnement d'un r&eacute;seau universitaire :
</p>
<ul>
  <li><strong>Universite :</strong> Repr&eacute;sente l'institution acad&eacute;mique propri&eacute;taire d'un foyer. Elle est identifi&eacute;e par un ID technique, un nom unique et une adresse g&eacute;ographique.</li>
  <li><strong>Foyer :</strong> Repr&eacute;sente la structure d'h&eacute;bergement rattach&eacute;e &agrave; une universit&eacute;. Un foyer poss&egrave;de un nom, une capacit&eacute; globale d'accueil et regroupe plusieurs pavillons ou blocs.</li>
  <li><strong>Bloc :</strong> Repr&eacute;sente un b&acirc;timent ou une aile au sein du foyer (ex: "Bloc A", "Bloc B"). Il est caract&eacute;ris&eacute; par un nom et une capacit&eacute; d'accueil propre, et contient un ensemble de chambres.</li>
  <li><strong>Chambre :</strong> Repr&eacute;sente la pi&egrave;ce d'h&eacute;bergement individuelle. Chaque chambre poss&egrave;de un num&eacute;ro unique, appartient &agrave; un bloc sp&eacute;cifique, et pr&eacute;sente un type d'occupation d&eacute;fini par l'&eacute;num&eacute;ration <code>TypeChambre</code>.</li>
  <li><strong>TypeChambre :</strong> &Eacute;num&eacute;ration d&eacute;finissant les capacit&eacute;s contractuelles d'accueil : <code>SIMPLE</code> (1 &eacute;tudiant), <code>DOUBLE</code> (2 &eacute;tudiants), <code>TRIPLE</code> (3 &eacute;tudiants).</li>
  <li><strong>Etudiant :</strong> Repr&eacute;sente le r&eacute;sident &eacute;tudiant. Il est caract&eacute;ris&eacute; par son num&eacute;ro de CIN (Carte d'Identit&eacute; Nationale), son nom, pr&eacute;nom, &eacute;cole d'attache et date de naissance.</li>
  <li><strong>Reservation :</strong> Mat&eacute;rialise l'acte contractuel d'attribution d'une place en chambre pour une ann&eacute;e universitaire donn&eacute;e. Elle est identifi&eacute;e par un identifiant m&eacute;tier structur&eacute; (ex: <code>"101-BlocA-2025"</code>) et poss&egrave;de un statut de validit&eacute;.</li>
</ul>

<h2>2.2 Diagramme de Classes M&eacute;tier (UML 2.5)</h2>
<p>
  Le diagramme vectoriel ci-dessous synth&eacute;tise la mod&eacute;lisation objet, les attributs typ&eacute;s et l'ensemble des relations navigables :
</p>

<div class="diagram-box">
  <svg width="100%" height="280" viewBox="0 0 850 280" xmlns="http://www.w3.org/2000/svg">
    <!-- Universite -->
    <g transform="translate(15, 20)">
      <rect width="150" height="110" rx="6" fill="#f8fafc" stroke="#4f46e5" stroke-width="2"/>
      <rect width="150" height="26" rx="6" fill="#4f46e5"/>
      <text x="75" y="17" fill="#ffffff" font-size="11" font-weight="bold" text-anchor="middle" font-family="Segoe UI, sans-serif">Universite</text>
      <text x="10" y="45" fill="#1e293b" font-size="9" font-family="Consolas, monospace">- idUniversite : Long</text>
      <text x="10" y="62" fill="#1e293b" font-size="9" font-family="Consolas, monospace">- nomUniversite : String</text>
      <text x="10" y="79" fill="#1e293b" font-size="9" font-family="Consolas, monospace">- adresse : String</text>
      <text x="10" y="96" fill="#4f46e5" font-size="9" font-family="Consolas, monospace">- foyer : Foyer</text>
    </g>

    <!-- Association Universite - Foyer -->
    <line x1="165" y1="75" x2="225" y2="75" stroke="#4f46e5" stroke-width="2"/>
    <text x="175" y="68" fill="#475569" font-size="9" font-family="Segoe UI">1..1</text>
    <text x="205" y="68" fill="#475569" font-size="9" font-family="Segoe UI">0..1</text>
    <polygon points="225,75 217,71 217,79" fill="#4f46e5"/>

    <!-- Foyer -->
    <g transform="translate(225, 20)">
      <rect width="150" height="110" rx="6" fill="#f8fafc" stroke="#059669" stroke-width="2"/>
      <rect width="150" height="26" rx="6" fill="#059669"/>
      <text x="75" y="17" fill="#ffffff" font-size="11" font-weight="bold" text-anchor="middle" font-family="Segoe UI, sans-serif">Foyer</text>
      <text x="10" y="45" fill="#1e293b" font-size="9" font-family="Consolas, monospace">- idFoyer : Long</text>
      <text x="10" y="62" fill="#1e293b" font-size="9" font-family="Consolas, monospace">- nomFoyer : String</text>
      <text x="10" y="79" fill="#1e293b" font-size="9" font-family="Consolas, monospace">- capaciteFoyer : Long</text>
      <text x="10" y="96" fill="#059669" font-size="9" font-family="Consolas, monospace">- blocs : Set&lt;Bloc&gt;</text>
    </g>

    <!-- Association Foyer - Bloc -->
    <line x1="375" y1="75" x2="435" y2="75" stroke="#059669" stroke-width="2"/>
    <text x="385" y="68" fill="#475569" font-size="9" font-family="Segoe UI">1..1</text>
    <text x="410" y="68" fill="#475569" font-size="9" font-family="Segoe UI">0..*</text>
    <polygon points="435,75 427,71 427,79" fill="#059669"/>

    <!-- Bloc -->
    <g transform="translate(435, 20)">
      <rect width="150" height="110" rx="6" fill="#f8fafc" stroke="#d97706" stroke-width="2"/>
      <rect width="150" height="26" rx="6" fill="#d97706"/>
      <text x="75" y="17" fill="#ffffff" font-size="11" font-weight="bold" text-anchor="middle" font-family="Segoe UI, sans-serif">Bloc</text>
      <text x="10" y="45" fill="#1e293b" font-size="9" font-family="Consolas, monospace">- idBloc : Long</text>
      <text x="10" y="62" fill="#1e293b" font-size="9" font-family="Consolas, monospace">- nomBloc : String</text>
      <text x="10" y="79" fill="#1e293b" font-size="9" font-family="Consolas, monospace">- capaciteBloc : Long</text>
      <text x="10" y="96" fill="#d97706" font-size="9" font-family="Consolas, monospace">- chambres : Set&lt;Chambre&gt;</text>
    </g>

    <!-- Association Bloc - Chambre -->
    <line x1="585" y1="75" x2="645" y2="75" stroke="#d97706" stroke-width="2"/>
    <text x="595" y="68" fill="#475569" font-size="9" font-family="Segoe UI">1..1</text>
    <text x="620" y="68" fill="#475569" font-size="9" font-family="Segoe UI">0..*</text>
    <polygon points="645,75 637,71 637,79" fill="#d97706"/>

    <!-- Chambre -->
    <g transform="translate(645, 20)">
      <rect width="175" height="110" rx="6" fill="#f8fafc" stroke="#dc2626" stroke-width="2"/>
      <rect width="175" height="26" rx="6" fill="#dc2626"/>
      <text x="87" y="17" fill="#ffffff" font-size="11" font-weight="bold" text-anchor="middle" font-family="Segoe UI, sans-serif">Chambre</text>
      <text x="10" y="45" fill="#1e293b" font-size="9" font-family="Consolas, monospace">- idChambre : Long</text>
      <text x="10" y="62" fill="#1e293b" font-size="9" font-family="Consolas, monospace">- numeroChambre : Long</text>
      <text x="10" y="79" fill="#1e293b" font-size="9" font-family="Consolas, monospace">- typeC : TypeChambre</text>
      <text x="10" y="96" fill="#dc2626" font-size="9" font-family="Consolas, monospace">- reservations : Set&lt;Res&gt;</text>
    </g>

    <!-- Enum TypeChambre -->
    <g transform="translate(685, 160)">
      <rect width="135" height="85" rx="6" fill="#fef2f2" stroke="#dc2626" stroke-width="1.5" stroke-dasharray="4"/>
      <rect width="135" height="22" rx="6" fill="#fecaca"/>
      <text x="67" y="15" fill="#991b1b" font-size="9.5" font-weight="bold" text-anchor="middle" font-family="Segoe UI">&lt;&lt;enumeration&gt;&gt;</text>
      <text x="67" y="32" fill="#991b1b" font-size="10" font-weight="bold" text-anchor="middle" font-family="Segoe UI">TypeChambre</text>
      <text x="15" y="52" fill="#7f1d1d" font-size="8.5" font-family="Consolas">+ SIMPLE</text>
      <text x="15" y="66" fill="#7f1d1d" font-size="8.5" font-family="Consolas">+ DOUBLE</text>
      <text x="15" y="80" fill="#7f1d1d" font-size="8.5" font-family="Consolas">+ TRIPLE</text>
    </g>
    <line x1="732" y1="130" x2="732" y2="160" stroke="#dc2626" stroke-dasharray="3" stroke-width="1.5"/>

    <!-- Association Chambre -> Reservation -->
    <path d="M 670,130 L 670,180 L 530,180" fill="none" stroke="#2563eb" stroke-width="2"/>
    <text x="675" y="145" fill="#475569" font-size="9" font-family="Segoe UI">1..1</text>
    <text x="540" y="173" fill="#475569" font-size="9" font-family="Segoe UI">0..*</text>
    <polygon points="530,180 538,176 538,184" fill="#2563eb"/>

    <!-- Reservation -->
    <g transform="translate(355, 145)">
      <rect width="175" height="110" rx="6" fill="#f8fafc" stroke="#2563eb" stroke-width="2"/>
      <rect width="175" height="26" rx="6" fill="#2563eb"/>
      <text x="87" y="17" fill="#ffffff" font-size="11" font-weight="bold" text-anchor="middle" font-family="Segoe UI, sans-serif">Reservation</text>
      <text x="10" y="45" fill="#1e293b" font-size="9" font-family="Consolas, monospace">- idReservation : String</text>
      <text x="10" y="62" fill="#1e293b" font-size="9" font-family="Consolas, monospace">- anneeUniv : LocalDate</text>
      <text x="10" y="79" fill="#1e293b" font-size="9" font-family="Consolas, monospace">- estValide : Boolean</text>
      <text x="10" y="96" fill="#2563eb" font-size="9" font-family="Consolas, monospace">- etudiants : Set&lt;Etudiant&gt;</text>
    </g>

    <!-- Association Reservation - Etudiant -->
    <line x1="355" y1="200" x2="255" y2="200" stroke="#7c3aed" stroke-width="2"/>
    <text x="325" y="193" fill="#475569" font-size="9" font-family="Segoe UI">0..*</text>
    <text x="265" y="193" fill="#475569" font-size="9" font-family="Segoe UI">1..*</text>
    <polygon points="255,200 263,196 263,204" fill="#7c3aed"/>

    <!-- Etudiant -->
    <g transform="translate(85, 145)">
      <rect width="170" height="120" rx="6" fill="#f8fafc" stroke="#7c3aed" stroke-width="2"/>
      <rect width="170" height="26" rx="6" fill="#7c3aed"/>
      <text x="85" y="17" fill="#ffffff" font-size="11" font-weight="bold" text-anchor="middle" font-family="Segoe UI, sans-serif">Etudiant</text>
      <text x="10" y="45" fill="#1e293b" font-size="9" font-family="Consolas, monospace">- idEtudiant : Long</text>
      <text x="10" y="59" fill="#1e293b" font-size="9" font-family="Consolas, monospace">- nomEt, prenomEt : String</text>
      <text x="10" y="73" fill="#1e293b" font-size="9" font-family="Consolas, monospace">- cin : Long</text>
      <text x="10" y="87" fill="#1e293b" font-size="9" font-family="Consolas, monospace">- ecole : String</text>
      <text x="10" y="101" fill="#1e293b" font-size="9" font-family="Consolas, monospace">- dateNaissance : LocalDate</text>
    </g>
  </svg>
  <div class="diagram-caption">Figure 1 : Diagramme de classes UML complet du syst&egrave;me "Gestion Foyer" avec multiplicit&eacute;s et types.</div>
</div>

<h2>2.3 Matrice des Multiplicit&eacute;s et Sens de Navigation</h2>
<table>
  <thead>
    <tr>
      <th>Entit&eacute; Source</th>
      <th>Entit&eacute; Cible</th>
      <th>Type Relation</th>
      <th>Sens de Navigation</th>
      <th>C&ocirc;t&eacute; Propri&eacute;taire (Owner)</th>
      <th>Table Physique d'Accueil FK / Jointure</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><code>Universite</code></td>
      <td><code>Foyer</code></td>
      <td>One-to-One</td>
      <td>Bidirectionnel</td>
      <td><code>Universite</code> (avec <code>@JoinColumn</code>)</td>
      <td>Table <code>universite</code> (colonne <code>id_foyer</code>)</td>
    </tr>
    <tr>
      <td><code>Foyer</code></td>
      <td><code>Bloc</code></td>
      <td>One-to-Many</td>
      <td>Bidirectionnel</td>
      <td><code>Bloc</code> (avec <code>@ManyToOne</code>)</td>
      <td>Table <code>bloc</code> (colonne <code>id_foyer</code>)</td>
    </tr>
    <tr>
      <td><code>Bloc</code></td>
      <td><code>Chambre</code></td>
      <td>One-to-Many</td>
      <td>Bidirectionnel</td>
      <td><code>Chambre</code> (avec <code>@ManyToOne</code>)</td>
      <td>Table <code>chambre</code> (colonne <code>id_bloc</code>)</td>
    </tr>
    <tr>
      <td><code>Chambre</code></td>
      <td><code>Reservation</code></td>
      <td>One-to-Many</td>
      <td>Unidirectionnel</td>
      <td><code>Chambre</code> (avec <code>@JoinColumn</code>)</td>
      <td>Table <code>reservation</code> (colonne <code>id_chambre</code>)</td>
    </tr>
    <tr>
      <td><code>Reservation</code></td>
      <td><code>Etudiant</code></td>
      <td>Many-to-Many</td>
      <td>Bidirectionnel</td>
      <td><code>Reservation</code> (avec <code>@JoinTable</code>)</td>
      <td>Table associative <code>reservation_etudiant</code></td>
    </tr>
  </tbody>
</table>

<!-- ================= SECTION 3 ================= -->
<div class="page-break"></div>
<h1><span class="h1-num">3</span> Mappage Objet-Relationnel (ORM) des Entit&eacute;s</h1>

<h2>3.1 R&ocirc;le Fondamental des Annotations JPA &amp; Lombok</h2>
<p>
  Toutes les entit&eacute;s de l'application impl&eacute;mentent l'interface standard <code>Serializable</code> pour assurer leur transmissibilit&eacute;
  &agrave; travers les flux r&eacute;seau et leur mise en cache potentielle. L'emploi conjoint des annotations Jakarta Persistence et de la biblioth&egrave;que
  Lombok offre une expressivit&eacute; maximale tout en &eacute;liminant le code r&eacute;p&eacute;titif (boilerplate) :
</p>
<ul>
  <li><code>@Entity :</code> D&eacute;clare la classe Java comme une entit&eacute; persistante g&eacute;r&eacute;e par le contexte de persistance EntityManager.</li>
  <li><code>@Id :</code> D&eacute;signe l'attribut servant de cl&eacute; primaire de l'entit&eacute;.</li>
  <li><code>@GeneratedValue(strategy = GenerationType.IDENTITY) :</code> D&eacute;l&egrave;gue l'incr&eacute;mentation de la cl&eacute; primaire au m&eacute;canisme d'auto-incr&eacute;mentation natif du SGBD (colonne de type <code>BIGSERIAL</code> sous PostgreSQL).</li>
  <li><code>@Getter / @Setter :</code> G&eacute;n&egrave;re dynamiquement les accesseurs et mutateurs pour chaque champ.</li>
  <li><code>@NoArgsConstructor / @AllArgsConstructor :</code> G&eacute;n&egrave;re le constructeur sans argument (obligatoire pour JPA) et le constructeur complet.</li>
  <li><code>@Builder :</code> Impl&eacute;mente le patron de conception Builder pour une instanciation fluide et s&eacute;curis&eacute;e des objets.</li>
  <li><code>@ToString(exclude = ...) :</code> G&eacute;n&egrave;re une repr&eacute;sentation textuelle tout en excluant explicitement les associations circulaires.</li>
</ul>

<h2>3.2 L'&Eacute;num&eacute;ration TypeChambre (@Enumerated)</h2>
<p>
  Pour typer les chambres selon leur capacit&eacute;, l'&eacute;num&eacute;ration <code>TypeChambre</code> est utilis&eacute;e conjointement avec l'annotation <code>@Enumerated(EnumType.STRING)</code>.
  Ce choix technique est primordial : par d&eacute;faut, JPA stocke les &eacute;num&eacute;rations sous forme d'entiers ordinaux (0, 1, 2). En cas d'ajout ou de r&eacute;ordonnancement futur des constantes,
  l'int&eacute;grit&eacute; des donn&eacute;es existantes serait irr&eacute;m&eacute;diablement compromise. L'option <code>STRING</code> persiste explicitement les libell&eacute;s textuels dans la colonne PostgreSQL.
</p>

<div class="code-container">
  <div class="code-header">
    <span class="code-filename">tn/esprit/gestionfoyer/entity/TypeChambre.java</span>
    <span class="code-badge">Enum Java</span>
  </div>
  <pre><span class="kw">package</span> tn.esprit.gestionfoyer.entity;

<span class="kw">public enum</span> <span class="type">TypeChambre</span> {
    SIMPLE,
    DOUBLE,
    TRIPLE
}</pre>
</div>

<h2>3.3 Entit&eacute;s Universite, Foyer, Bloc &amp; Chambre</h2>
<p>
  Examinons l'impl&eacute;mentation effective des quatre premi&egrave;res entit&eacute;s constituant la hi&eacute;rarchie physique d'h&eacute;bergement :
</p>

<div class="code-container">
  <div class="code-header">
    <span class="code-filename">tn/esprit/gestionfoyer/entity/Universite.java</span>
    <span class="code-badge">Entity JPA</span>
  </div>
  <pre><span class="kw">package</span> tn.esprit.gestionfoyer.entity;

<span class="kw">import</span> jakarta.persistence.*;
<span class="kw">import</span> lombok.*;
<span class="kw">import</span> java.io.Serializable;

<span class="ann">@Entity</span>
<span class="ann">@Getter</span>
<span class="ann">@Setter</span>
<span class="ann">@NoArgsConstructor</span>
<span class="ann">@AllArgsConstructor</span>
<span class="ann">@Builder</span>
<span class="ann">@ToString</span>
<span class="kw">public class</span> <span class="type">Universite</span> <span class="kw">implements</span> <span class="type">Serializable</span> {

    <span class="ann">@Id</span>
    <span class="ann">@GeneratedValue</span>(strategy = GenerationType.IDENTITY)
    <span class="kw">private</span> <span class="type">Long</span> idUniversite;

    <span class="kw">private</span> <span class="type">String</span> nomUniversite;
    <span class="kw">private</span> <span class="type">String</span> adresse;

    <span class="ann">@OneToOne</span>(cascade = CascadeType.ALL)
    <span class="ann">@JoinColumn</span>(name = <span class="str">"id_foyer"</span>)
    <span class="kw">private</span> <span class="type">Foyer</span> foyer;
}</pre>
</div>

<div class="code-container">
  <div class="code-header">
    <span class="code-filename">tn/esprit/gestionfoyer/entity/Foyer.java</span>
    <span class="code-badge">Entity JPA</span>
  </div>
  <pre><span class="kw">package</span> tn.esprit.gestionfoyer.entity;

<span class="kw">import</span> com.fasterxml.jackson.annotation.JsonIgnore;
<span class="kw">import</span> jakarta.persistence.*;
<span class="kw">import</span> lombok.*;
<span class="kw">import</span> java.io.Serializable;
<span class="kw">import</span> java.util.HashSet;
<span class="kw">import</span> java.util.Set;

<span class="ann">@Entity</span>
<span class="ann">@Getter</span>
<span class="ann">@Setter</span>
<span class="ann">@NoArgsConstructor</span>
<span class="ann">@AllArgsConstructor</span>
<span class="ann">@Builder</span>
<span class="ann">@ToString</span>(exclude = {<span class="str">"universite"</span>, <span class="str">"blocs"</span>})
<span class="kw">public class</span> <span class="type">Foyer</span> <span class="kw">implements</span> <span class="type">Serializable</span> {

    <span class="ann">@Id</span>
    <span class="ann">@GeneratedValue</span>(strategy = GenerationType.IDENTITY)
    <span class="kw">private</span> <span class="type">Long</span> idFoyer;

    <span class="kw">private</span> <span class="type">String</span> nomFoyer;
    <span class="kw">private</span> <span class="type">Long</span> capaciteFoyer;

    <span class="ann">@OneToOne</span>(mappedBy = <span class="str">"foyer"</span>)
    <span class="kw">private</span> <span class="type">Universite</span> universite;

    <span class="ann">@JsonIgnore</span>
    <span class="ann">@OneToMany</span>(mappedBy = <span class="str">"foyer"</span>, cascade = CascadeType.ALL)
    <span class="ann">@Builder.Default</span>
    <span class="kw">private</span> <span class="type">Set</span>&lt;<span class="type">Bloc</span>&gt; blocs = <span class="kw">new</span> <span class="type">HashSet</span>&lt;&gt;();
}</pre>
</div>

<div class="page-break"></div>
<div class="code-container">
  <div class="code-header">
    <span class="code-filename">tn/esprit/gestionfoyer/entity/Bloc.java</span>
    <span class="code-badge">Entity JPA</span>
  </div>
  <pre><span class="kw">package</span> tn.esprit.gestionfoyer.entity;

<span class="kw">import</span> com.fasterxml.jackson.annotation.JsonIgnore;
<span class="kw">import</span> jakarta.persistence.*;
<span class="kw">import</span> lombok.*;
<span class="kw">import</span> java.io.Serializable;
<span class="kw">import</span> java.util.HashSet;
<span class="kw">import</span> java.util.Set;

<span class="ann">@Entity</span>
<span class="ann">@Getter</span>
<span class="ann">@Setter</span>
<span class="ann">@NoArgsConstructor</span>
<span class="ann">@AllArgsConstructor</span>
<span class="ann">@Builder</span>
<span class="ann">@ToString</span>(exclude = {<span class="str">"foyer"</span>, <span class="str">"chambres"</span>})
<span class="kw">public class</span> <span class="type">Bloc</span> <span class="kw">implements</span> <span class="type">Serializable</span> {

    <span class="ann">@Id</span>
    <span class="ann">@GeneratedValue</span>(strategy = GenerationType.IDENTITY)
    <span class="kw">private</span> <span class="type">Long</span> idBloc;

    <span class="kw">private</span> <span class="type">String</span> nomBloc;
    <span class="kw">private</span> <span class="type">Long</span> capaciteBloc;

    <span class="ann">@ManyToOne</span>
    <span class="ann">@JoinColumn</span>(name = <span class="str">"id_foyer"</span>)
    <span class="kw">private</span> <span class="type">Foyer</span> foyer;

    <span class="ann">@JsonIgnore</span>
    <span class="ann">@OneToMany</span>(mappedBy = <span class="str">"bloc"</span>, cascade = CascadeType.ALL)
    <span class="ann">@Builder.Default</span>
    <span class="kw">private</span> <span class="type">Set</span>&lt;<span class="type">Chambre</span>&gt; chambres = <span class="kw">new</span> <span class="type">HashSet</span>&lt;&gt;();
}</pre>
</div>

<div class="code-container">
  <div class="code-header">
    <span class="code-filename">tn/esprit/gestionfoyer/entity/Chambre.java</span>
    <span class="code-badge">Entity JPA</span>
  </div>
  <pre><span class="kw">package</span> tn.esprit.gestionfoyer.entity;

<span class="kw">import</span> jakarta.persistence.*;
<span class="kw">import</span> lombok.*;
<span class="kw">import</span> java.io.Serializable;
<span class="kw">import</span> java.util.HashSet;
<span class="kw">import</span> java.util.Set;

<span class="ann">@Entity</span>
<span class="ann">@Getter</span>
<span class="ann">@Setter</span>
<span class="ann">@NoArgsConstructor</span>
<span class="ann">@AllArgsConstructor</span>
<span class="ann">@Builder</span>
<span class="ann">@ToString</span>(exclude = {<span class="str">"bloc"</span>, <span class="str">"reservations"</span>})
<span class="kw">public class</span> <span class="type">Chambre</span> <span class="kw">implements</span> <span class="type">Serializable</span> {

    <span class="ann">@Id</span>
    <span class="ann">@GeneratedValue</span>(strategy = GenerationType.IDENTITY)
    <span class="kw">private</span> <span class="type">Long</span> idChambre;

    <span class="kw">private</span> <span class="type">Long</span> numeroChambre;

    <span class="ann">@Enumerated</span>(EnumType.STRING)
    <span class="kw">private</span> <span class="type">TypeChambre</span> typeC;

    <span class="ann">@ManyToOne</span>
    <span class="ann">@JoinColumn</span>(name = <span class="str">"id_bloc"</span>)
    <span class="kw">private</span> <span class="type">Bloc</span> bloc;

    <span class="ann">@OneToMany</span>(cascade = CascadeType.ALL)
    <span class="ann">@JoinColumn</span>(name = <span class="str">"id_chambre"</span>)
    <span class="ann">@Builder.Default</span>
    <span class="kw">private</span> <span class="type">Set</span>&lt;<span class="type">Reservation</span>&gt; reservations = <span class="kw">new</span> <span class="type">HashSet</span>&lt;&gt;();
}</pre>
</div>

<h2>3.4 Entit&eacute;s Etudiant &amp; Reservation</h2>
<p>
  Les entit&eacute;s <code>Etudiant</code> et <code>Reservation</code> incarnent le volet dynamique d'attribution des logements.
  Notons deux sp&eacute;cificit&eacute;s majeures :
</p>
<ol>
  <li><strong>Gestion personnalis&eacute;e de la cl&eacute; primaire de Reservation :</strong> Contrairement aux autres entit&eacute;s b&eacute;n&eacute;ficiant d'une cl&eacute; technique <code>Long</code> auto-incr&eacute;ment&eacute;e, <code>Reservation</code> utilise une cl&eacute; m&eacute;tier alphanum&eacute;rique <code>String</code> (ex: <code>"201-BlocB-2025"</code>) affect&eacute;e manuellement lors de la cr&eacute;ation par la logique applicative. Par cons&eacute;quent, aucune annotation <code>@GeneratedValue</code> n'est d&eacute;clar&eacute;e.</li>
  <li><strong>Formatage des dates JSON :</strong> L'attribut <code>dateNaissance</code> de l'&eacute;tudiant est annot&eacute; avec <code>@JsonFormat(pattern = "yyyy-MM-dd")</code>, assurant une d&eacute;s&eacute;rialisation sans ambigu&iuml;t&eacute; lors de la r&eacute;ception de payloads REST.</li>
</ol>

<div class="code-container">
  <div class="code-header">
    <span class="code-filename">tn/esprit/gestionfoyer/entity/Etudiant.java</span>
    <span class="code-badge">Entity JPA</span>
  </div>
  <pre><span class="kw">package</span> tn.esprit.gestionfoyer.entity;

<span class="kw">import</span> com.fasterxml.jackson.annotation.JsonFormat;
<span class="kw">import</span> com.fasterxml.jackson.annotation.JsonIgnore;
<span class="kw">import</span> jakarta.persistence.*;
<span class="kw">import</span> lombok.*;
<span class="kw">import</span> java.io.Serializable;
<span class="kw">import</span> java.time.LocalDate;
<span class="kw">import</span> java.util.HashSet;
<span class="kw">import</span> java.util.Set;

<span class="ann">@Entity</span>
<span class="ann">@Getter</span>
<span class="ann">@Setter</span>
<span class="ann">@NoArgsConstructor</span>
<span class="ann">@AllArgsConstructor</span>
<span class="ann">@Builder</span>
<span class="ann">@ToString</span>(exclude = <span class="str">"reservations"</span>)
<span class="kw">public class</span> <span class="type">Etudiant</span> <span class="kw">implements</span> <span class="type">Serializable</span> {

    <span class="ann">@Id</span>
    <span class="ann">@GeneratedValue</span>(strategy = GenerationType.IDENTITY)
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
    <span class="kw">private</span> <span class="type">Set</span>&lt;<span class="type">Reservation</span>&gt; reservations = <span class="kw">new</span> <span class="type">HashSet</span>&lt;&gt;();
}</pre>
</div>

<div class="code-container">
  <div class="code-header">
    <span class="code-filename">tn/esprit/gestionfoyer/entity/Reservation.java</span>
    <span class="code-badge">Entity JPA</span>
  </div>
  <pre><span class="kw">package</span> tn.esprit.gestionfoyer.entity;

<span class="kw">import</span> jakarta.persistence.*;
<span class="kw">import</span> lombok.*;
<span class="kw">import</span> java.io.Serializable;
<span class="kw">import</span> java.time.LocalDate;
<span class="kw">import</span> java.util.HashSet;
<span class="kw">import</span> java.util.Set;

<span class="ann">@Entity</span>
<span class="ann">@Getter</span>
<span class="ann">@Setter</span>
<span class="ann">@NoArgsConstructor</span>
<span class="ann">@AllArgsConstructor</span>
<span class="ann">@Builder</span>
<span class="ann">@ToString</span>(exclude = <span class="str">"etudiants"</span>)
<span class="kw">public class</span> <span class="type">Reservation</span> <span class="kw">implements</span> <span class="type">Serializable</span> {

    <span class="ann">@Id</span>
    <span class="kw">private</span> <span class="type">String</span> idReservation;

    <span class="kw">private</span> <span class="type">LocalDate</span> anneeUniversitaire;
    <span class="kw">private</span> <span class="type">Boolean</span> estValide;

    <span class="ann">@ManyToMany</span>(cascade = CascadeType.ALL)
    <span class="ann">@JoinTable</span>(
            name = <span class="str">"reservation_etudiant"</span>,
            joinColumns = <span class="ann">@JoinColumn</span>(name = <span class="str">"reservation_id"</span>),
            inverseJoinColumns = <span class="ann">@JoinColumn</span>(name = <span class="str">"etudiant_id"</span>)
    )
    <span class="ann">@Builder.Default</span>
    <span class="kw">private</span> <span class="type">Set</span>&lt;<span class="type">Etudiant</span>&gt; etudiants = <span class="kw">new</span> <span class="type">HashSet</span>&lt;&gt;();
}</pre>
</div>

<!-- ================= SECTION 4 ================= -->
<div class="page-break"></div>
<h1><span class="h1-num">4</span> Mise en &OElig;uvre Approfondie des Associations JPA</h1>

<h2>4.1 Concept de C&ocirc;t&eacute; Propri&eacute;taire (Owner) vs C&ocirc;t&eacute; Inverse (mappedBy)</h2>
<p>
  En JPA, la distinction entre c&ocirc;t&eacute; propri&eacute;taire (<strong>Relationship Owner</strong>) et c&ocirc;t&eacute; inverse (<strong>Inverse/Target Side</strong>)
  est d&eacute;terminante pour la coh&eacute;rence relationnelle :
</p>
<ul>
  <li><strong>Le c&ocirc;t&eacute; propri&eacute;taire :</strong> Est la seule entit&eacute; responsable de la mise &agrave; jour de la cl&eacute; &eacute;trang&egrave;re en base de donn&eacute;es. Il utilise l'annotation <code>@JoinColumn</code> (ou <code>@JoinTable</code>) et ne comporte jamais d'attribut <code>mappedBy</code>.</li>
  <li><strong>Le c&ocirc;t&eacute; inverse :</strong> Est une vue navigable en lecture seule de l'association. Il contient imp&eacute;rativement l'attribut <code>mappedBy</code> qui r&eacute;f&eacute;rence le nom exact du champ Java dans l'entit&eacute; propri&eacute;taire.</li>
</ul>

<div class="callout callout-warning">
  <div class="callout-title">&Delta; R&egrave;gle d'or de Persistance en JPA</div>
  Toute modification d'association r&eacute;alis&eacute;e uniquement sur le c&ocirc;t&eacute; inverse (qui poss&egrave;de <code>mappedBy</code>) sans synchroniser
  le c&ocirc;t&eacute; propri&eacute;taire n'engendrera aucun ordre SQL d'insertion ou de mise &agrave; jour de cl&eacute; &eacute;trang&egrave;re. Il est donc imp&eacute;ratif
  d'alimenter les deux c&ocirc;t&eacute;s en m&eacute;moire pour maintenir la synchronisation du mod&egrave;le objet avec le SGBD.
</div>

<h2>4.2 Association One-to-One : Universite &harr; Foyer</h2>
<p>
  Cette association mod&eacute;lise le lien exclusif entre une institution universitaire et son foyer d'h&eacute;bergement.
  La relation est <strong>bidirectionnelle</strong>.
</p>
<div class="grid-2">
  <div class="card-summary">
    <h4>C&ocirc;t&eacute; Propri&eacute;taire : Universite</h4>
    <p>D&eacute;finit la cl&eacute; &eacute;trang&egrave;re physique dans la table <code>universite</code> :</p>
    <code>@OneToOne(cascade = CascadeType.ALL)<br>@JoinColumn(name = "id_foyer")<br>private Foyer foyer;</code>
  </div>
  <div class="card-summary">
    <h4>C&ocirc;t&eacute; Inverse : Foyer</h4>
    <p>Navigue vers l'universit&eacute; sans dupliquer la colonne en base :</p>
    <code>@OneToOne(mappedBy = "foyer")<br>private Universite universite;</code>
  </div>
</div>
<p style="margin-top:10px;">
  <strong>Cons&eacute;quence physique :</strong> La table <code>universite</code> contient une colonne <code>id_foyer BIGINT UNIQUE REFERENCES foyer(id_foyer)</code>.
  La table <code>foyer</code> ne contient aucune r&eacute;f&eacute;rence directe &agrave; l'universit&eacute;, respectant les r&egrave;gles normales d'int&eacute;grit&eacute; relationnelle.
</p>

<h2>4.3 Association One-to-Many / Many-to-One : Foyer &harr; Bloc</h2>
<p>
  Un foyer regroupe un ensemble de blocs (relation 1 &agrave; N). La relation est rendue <strong>bidirectionnelle</strong> pour permettre
  &agrave; la fois de conna&icirc;tre les blocs d'un foyer et d'acc&eacute;der au foyer parent depuis un bloc :
</p>
<ul>
  <li><strong>C&ocirc;t&eacute; <code>Bloc</code> (ManyToOne - Propri&eacute;taire) :</strong>
    <br><code>@ManyToOne @JoinColumn(name = "id_foyer") private Foyer foyer;</code>
    <br>Chaque enregistrement de bloc d&eacute;tient la cl&eacute; &eacute;trang&egrave;re <code>id_foyer</code>.
  </li>
  <li><strong>C&ocirc;t&eacute; <code>Foyer</code> (OneToMany - Inverse) :</strong>
    <br><code>@OneToMany(mappedBy = "foyer", cascade = CascadeType.ALL) private Set&lt;Bloc&gt; blocs = new HashSet&lt;&gt;();</code>
    <br>L'attribut <code>mappedBy = "foyer"</code> garantit qu'aucune table de jointure superflue ne sera cr&eacute;&eacute;e par Hibernate.
  </li>
</ul>

<h2>4.4 Association One-to-Many / Many-to-One : Bloc &harr; Chambre</h2>
<p>
  Sur le m&ecirc;me sch&eacute;ma architectural que la relation pr&eacute;c&eacute;dente, un bloc contient plusieurs chambres :
</p>
<ul>
  <li>Dans <code>Chambre</code> : D&eacute;claration de <code>@ManyToOne @JoinColumn(name = "id_bloc") private Bloc bloc;</code>.</li>
  <li>Dans <code>Bloc</code> : D&eacute;claration de <code>@OneToMany(mappedBy = "bloc", cascade = CascadeType.ALL) private Set&lt;Chambre&gt; chambres;</code>.</li>
</ul>

<h2>4.5 Association One-to-Many Unidirectionnelle : Chambre &rarr; Reservation</h2>
<p>
  Cette association pr&eacute;sente une particularit&eacute; architecturale essentielle : elle est <strong>unidirectionnelle</strong> depuis <code>Chambre</code> vers <code>Reservation</code>.
  L'entit&eacute; <code>Reservation</code> ignore totalement &agrave; quelle chambre elle est rattach&eacute;e au niveau de ses attributs Java.
</p>
<div class="code-container">
  <div class="code-header">
    <span class="code-filename">Dans Chambre.java (Extrait)</span>
    <span class="code-badge">JPA JoinColumn</span>
  </div>
  <pre><span class="ann">@OneToMany</span>(cascade = CascadeType.ALL)
<span class="ann">@JoinColumn</span>(name = <span class="str">"id_chambre"</span>)
<span class="ann">@Builder.Default</span>
<span class="kw">private</span> <span class="type">Set</span>&lt;<span class="type">Reservation</span>&gt; reservations = <span class="kw">new</span> <span class="type">HashSet</span>&lt;&gt;();</pre>
</div>
<div class="callout callout-info">
  <div class="callout-title">R&ocirc;le de @JoinColumn dans une relation unidirectionnelle</div>
  En standard JPA, lorsqu'une association <code>@OneToMany</code> est unidirectionnelle sans <code>@JoinColumn</code>,
  le fournisseur Hibernate suppose l'existence d'une <strong>table de jointure interm&eacute;diaire</strong> (nomm&eacute;e <code>chambre_reservations</code>).
  L'ajout explicite de <code>@JoinColumn(name = "id_chambre")</code> force Hibernate &agrave; cr&eacute;er directement la colonne de cl&eacute; &eacute;trang&egrave;re
  <code>id_chambre</code> dans la table cible <code>reservation</code>, &eacute;liminant ainsi les jointures inutiles et optimisant les performances.
</div>

<h2>4.6 Association Many-to-Many : Reservation &harr; Etudiant (@JoinTable)</h2>
<p>
  Une r&eacute;servation peut concerner plusieurs &eacute;tudiants (notamment dans le cas de chambres doubles ou triples partag&eacute;es),
  et un &eacute;tudiant peut figurer dans l'historique de plusieurs r&eacute;servations au fil de ses ann&eacute;es universitaires.
  Cette association <strong>Many-to-Many bidirectionnelle</strong> n&eacute;cessite une table de jointure mat&eacute;rialis&eacute;e :
</p>

<div class="code-container">
  <div class="code-header">
    <span class="code-filename">Dans Reservation.java (Propri&eacute;taire de l'association)</span>
    <span class="code-badge">@JoinTable</span>
  </div>
  <pre><span class="ann">@ManyToMany</span>(cascade = CascadeType.ALL)
<span class="ann">@JoinTable</span>(
        name = <span class="str">"reservation_etudiant"</span>,
        joinColumns = <span class="ann">@JoinColumn</span>(name = <span class="str">"reservation_id"</span>),
        inverseJoinColumns = <span class="ann">@JoinColumn</span>(name = <span class="str">"etudiant_id"</span>)
)
<span class="ann">@Builder.Default</span>
<span class="kw">private</span> <span class="type">Set</span>&lt;<span class="type">Etudiant</span>&gt; etudiants = <span class="kw">new</span> <span class="type">HashSet</span>&lt;&gt;();</pre>
</div>

<div class="code-container">
  <div class="code-header">
    <span class="code-filename">Dans Etudiant.java (C&ocirc;t&eacute; inverse de l'association)</span>
    <span class="code-badge">mappedBy</span>
  </div>
  <pre><span class="ann">@JsonIgnore</span>
<span class="ann">@ManyToMany</span>(mappedBy = <span class="str">"etudiants"</span>, cascade = CascadeType.ALL)
<span class="ann">@Builder.Default</span>
<span class="kw">private</span> <span class="type">Set</span>&lt;<span class="type">Reservation</span>&gt; reservations = <span class="kw">new</span> <span class="type">HashSet</span>&lt;&gt;();</pre>
</div>

<h2>4.7 Gestion des Cascades (CascadeType.ALL) &amp; Cycle de Vie</h2>
<p>
  L'annotation <code>cascade = CascadeType.ALL</code> est appliqu&eacute;e strat&eacute;giquement sur les relations m&egrave;res :
</p>
<ul>
  <li><code>Universite &rarr; Foyer :</code> Lors de la suppression d'une universit&eacute; ou de sa sauvegarde, le foyer li&eacute; subit automatiquement la m&ecirc;me op&eacute;ration.</li>
  <li><code>Foyer &rarr; Bloc &amp; Bloc &rarr; Chambre :</code> Garantit qu'un foyer cr&eacute;&eacute; avec ses blocs et ses chambres est persist&eacute; en cascade en un seul appel <code>repository.save(foyer)</code> sans n&eacute;cessiter de sauvegardes pr&eacute;alables bloc par bloc.</li>
  <li><code>Chambre &rarr; Reservation :</code> La suppression d'une chambre entra&icirc;ne la suppression en cascade de ses r&eacute;servations orphelines.</li>
</ul>

<!-- ================= SECTION 5 ================= -->
<div class="page-break"></div>
<h1><span class="h1-num">5</span> Probl&eacute;matiques Avanc&eacute;es &amp; Bonnes Pratiques de Persistance</h1>

<h2>5.1 Pr&eacute;vention des Boucles Infinies (StackOverflowError) &amp; @JsonIgnore</h2>
<p>
  Lorsqu'une association bidirectionnelle est mise en place (ex: <code>Foyer &harr; Bloc</code>), la s&eacute;rialisation JSON effectu&eacute;e
  par la biblioth&egrave;que Jackson lors d'un appel d'API REST tente de s&eacute;rialiser <code>Foyer</code>, qui s&eacute;rialise sa liste de <code>Bloc</code>,
  qui &agrave; leur tour tentent de s&eacute;rialiser leur parent <code>Foyer</code>. Cette r&eacute;cursion infinie conduit instantan&eacute;ment &agrave; une exception fatale :
  <code>java.lang.StackOverflowError</code>.
</p>
<p>
  Pour neutraliser ce ph&eacute;nom&egrave;ne tout en pr&eacute;servant la navigabilit&eacute; Java, l'annotation <code>@JsonIgnore</code> a &eacute;t&eacute; positionn&eacute;e
  sur les collections filles inverses :
</p>
<ul>
  <li><code>Bloc.chambres :</code> &Eacute;vite le rappel cyclique vers <code>Chambre</code>.</li>
  <li><code>Foyer.blocs :</code> &Eacute;vite le rappel cyclique vers <code>Bloc</code>.</li>
  <li><code>Etudiant.reservations :</code> &Eacute;vite le rappel cyclique vers <code>Reservation</code>.</li>
</ul>

<h2>5.2 Exclusion des Associations dans Lombok @ToString</h2>
<p>
  De mani&egrave;re analogue &agrave; Jackson, la m&eacute;thode <code>toString()</code> g&eacute;n&eacute;r&eacute;e automatiquement par Lombok inspecte l'ensemble des attributs.
  Dans un graphe d'objets bidirectionnel, l'appel de <code>System.out.println(foyer)</code> ou la journalisation SLF4J d&eacute;clenche
  une boucle infinie d'appels mutuels de <code>toString()</code>.
</p>
<p>
  La solution rigoureuse mise en &oelig;uvre dans le projet consiste &agrave; utiliser explicitement la clause <code>exclude</code> :
</p>
<div class="code-container">
  <div class="code-header"><span class="code-filename">Exemples d'exclusions Lombok appliqu&eacute;es</span><span class="code-badge">Lombok Config</span></div>
  <pre><span class="ann">@ToString</span>(exclude = {<span class="str">"universite"</span>, <span class="str">"blocs"</span>})     <span class="com">// Dans Foyer.java</span>
<span class="ann">@ToString</span>(exclude = {<span class="str">"foyer"</span>, <span class="str">"chambres"</span>})       <span class="com">// Dans Bloc.java</span>
<span class="ann">@ToString</span>(exclude = {<span class="str">"bloc"</span>, <span class="str">"reservations"</span>})   <span class="com">// Dans Chambre.java</span>
<span class="ann">@ToString</span>(exclude = <span class="str">"etudiants"</span>)                 <span class="com">// Dans Reservation.java</span>
<span class="ann">@ToString</span>(exclude = <span class="str">"reservations"</span>)              <span class="com">// Dans Etudiant.java</span></pre>
</div>

<h2>5.3 Initialisation S&eacute;curis&eacute;e des Collections avec @Builder.Default</h2>
<p>
  Lorsque le pattern Lombok <code>@Builder</code> est utilis&eacute; sur une entit&eacute; comportant une collection pr&eacute;-initialis&eacute;e
  (<code>private Set&lt;Bloc&gt; blocs = new HashSet&lt;&gt;();</code>), le builder &eacute;crase par d&eacute;faut cette initialisation par <code>null</code>
  si la collection n'est pas explicitement fournie lors de la construction. Cela provoque ensuite des <code>NullPointerException</code>
  sournoises lors des appels &agrave; <code>foyer.getBlocs().add(bloc)</code>.
</p>
<p>
  L'application syst&eacute;matique de <code>@Builder.Default</code> sur chaque ensemble garantit que le conteneur <code>HashSet</code>
  est instanci&eacute; dans tous les cas de figure.
</p>

<!-- ================= SECTION 6 ================= -->
<div class="page-break"></div>
<h1><span class="h1-num">6</span> Configuration de la Persistance &amp; Sch&eacute;ma Relationnel G&eacute;n&eacute;r&eacute;</h1>

<h2>6.1 Configuration PostgreSQL (application.properties)</h2>
<p>
  La communication entre Hibernate et l'instance PostgreSQL est orchestr&eacute;e par le fichier <code>src/main/resources/application.properties</code> :
</p>

<div class="code-container">
  <div class="code-header"><span class="code-filename">application.properties</span><span class="code-badge">Properties</span></div>
  <pre><span class="com"># Configuration Serveur</span>
server.port=8082

<span class="com"># Connexion PostgreSQL JDBC</span>
spring.datasource.url=jdbc:postgresql://localhost:5432/gestion_foyer
spring.datasource.username=postgres
spring.datasource.password=94124764a
spring.datasource.driver-class-name=org.postgresql.Driver

<span class="com"># Param&eacute;trage Hibernate &amp; G&eacute;n&eacute;ration DDL</span>
spring.jpa.hibernate.ddl-auto=update
spring.jpa.show-sql=true
spring.jpa.properties.hibernate.format_sql=true
spring.jpa.open-in-view=true</pre>
</div>

<p>
  L'option <code>spring.jpa.hibernate.ddl-auto=update</code> compare le sch&eacute;ma des entit&eacute;s Java avec la base de donn&eacute;es PostgreSQL
  au d&eacute;marrage et applique automatiquement les ordres DDL (<code>CREATE TABLE</code>, <code>ALTER TABLE ADD CONSTRAINT</code>) sans d&eacute;truire les donn&eacute;es pr&eacute;existantes.
</p>

<h2>6.2 DDL Hibernate &amp; Sch&eacute;ma Relationnel PostgreSQL</h2>
<p>
  Au lancement de l'application, Hibernate g&eacute;n&egrave;re et ex&eacute;cute automatiquement les requ&ecirc;tes DDL suivantes sur la base <code>gestion_foyer</code> :
</p>

<div class="code-container">
  <div class="code-header"><span class="code-filename">Ordres SQL DDL g&eacute;n&eacute;r&eacute;s par Hibernate 6 (Extrait console)</span><span class="code-badge">SQL DDL</span></div>
  <pre><span class="kw">CREATE TABLE</span> foyer (
    id_foyer <span class="type">BIGSERIAL PRIMARY KEY</span>,
    capacite_foyer <span class="type">BIGINT</span>,
    nom_foyer <span class="type">VARCHAR(255)</span>
);

<span class="kw">CREATE TABLE</span> universite (
    id_universite <span class="type">BIGSERIAL PRIMARY KEY</span>,
    adresse <span class="type">VARCHAR(255)</span>,
    nom_universite <span class="type">VARCHAR(255)</span>,
    id_foyer <span class="type">BIGINT UNIQUE</span>,
    <span class="kw">CONSTRAINT</span> fk_universite_foyer <span class="kw">FOREIGN KEY</span> (id_foyer) <span class="kw">REFERENCES</span> foyer(id_foyer)
);

<span class="kw">CREATE TABLE</span> bloc (
    id_bloc <span class="type">BIGSERIAL PRIMARY KEY</span>,
    capacite_bloc <span class="type">BIGINT</span>,
    nom_bloc <span class="type">VARCHAR(255)</span>,
    id_foyer <span class="type">BIGINT</span>,
    <span class="kw">CONSTRAINT</span> fk_bloc_foyer <span class="kw">FOREIGN KEY</span> (id_foyer) <span class="kw">REFERENCES</span> foyer(id_foyer)
);

<span class="kw">CREATE TABLE</span> chambre (
    id_chambre <span class="type">BIGSERIAL PRIMARY KEY</span>,
    numero_chambre <span class="type">BIGINT</span>,
    typec <span class="type">VARCHAR(255)</span>,
    id_bloc <span class="type">BIGINT</span>,
    <span class="kw">CONSTRAINT</span> fk_chambre_bloc <span class="kw">FOREIGN KEY</span> (id_bloc) <span class="kw">REFERENCES</span> bloc(id_bloc)
);

<span class="kw">CREATE TABLE</span> reservation (
    id_reservation <span class="type">VARCHAR(255) PRIMARY KEY</span>,
    annee_universitaire <span class="type">DATE</span>,
    est_valide <span class="type">BOOLEAN</span>,
    id_chambre <span class="type">BIGINT</span>,
    <span class="kw">CONSTRAINT</span> fk_reservation_chambre <span class="kw">FOREIGN KEY</span> (id_chambre) <span class="kw">REFERENCES</span> chambre(id_chambre)
);

<span class="kw">CREATE TABLE</span> etudiant (
    id_etudiant <span class="type">BIGSERIAL PRIMARY KEY</span>,
    cin <span class="type">BIGINT</span>,
    date_naissance <span class="type">DATE</span>,
    ecole <span class="type">VARCHAR(255)</span>,
    nom_et <span class="type">VARCHAR(255)</span>,
    prenom_et <span class="type">VARCHAR(255)</span>
);

<span class="kw">CREATE TABLE</span> reservation_etudiant (
    reservation_id <span class="type">VARCHAR(255) NOT NULL</span>,
    etudiant_id <span class="type">BIGINT NOT NULL</span>,
    <span class="kw">PRIMARY KEY</span> (reservation_id, etudiant_id),
    <span class="kw">CONSTRAINT</span> fk_res_etud_reservation <span class="kw">FOREIGN KEY</span> (reservation_id) <span class="kw">REFERENCES</span> reservation(id_reservation),
    <span class="kw">CONSTRAINT</span> fk_res_etud_etudiant <span class="kw">FOREIGN KEY</span> (etudiant_id) <span class="kw">REFERENCES</span> etudiant(id_etudiant)
);</pre>
</div>

<!-- ================= SECTION 7 ================= -->
<h1><span class="h1-num">7</span> Conclusion &amp; Bilan de l'Atelier</h1>
<p>
  Ce premier volet a permis d'&eacute;tablir une base solide, p&eacute;renne et normalis&eacute;e pour l'application <strong>Gestion Foyer</strong>.
  Gr&acirc;ce &agrave; la puissance de Spring Data JPA et Hibernate 6 :
</p>
<ul>
  <li>L'ensemble des concepts m&eacute;tier a &eacute;t&eacute; fid&egrave;lement transcrit en entit&eacute;s persistantes respectant les contraintes relationnelles.</li>
  <li>Les relations (1-1, 1-N, N-N) ont &eacute;t&eacute; mapp&eacute;es en ma&icirc;trisant rigoureusement la dualit&eacute; propri&eacute;taire/inverse, &eacute;liminant les tables de jointure superflues.</li>
  <li>Les &eacute;cueils classiques d'autor&eacute;f&eacute;rence et de saturation de la m&eacute;moire (<code>StackOverflowError</code>) ont &eacute;t&eacute; anticip&eacute;s et r&eacute;solus de mani&egrave;re professionnelle via <code>@JsonIgnore</code> et <code>@ToString(exclude = ...)</code>.</li>
  <li>Le sch&eacute;ma de base de donn&eacute;es relationnelle PostgreSQL g&eacute;n&eacute;r&eacute; refl&egrave;te avec exactitude l'int&eacute;grit&eacute; r&eacute;f&eacute;rentielle attendue d'un syst&egrave;me d'information de niveau entreprise.</li>
</ul>
<p>
  Cette fondation de donn&eacute;es pr&eacute;pare de fa&ccedil;on id&eacute;ale la mise en &oelig;uvre de la logique transactionnelle (Repositories &amp; Services)
  et de la couche d'exposition des services web RESTful, objet du second compte rendu.
</p>

</body>
</html>
"""

def generate_pdf():
    html_path = "d:/gestionfoyer/reports/cr1_entites_associations.html"
    pdf_path = "d:/gestionfoyer/Compte_Rendu_1_Spring_Data_JPA_Entites_Associations.pdf"

    with open(html_path, "w", encoding="utf-8") as f:
        f.write(HTML_CR1)
    print(f"HTML written to {html_path}")

    edge_bin = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
    cmd = [
        edge_bin,
        "--headless",
        "--disable-gpu",
        "--no-pdf-header-footer",
        f"--print-to-pdf={pdf_path}",
        f"file:///{os.path.abspath(html_path).replace(os.sep, '/')}"
    ]

    print("Running Edge headless print-to-pdf...")
    res = subprocess.run(cmd, capture_output=True, text=True)
    if os.path.exists(pdf_path):
        size_kb = os.path.getsize(pdf_path) / 1024
        doc = pymupdf.open(pdf_path)
        page_count = len(doc)
        doc.close()
        print(f"SUCCESS: Generated {pdf_path}")
        print(f"Size: {size_kb:.2f} KB | Pages: {page_count}")
    else:
        print(f"ERROR: PDF not found. Edge returncode: {res.returncode}")
        print(res.stderr)

if __name__ == "__main__":
    generate_pdf()
