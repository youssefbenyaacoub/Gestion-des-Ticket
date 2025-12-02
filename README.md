# Système de Gestion de Tickets (Ticket Management System)

Ce projet est une application full-stack permettant de gérer des tickets d'assistance. Il utilise **Spring Boot** pour le backend et **Angular** pour le frontend.

## Prérequis

Assurez-vous d'avoir installé les outils suivants sur votre machine :

*   **Java JDK 17** ou supérieur
*   **Maven** (pour le backend)
*   **Node.js** et **npm** (pour le frontend)
*   **MySQL** (via XAMPP ou installation autonome)
*   **Git**

## Installation et Exécution

### 1. Configuration de la Base de Données

1.  Démarrez votre serveur MySQL (par exemple via XAMPP).
2.  L'application est configurée pour se connecter à une base de données nommée `spring_angular` sur le port `3306` avec l'utilisateur `root` et sans mot de passe.
3.  L'application créera automatiquement la base de données et les tables nécessaires au démarrage grâce à la configuration `createDatabaseIfNotExist=true` et `ddl-auto=update`.

### 2. Démarrage du Backend (Spring Boot)

1.  Ouvrez un terminal et naviguez vers le dossier du backend :
    ```bash
    cd springboot-angular8-api
    ```
2.  Lancez l'application avec Maven :
    ```bash
    mvn spring-boot:run
    ```
3.  Le serveur backend démarrera sur `http://localhost:8081`.

### 3. Démarrage du Frontend (Angular)

1.  Ouvrez un nouveau terminal et naviguez vers le dossier du frontend :
    ```bash
    cd springboot-angular8-ui
    ```
2.  Installez les dépendances (si ce n'est pas déjà fait) :
    ```bash
    npm install
    ```
3.  Lancez le serveur de développement :
    ```bash
    npm start
    ```
    ou
    ```bash
    ng serve
    ```
4.  L'application sera accessible à l'adresse `http://localhost:4200`.

## Fonctionnalités

*   **Créer un ticket** : Titre, Description, Priorité (URGENT, HIGH, MEDIUM, LOW), Statut (NEW, IN_PROGRESS, RESOLVED, CLOSED), Assigné à.
*   **Lister les tickets** : Vue tabulaire avec badges de couleur pour la priorité et le statut.
*   **Modifier un ticket** : Mise à jour des informations.
*   **Supprimer un ticket**.

## Structure du Projet

*   `springboot-angular8-api/` : Code source Java / Spring Boot.
*   `springboot-angular8-ui/` : Code source TypeScript / Angular.
