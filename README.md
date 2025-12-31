# 📦 Project Box – Raspberry Pi

Projet interactif développé en **Python** sur **Raspberry Pi**, combinant **capteurs**, **servomoteurs**, **LED RGB**, **son**, et **communication réseau (UDP + MQTT)** afin de créer un système réactif avec deux modes : **passif** et **attaque**.

---

## 🎯 Objectif du projet

Créer une *boîte interactive* capable de :
- Réagir à un **mouvement** détecté par un capteur PIR
- Changer de **mode de fonctionnement** à distance
- Contrôler des **servomoteurs**, des **LED RGB** et des **sons** de manière synchronisée
- Utiliser des **threads** pour exécuter plusieurs actions en parallèle

---

## 🧠 Fonctionnement global

Le système fonctionne avec **deux modes principaux** :

### 🟢 Mode passif
- Activé à distance via **UDP** puis **MQTT**
- LED RGB clignotent en **rouge**
- Les servomoteurs bougent lentement
- Une musique **romantique** est jouée en boucle

### 🔴 Mode attaque
- Activé automatiquement lorsqu’un **mouvement est détecté** (capteur PIR)
- Lecture d’un son d’introduction (*Round Starting*)
- LED RGB clignotent rapidement en **blanc**
- Les servomoteurs bougent rapidement
- Un son de **foule** est joué

> ⚠️ Un système de verrouillage (`reaction_active`) empêche que deux réactions se produisent en même temps.

---

## 🧩 Matériel utilisé

- Raspberry Pi
- Capteur de mouvement **PIR**
- 4 × **Servomoteurs**
- 2 × **LED RGB**
- Haut-parleur / sortie audio

---

## 📡 Communication

### UDP
- Utilisé pour envoyer des commandes simples (`start`, `exit`)
- Port utilisé : **3320**

### MQTT
- Utilisé pour déclencher le **mode passif**
- Broker : `192.168.2.75`
- Topic : `art-info`

---

## 🗂️ Structure des fichiers
```
project_box/
│── main.py # Programme principal
│── rgb.py # Gestion des LED RGB
│── servomoteur.py # Contrôle des servomoteurs
│── sound.py # Gestion des sons (pygame)
│── client_udp.py # Client UDP pour envoyer des commandes
│── crowd.mp3 # Son foule
│── romantic.mp3 # Son romantique
│── smash.mp3 # Son d’introductio
```

---

## ▶️ Lancement du projet

### 1️⃣ Lancer le programme principal
```bash
python3 main.py
```

### 2️⃣ Envoyer des commandes via le client UDP
```bash
python3 client_udp.py
```

## ⚙️ Librairies utilisées

- `pigpio`  
  Utilisée pour le contrôle des **GPIO** du Raspberry Pi ainsi que la gestion du **PWM** pour les servomoteurs.

- `pygame`  
  Permet la **lecture des fichiers audio** (sons et musiques) via le module `mixer`.

- `paho-mqtt`  
  Utilisée pour la **communication MQTT**, permettant d’activer le mode passif à distance.

- `socket`  
  Sert à la **communication UDP**, afin d’envoyer des commandes simples comme `start` ou `exit`.

- `threading`  
  Permet l’**exécution simultanée** de plusieurs tâches (LED, servomoteurs, sons) sans bloquer le programme principal.

- `time`  
  Utilisée pour gérer les **délais** et les temporisations dans les animations et les mouvements.

---

## ✅ Points techniques importants

- Utilisation de **threads** pour éviter le blocage du programme principal
- Gestion de la concurrence grâce à une variable globale (`reaction_active`)
- Séparation du code en **modules** (RGB, servomoteurs, son)
- Synchronisation entre les événements matériels (PIR) et réseau (UDP / MQTT)
- Réactivité en temps réel du système

---

## 🚀 Améliorations possibles

- Ajouter un **mode arrêt / sécurité**
- Ajouter une interface **web ou mobile**
- Améliorer la gestion du **volume audio**
- Optimiser la gestion et l’arrêt des threads
- Ajouter un système de **logs**

---

## 👤 Auteur

Projet réalisé par **Elverovski**

Dans le cadre d’un projet **IoT / Raspberry Pi**


