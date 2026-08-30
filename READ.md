# Tests automatisés ParaBank avec Playwright et Python

Ce projet contient des tests automatisés réalisés avec **Playwright**, **Python** et **pytest** sur l'application Web de démonstration ParaBank.

## Objectif

L'objectif est de tester différentes interactions avec l'interface Web de ParaBank et de découvrir le fonctionnement de l'automatisation des tests avec Playwright.

Les tests permettent notamment de manipuler :

- la navigation vers une page Web ;
- la localisation des éléments HTML ;
- le remplissage de champs ;
- le clic sur un bouton ;
- les assertions avec `expect` ;
- le mécanisme d'**auto-wait** de Playwright.

## Structure du projet

```text
playwright python/
│
├── test_click.py
└── README.md
```

## Tests réalisés

### Test 1 — Clic sur le bouton Log In

Le premier test :

1. ouvre la page d'accueil de ParaBank ;
2. remplit les champs `username` et `password` ;
3. clique sur le bouton `Log In` ;
4. vérifie que ParaBank affiche le message d'erreur attendu lorsque les identifiants sont incorrects.

Exemple :

```python
page.get_by_role("button", name="Log In").click()
```

Playwright applique automatiquement son mécanisme d'**auto-wait** avant d'effectuer le clic.

## Test 2 — Remplissage du champ Username

Le deuxième test vérifie la fonction `fill()`.

```python
username = page.locator('input[name="username"]')

username.fill("toto")

expect(username).to_have_value("toto")
```

Le test vérifie que la valeur saisie dans le champ est bien celle attendue.

## Auto-wait

Playwright possède un mécanisme d'attente automatique appelé **auto-wait**.

Par exemple :

```python
page.get_by_role("button", name="Log In").click()
```

Playwright attend automatiquement que l'élément soit dans un état permettant l'action avant d'effectuer le clic.

De même :

```python
username.fill("toto")
```

Playwright attend que le champ puisse être utilisé avant de le remplir.

Il n'est donc généralement pas nécessaire d'ajouter des attentes artificielles comme :

```python
page.wait_for_timeout(3000)
```

## Installation

Installer Playwright et son plugin pytest :

```bash
pip install pytest-playwright
```

Installer les navigateurs utilisés par Playwright :

```bash
playwright install
```

## Exécution des tests

Pour exécuter les tests :

```bash
pytest test_click.py
```

Pour voir le navigateur pendant l'exécution :

```bash
pytest test_click.py --headed
```

## Résultat attendu

Si les deux tests fonctionnent :

```text
collected 2 items

test_click.py ..                 [100%]

2 passed
```

## Technologies utilisées

- Python
- Playwright
- pytest
- Chromium
- ParaBank

## Application testée

ParaBank est une application bancaire Web de démonstration fournie par Parasoft et utilisée ici uniquement comme support pour l'apprentissage des tests automatisés.