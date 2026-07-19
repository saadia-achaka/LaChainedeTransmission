# 📡 La Chaîne de Transmission Numérique
![Chaîne de Transmission Numérique](screenshots/2.PNG)

## 📖 À propos du projet

**La Chaîne de Transmission Numérique** est une application interactive de simulation développée en **Python** avec **PyQt5** pour l'interface graphique.

L'objectif de ce projet est de simuler et de visualiser les différentes étapes d'une chaîne de transmission numérique, depuis la génération d'une séquence binaire jusqu'à la récupération des données au niveau du récepteur.

L'application constitue un outil pédagogique permettant de mieux comprendre le fonctionnement d'un système de communication numérique et d'observer les transformations successives du signal au cours de sa transmission.

Elle permet notamment de visualiser l'influence du codage, du filtrage, de la modulation et du bruit du canal sur les signaux transmis.

---

## 🎯 Objectifs

Les principaux objectifs du projet sont :

* Comprendre le fonctionnement d'une chaîne de transmission numérique ;
* Simuler le processus complet de transmission de données ;
* Générer des séquences binaires manuellement ou aléatoirement ;
* Étudier différents schémas de codage de ligne ;
* Appliquer différents types de filtrage ;
* Simuler différentes techniques de modulation numérique ;
* Ajouter du bruit afin de simuler les conditions d'un canal de transmission réel ;
* Effectuer la démodulation du signal reçu ;
* Récupérer l'horloge et les données transmises ;
* Visualiser les signaux à chaque étape de la chaîne ;
* Analyser les signaux dans les domaines temporel et fréquentiel.

---

## 🔄 Fonctionnement de l'application

L'application est organisée autour de plusieurs modules correspondant aux différentes étapes d'une chaîne de transmission numérique.

Le fonctionnement global est représenté comme suit :

```text
┌───────────────────────────────┐
│   Séquence binaire émise      │
│ Génération / Entrée manuelle  │
└───────────────┬───────────────┘
                │
                ▼
┌───────────────────────────────┐
│       Codage de ligne         │
│ NRZ - RZ - Manchester -       │
│ Miller - HDBN                 │
└───────────────┬───────────────┘
                │
                ▼
┌───────────────────────────────┐
│      Filtrage d'émission      │
│ Filtre blanchissant / Nyquist │
└───────────────┬───────────────┘
                │
                ▼
┌───────────────────────────────┐
│          Modulation           │
│       ASK - PSK - FSK         │
└───────────────┬───────────────┘
                │
                ▼
┌───────────────────────────────┐
│ Canal de propagation avec     │
│             bruit             │
└───────────────┬───────────────┘
                │
                ▼
┌───────────────────────────────┐
│        Démodulation           │
└───────────────┬───────────────┘
                │
                ▼
┌───────────────────────────────┐
│     Filtrage de réception     │
└───────────────┬───────────────┘
                │
                ▼
┌───────────────────────────────┐
│    Récupération d'horloge     │
└───────────────┬───────────────┘
                │
                ▼
┌───────────────────────────────┐
│          Décision             │
└───────────────┬───────────────┘
                │
                ▼
┌───────────────────────────────┐
│     Séquence binaire reçue    │
└───────────────────────────────┘
```

Chaque étape est représentée par un **widget indépendant** dans l'application. Les boutons de l'interface principale permettent à l'utilisateur de naviguer entre les différents modules.

Les signaux produits par une étape sont transmis comme données d'entrée à l'étape suivante. Cette architecture permet de reproduire le fonctionnement d'une chaîne de transmission numérique réelle, depuis l'émission jusqu'à la réception.

L'application permet également de visualiser les transformations du signal à chaque étape grâce à des graphiques intégrés à l'interface.

---

## ✨ Fonctionnalités principales

### 🔢 1. Séquence binaire émise

L'utilisateur peut :

* Entrer manuellement une séquence binaire ;
* Générer automatiquement une séquence binaire aléatoire ;
* Définir le paramètre `Ts` ;
* Visualiser la séquence binaire émise ;
* Visualiser le signal d'horloge associé.

---

### 🔄 2. Codage de ligne

L'application propose plusieurs techniques de codage de ligne :

* **NRZ** ;
* **RZ** ;
* **Manchester** ;
* **Miller** ;
* **HDBN**.

L'utilisateur peut sélectionner le schéma de codage et visualiser le signal obtenu.

L'application permet également d'analyser la **densité spectrale de puissance (DSP)** du signal codé.

---

### 📊 3. Filtrage d'émission

Cette étape permet de simuler et de visualiser différents types de filtres, notamment :

* Le filtre blanchissant ;
* Le filtre de Nyquist.

Le filtre de Nyquist peut être étudié en fonction du paramètre `α`, permettant d'analyser son influence sur la réponse fréquentielle du signal.

