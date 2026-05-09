from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


def test_TC001_login_exitoso(logged_in_driver):
    """TC-001 — Login con usuario válido redirige a la página de inventario."""
    assert logged_in_driver.current_url.endswith("/inventory.html")


def test_TC002_titulo_pagina_inventario(logged_in_driver):
    """TC-002 — El título de la página de inventario es 'Products'."""
    title = logged_in_driver.find_element(By.CLASS_NAME, "title")
    assert title.text == "Products"


def test_TC003_productos_visibles(logged_in_driver):
    """TC-003 — La página de inventario muestra al menos un producto."""
    products = logged_in_driver.find_elements(
        By.CSS_SELECTOR, "[data-test='inventory-item-name']"
    )
    assert len(products) > 0


def test_TC004_primer_producto_nombre_y_precio(logged_in_driver):
    """TC-004 — El primer producto del catálogo es 'Sauce Labs Backpack' a $29.99."""
    nombre = logged_in_driver.find_element(
        By.CSS_SELECTOR, "[data-test='inventory-item-name']"
    ).text
    precio = logged_in_driver.find_element(
        By.CSS_SELECTOR, "[data-test='inventory-item-price']"
    ).text

    print(f"\nPrimer producto -> Nombre: {nombre} | Precio: {precio}")
    assert nombre == "Sauce Labs Backpack"
    assert precio == "$29.99"


def test_TC005_menu_lateral_contiene_opciones(logged_in_driver):
    """TC-005 — El menú lateral contiene All Items, About, Logout y Reset App State."""
    wait = WebDriverWait(logged_in_driver, 10)

    wait.until(EC.element_to_be_clickable((By.ID, "react-burger-menu-btn"))).click()

    opciones_esperadas = {
        "inventory_sidebar_link": "All Items",
        "about_sidebar_link": "About",
        "logout_sidebar_link": "Logout",
        "reset_sidebar_link": "Reset App State",
    }

    for opcion_id, texto_esperado in opciones_esperadas.items():
        elemento = wait.until(EC.visibility_of_element_located((By.ID, opcion_id)))
        assert elemento.is_displayed(), f"La opción '{texto_esperado}' no es visible"
        assert elemento.text == texto_esperado, (
            f"Se esperaba '{texto_esperado}' pero se encontró '{elemento.text}'"
        )


def test_TC006_filtro_ordenamiento_visible(logged_in_driver):
    """TC-006 — El selector de ordenamiento está presente con sus 4 opciones."""
    sort = logged_in_driver.find_element(By.CLASS_NAME, "product_sort_container")
    assert sort.is_displayed()

    valores = [o.get_attribute("value") for o in sort.find_elements(By.TAG_NAME, "option")]
    assert valores == ["az", "za", "lohi", "hilo"]


def test_TC007_agregar_producto_al_carrito(logged_in_driver):
    """TC-007 — Agregar producto actualiza el badge del carrito y aparece dentro del carrito."""
    wait = WebDriverWait(logged_in_driver, 10)

    nombre_producto = logged_in_driver.find_element(
        By.CSS_SELECTOR, "[data-test='inventory-item-name']"
    ).text

    wait.until(
        EC.element_to_be_clickable((By.ID, "add-to-cart-sauce-labs-backpack"))
    ).click()

    cart_badge = wait.until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, "[data-test='shopping-cart-badge']"))
    )
    assert cart_badge.text == "1"

    logged_in_driver.find_element(By.CSS_SELECTOR, "[data-test='shopping-cart-link']").click()
    wait.until(EC.url_contains("/cart.html"))

    item_en_carrito = wait.until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, "[data-test='inventory-item-name']"))
    )
    assert item_en_carrito.text == nombre_producto
