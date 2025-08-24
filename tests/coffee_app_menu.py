from pages import menu_page

def test_add_espresso_to_cart(driver):
    page = menu_page.MenuPage(driver)
    page.open("https://coffee-cart.app/")

    before = page.amount_from_checkout()          # напр. 30.00
    page.add_espresso()

    expected = round(before + 10.00, 2)           # цената на едно Espresso
    page.wait_total_equals(expected)

    after = page.amount_from_checkout()
    assert after == expected, f"Очаквах {expected:.2f}, а получих {after:.2f}"