---

### 📡 4. Modulation

L'application propose plusieurs techniques de modulation numérique :

* **ASK** – Amplitude Shift Keying ;
* **PSK** – Phase Shift Keying ;
* **FSK** – Frequency Shift Keying.

Pour chaque modulation, l'application permet de visualiser :

* Le signal modulé dans le domaine temporel ;
* La densité spectrale de puissance (DSP) ;
* Le signal dans le domaine fréquentiel.

---

### 🌐 5. Canal de propagation avec bruit

Cette étape permet de simuler les conditions d'un canal de transmission réel en ajoutant du bruit au signal modulé.

L'utilisateur peut définir la variance du bruit et observer son influence sur le signal.

L'application permet de comparer :

* Le signal modulé original ;
* Le signal après ajout du bruit.

---

### 🔄 6. Démodulation

Le signal reçu après son passage dans le canal bruité est démodulé afin de récupérer l'information transmise.

Cette étape permet de poursuivre le traitement du signal vers le récepteur.

---

### 📉 7. Filtrage de réception

Le filtrage de réception permet de visualiser les signaux avant et après le filtrage.

Cette étape contribue à améliorer la qualité du signal reçu avant la récupération des données.

---

### ⏱️ 8. Récupération d'horloge

Cette étape permet de récupérer l'horloge à partir du signal reçu.

Le signal d'horloge récupéré est affiché graphiquement afin de faciliter son analyse.

---

### ✅ 9. Décision

L'étape de décision permet de déterminer les valeurs binaires à partir du signal reçu en utilisant un seuil de décision.

L'utilisateur peut visualiser :

* Le signal avant la décision ;
* Le signal après la décision.

---

### 🔢 10. Séquence binaire reçue

La dernière étape permet de visualiser la séquence binaire récupérée après l'ensemble des traitements effectués sur le signal.

L'utilisateur peut ainsi observer le résultat final de la transmission numérique.

---

## 🛠️ Technologies utilisées

| Technologie            | Utilisation                                    |
| ---------------------- | ---------------------------------------------- |
| **Python**             | Langage principal de développement             |
| **PyQt5**              | Création de l'interface graphique              |
| **NumPy**              | Calcul numérique et manipulation des données   |
| **Matplotlib**         | Visualisation et analyse graphique des signaux |
| **QtCore**             | Gestion des fonctionnalités principales de Qt  |
| **QtGui**              | Gestion des éléments graphiques                |
| **QtWidgets**          | Création des composants de l'interface         |
| **Visual Studio Code** | Environnement de développement                 |

---

## 📚 Bibliothèques et modules

Le projet utilise notamment les bibliothèques suivantes :

```text
PyQt5
NumPy
Matplotlib
SciPy
```

Le projet contient également plusieurs modules développés spécifiquement pour gérer les différentes étapes de la chaîne de transmission :

```text
Sequence_emit.py
codage_en_ligne.py
Filtre_emession.py
modulation.py
canal_bruit.py
demodulation.py
recepteur.py
horloge.py
decision.py
Sequence_recus.py
gestion_data.py
graphdisplay.py
```

---

## 📂 Structure du projet

```text
LaChainedeTransmission/
│
├── application.py
├── home_page.py
├── Sequence_emit.py
├── sequenceBinaire.py
├── codage_en_ligne.py
├── type_codage.py
├── Filtre_emession.py
├── modulation.py
├── canal_bruit.py
├── demodulation.py
├── recepteur.py
├── horloge.py
├── decision.py
├── Sequence_recus.py
├── gestion_data.py
├── graphdisplay.py
│
├── screenshots/
│   ├── home.png
│   ├── application.png
│   ├── sequence_binaire.png
│   ├── codage_ligne.png
│   ├── filtrage_emission.png
│   ├── modulation.png
│   ├── canal_bruit.png
│   ├── demodulation.png
│   ├── filtrage_reception.png
│   ├── horloge.png
│   ├── decision.png
│   └── sequence_recue.png
│
└── README.md
```



## 🚀 Installation et exécution

### Prérequis

Avant de lancer l'application, assurez-vous d'avoir installé :

* Python 3.x ;
* pip ;
* Les bibliothèques Python nécessaires.

### Installation des dépendances

Depuis le dossier du projet, exécutez :

```bash
pip install PyQt5 numpy matplotlib scipy
```

### Lancement de l'application

Le fichier principal de l'application est :

```text
application.py
```

Lancer l'application avec :

```bash
python application.py
```

---



## 👩‍💻 Auteur

**Saadia Achaka**

🎓 Master en Informatique et Télécommunications – Génie Logiciel

🔗 GitHub : [saadia-achaka](https://github.com/saadia-achaka)

---

## 📄 Licence

Ce projet a été développé dans un cadre académique et personnel.
