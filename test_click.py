from playwright.sync_api import Page, expect

# TEST 1 : tester le clic
def test_click(page: Page):

    # Ouvrir ParaBank
    page.goto("https://parabank.parasoft.com/parabank/index.htm")

    # Remplir avec des identifiants volontairement incorrects
    page.locator('input[name="username"]').fill("toto")
    page.locator('input[name="password"]').fill("1234")

    # Cliquer sur Log In
    # Playwright applique automatiquement son auto-wait
    page.get_by_role("button", name="Log In").click()

    # Vérifier que le message d'erreur apparaît
    expect(
        page.get_by_text("The username and password could not be verified.")
    ).to_be_visible()


# TEST 2 : tester le remplissage d'un champ
def test_remplissage_username(page: Page):

    # Ouvrir ParaBank
    page.goto("https://parabank.parasoft.com/parabank/index.htm")

    # Localiser le champ Username
    username = page.locator('input[name="username"]')

    # Remplir le champ
    username.fill("toto")

    # Vérifier que le champ contient bien "toto"
    expect(username).to_have_value("toto")