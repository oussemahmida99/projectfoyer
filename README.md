# 🏢 Gestion Foyer Universitaire - Spring Boot 3.4.3

> **Compte Rendu : Développement des couches Service et Controller avec Spring Boot & Validation Postman**  
> **Établissement :** ESPRIM (École Supérieure Privée d'Ingénieurs de Monastir) - Honoris United Universities  
> **Classe :** 4CC1 (4ème année Génie Informatique) &bull; **Année Universitaire :** 2026 - 2027  
> **Auteur :** Oussema Hmida

---

## 📋 Table des Matières
1. [Présentation du Projet](#-présentation-du-projet)
2. [Architecture Applicative (3-Tiers)](#-architecture-applicative-3-tiers)
3. [Entités et Modèle de Données](#-entités-et-modèle-de-données)
4. [Couche Métier (Service)](#-couche-métier-service)
5. [Couche Web REST (Controller)](#-couche-web-rest-controller)
6. [Inventaire des Endpoints REST](#-inventaire-des-endpoints-rest)
7. [Validation et Tests avec Postman](#-validation-et-tests-avec-postman)
8. [Documentation Swagger UI (OpenAPI)](#-documentation-swagger-ui-openapi)
9. [Instructions d'Installation et Exécution](#-instructions-dinstallation-et-exécution)
10. [Livrables Déposés](#-livrables-déposés)

---

## 🎯 Présentation du Projet
Ce projet constitue l'aboutissement de l'architecture logicielle de l'application **GestionDesFoyers**.  
À partir du socle de persistance développé précédemment (Entités JPA et Repositories Spring Data JPA), les couches **Service (logique métier)** et **Controller (API RESTful)** ont été intégralement implémentées en respectant les principes d'organisation en couches, l'injection de dépendances par constructeur, et la gestion transactionnelle.

---

## 🏗️ Architecture Applicative (3-Tiers)

```
[ Client HTTP / Postman / Swagger UI ]
                 │
                 ▼ (JSON / HTTP)
┌──────────────────────────────────────────────┐
│  Couche Contrôleur (Spring Web REST)         │
│  - BlocRestController                        │
│  - ChambreRestController                     │
│  - EtudiantRestController                    │
│  - FoyerRestController                       │
│  - ReservationRestController                 │
│  - UniversiteRestController                  │
└──────────────────────┬───────────────────────┘
                       │ (Appel Méthodes Java)
                       ▼
┌──────────────────────────────────────────────┐
│  Couche Service (Logique Métier)             │
│  - IBlocService / BlocServiceImpl            │
│  - IChambreService / ChambreServiceImpl      │
│  - IEtudiantService / EtudiantServiceImpl    │
│  - IFoyerService / FoyerServiceImpl          │
│  - IReservationService / ReservationService  │
│  - IUniversiteService / UniversiteService    │
└──────────────────────┬───────────────────────┘
                       │ (Spring Data JPA)
                       ▼
┌──────────────────────────────────────────────┐
│  Couche Accès Données (Repository)           │
│  - BlocRepository, ChambreRepository         │
│  - EtudiantRepository, FoyerRepository       │
│  - ReservationRepository, UniversiteRepo     │
└──────────────────────┬───────────────────────┘
                       │ (JDBC / Hibernate ORM)
                       ▼
┌──────────────────────────────────────────────┐
│  Base de Données Relationnelle               │
│  (PostgreSQL / H2 Database en mode Postgres) │
└──────────────────────────────────────────────┘
```

---

## 📦 Entités et Modèle de Données
Le modèle comporte 6 entités relationnelles interconnectées :
1. **`Bloc`** : `idBloc`, `nomBloc`, `capaciteBloc`, `foyer` (`@ManyToOne`), `chambres` (`@OneToMany`).
2. **`Chambre`** : `idChambre`, `numeroChambre`, `typeC` (`SIMPLE`, `DOUBLE`, `TRIPLE`), `bloc` (`@ManyToOne`), `reservations` (`@OneToMany`).
3. **`Etudiant`** : `idEtudiant`, `nomEt`, `prenomEt`, `cin`, `ecole`, `dateNaissance`, `reservations` (`@ManyToMany`).
4. **`Foyer`** : `idFoyer`, `nomFoyer`, `capaciteFoyer`, `universite` (`@OneToOne`), `blocs` (`@OneToMany`).
5. **`Reservation`** : `idReservation` (clé métier format `numChambre-nomBloc-annee`), `anneeUniversitaire`, `estValide`, `etudiants` (`@ManyToMany`).
6. **`Universite`** : `idUniversite`, `nomUniversite`, `adresse`, `foyer` (`@OneToOne`).

---

## ⚙️ Couche Métier (Service)
Chaque service est composé d'une interface et d'une classe d'implémentation annotée `@Service` :
- **Injection par constructeur** garantie par `@RequiredArgsConstructor` de Lombok.
- **Gestion transactionnelle** via `@Transactional` sur les opérations modifiant des relations et clés étrangères.
- **Méthodes métier avancées** :
  - `affecterChambresABloc(List<Long> numChambre, String nomBloc)` : Affecte une liste de chambres à un bloc identifié par son nom.
  - `ajouterFoyerEtAffecterAUniversite(Foyer foyer, Long idUniversite)` : Crée le foyer et le relie immédiatement à l'université.
  - `affecterFoyerAUniversite(Long idFoyer, String nomUniversite)` / `desaffecterFoyerAUniversite(Long idUniversite)` : Gère dynamiquement l'association 1-to-1.
  - `ajouterReservation(Long idChambre, Long cinEtudiant)` : Crée une réservation valide avec horodatage et assignation de l'étudiant.
  - `annulerReservation(Long cinEtudiant)` : Annule la réservation et désactive sa validité de façon logique.
  - `getChambresParNomBloc(String nomBloc)` / `getChambresParType(TypeChambre type)` : Requêtes JPQL et dérivées.

---

## 🌐 Couche Web REST (Controller)
Les contrôleurs annotés `@RestController` exposent les endpoints avec :
- Documentation OpenAPI via `@Tag` et `@Operation`.
- Mappage des requêtes avec `@GetMapping`, `@PostMapping`, `@PutMapping`, `@DeleteMapping`.
- Extraction des paramètres avec `@PathVariable` et du payload JSON avec `@RequestBody`.
- Support CORS étendu via `CorsConfig` pour l'intégration frontend (Angular / React).

---

## 📑 Inventaire des Endpoints REST

| Module | Méthode HTTP | URL Endpoint | Description |
|---|---|---|---|
| **Foyer** | `POST` | `/foyer/add` | Créer un nouveau foyer |
| **Foyer** | `GET` | `/foyer/all` | Récupérer tous les foyers |
| **Foyer** | `GET` | `/foyer/{id}` | Récupérer un foyer par son identifiant |
| **Foyer** | `PUT` | `/foyer/update` | Mettre à jour les données d'un foyer |
| **Foyer** | `POST` | `/foyer/ajouter-et-affecter/{idUniversite}` | Ajouter un foyer et l'affecter à une université |
| **Foyer** | `DELETE` | `/foyer/delete/{id}` | Supprimer un foyer |
| **Universite** | `POST` | `/universite/add` | Ajouter une nouvelle université |
| **Universite** | `GET` | `/universite/all` | Consulter toutes les universités |
| **Universite** | `GET` | `/universite/{id}` | Obtenir une université par ID |
| **Universite** | `PUT` | `/universite/update` | Mettre à jour une université |
| **Universite** | `PUT` | `/universite/affecter-foyer/{idFoyer}/{nomUniversite}` | Affecter un foyer à une université |
| **Universite** | `PUT` | `/universite/desaffecter-foyer/{idUniversite}` | Désaffecter le foyer d'une université |
| **Bloc** | `POST` | `/bloc/add` | Ajouter un bloc |
| **Bloc** | `GET` | `/bloc/all` | Liste de tous les blocs |
| **Bloc** | `GET` | `/bloc/{id}` | Détail d'un bloc par ID |
| **Bloc** | `PUT` | `/bloc/update` | Mettre à jour un bloc |
| **Bloc** | `PUT` | `/bloc/affecter-chambres/{nomBloc}` | Affecter une liste de numéros de chambres à un bloc |
| **Bloc** | `DELETE` | `/bloc/delete/{id}` | Supprimer un bloc par ID |
| **Chambre** | `POST` | `/chambre/add` | Ajouter une chambre |
| **Chambre** | `GET` | `/chambre/all` | Lister toutes les chambres |
| **Chambre** | `GET` | `/chambre/{id}` | Consulter une chambre par ID |
| **Chambre** | `PUT` | `/chambre/update` | Mettre à jour une chambre |
| **Chambre** | `DELETE` | `/chambre/delete/{id}` | Supprimer une chambre par ID |
| **Chambre** | `GET` | `/chambre/par-bloc/{nomBloc}` | Chambres par nom de bloc (requête JPQL) |
| **Chambre** | `GET` | `/chambre/par-type/{type}` | Chambres filtrées par type (SIMPLE, DOUBLE, TRIPLE) |
| **Etudiant** | `POST` | `/etudiant/add` | Inscrire un étudiant |
| **Etudiant** | `POST` | `/etudiant/add-all` | Inscrire une liste d'étudiants en lot |
| **Etudiant** | `GET` | `/etudiant/all` | Consulter tous les étudiants |
| **Etudiant** | `GET` | `/etudiant/{id}` | Consulter un étudiant par ID |
| **Etudiant** | `PUT` | `/etudiant/update` | Mettre à jour un étudiant |
| **Etudiant** | `DELETE` | `/etudiant/delete/{id}` | Supprimer un étudiant |
| **Reservation** | `POST` | `/reservation/ajouter/{idChambre}/{cinEtudiant}` | Créer et enregistrer une réservation |
| **Reservation** | `GET` | `/reservation/all` | Lister toutes les réservations |
| **Reservation** | `GET` | `/reservation/{id}` | Détail d'une réservation |
| **Reservation** | `PUT` | `/reservation/update` | Mettre à jour une réservation |
| **Reservation** | `DELETE` | `/reservation/annuler/{cinEtudiant}` | Annuler une réservation par CIN étudiant |

---

## 🧪 Validation et Tests avec Postman
Le projet inclut une collection Postman complète et un fichier d'environnement prêt à l'emploi :
- **Fichier Collection :** [`Gestion_Foyer.postman_collection.json`](./Gestion_Foyer.postman_collection.json)
- **Fichier Environnement :** [`Gestion_Foyer.postman_environment.json`](./Gestion_Foyer.postman_environment.json)

### Résultats de la Campagne de Tests (100% Succès - 16/16)
Les 16 tests de validation ont tous retourné **`200 OK`** avec des payloads JSON valides :
- `Test 01` : `POST /foyer/add` &rarr; `200 OK`
- `Test 02` : `GET /foyer/all` &rarr; `200 OK`
- `Test 03` : `POST /universite/add` &rarr; `200 OK`
- `Test 04` : `PUT /universite/affecter-foyer/1/ESPRIM` &rarr; `200 OK`
- `Test 05` : `POST /foyer/ajouter-et-affecter/1` &rarr; `200 OK`
- `Test 06` : `POST /bloc/add` &rarr; `200 OK`
- `Test 07` : `POST /chambre/add` &rarr; `200 OK`
- `Test 08` : `PUT /bloc/affecter-chambres/Bloc%20A` &rarr; `200 OK`
- `Test 09` : `GET /chambre/par-bloc/Bloc%20A` &rarr; `200 OK`
- `Test 10` : `GET /chambre/par-type/DOUBLE` &rarr; `200 OK`
- `Test 11` : `POST /etudiant/add` &rarr; `200 OK`
- `Test 12` : `POST /etudiant/add-all` &rarr; `200 OK`
- `Test 13` : `GET /etudiant/all` &rarr; `200 OK`
- `Test 14` : `POST /reservation/ajouter/1/12345678` &rarr; `200 OK`
- `Test 15` : `GET /reservation/all` &rarr; `200 OK`
- `Test 16` : `DELETE /reservation/annuler/12345678` &rarr; `200 OK`

Les captures d'écran individuelles en haute définition sont stockées dans le dossier :  
📂 **[`reports/postman_screenshots/`](./reports/postman_screenshots/)**

---

## 📖 Documentation Swagger UI (OpenAPI)
L'application expose une interface interactive Swagger UI :
- **URL Swagger UI :** [http://localhost:8082/swagger-ui.html](http://localhost:8082/swagger-ui.html)
- **Spécification OpenAPI v3 (JSON) :** [http://localhost:8082/v3/api-docs](http://localhost:8082/v3/api-docs)

---

## 🚀 Instructions d'Installation et Exécution

### Prérequis
- **Java Development Kit (JDK) :** version 17 ou supérieure (`java -version`)
- **Apache Maven :** version 3.8+ (`mvn -version`)

### Compilation et Lancement
```bash
# 1. Compiler le projet
mvn clean compile

# 2. Exécuter les tests unitaires / intégration
mvn test

# 3. Lancer l'application Spring Boot
mvn spring-boot:run
```

L'application démarre par défaut sur le port **`8082`**.

### Configuration de la Base de Données
Dans `src/main/resources/application.properties` :
- Par défaut, l'application utilise **H2 Database en mode PostgreSQL** (`jdbc:h2:mem:gestion_foyer;MODE=PostgreSQL`) pour une exécution immédiate sans dépendance externe.
- Pour basculer sur un serveur **PostgreSQL physique** (port 5432), décommentez simplement le bloc PostgreSQL fourni.

---

## 📎 Livrables Déposés
1. **Code source complet et fonctionnel** : Architecture en couches Service & Controller.
2. **Compte Rendu officiel en PDF** : [`Compte_Rendu_2_Mise_en_oeuvre_Spring_Data_JPA_Spring_Web.pdf`](./Compte_Rendu_2_Mise_en_oeuvre_Spring_Data_JPA_Spring_Web.pdf) (14 pages avec logo ESPRIM, architecture détaillée et captures Postman intégrées).
3. **Collection Postman v2.1** : [`Gestion_Foyer.postman_collection.json`](./Gestion_Foyer.postman_collection.json).
4. **Captures d'écran des tests** : [`reports/postman_screenshots/`](./reports/postman_screenshots/).
5. **Dépôt GitHub** : [https://github.com/oussemahmida99/projectfoyer](https://github.com/oussemahmida99/projectfoyer)

