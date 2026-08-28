from playwright.sync_api import Page, expect

def test_open_google(page: Page):
    # 1. Navegar a la página web de Google
    page.goto("https://www.google.com")
    
    # 2. Validar que el título de la pestaña contenga la palabra "Google"
    expect(page).to_have_title("Google")
    