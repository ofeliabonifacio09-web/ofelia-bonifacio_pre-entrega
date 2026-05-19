from utils.login_user import login
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_login( driver ):
    login(driver , "standard_user", "secret_sauce")

    assert "inventory.html" in driver.current_url

    title = driver.find_element(By.CLASS_NAME, "title").text
    assert title == "Products"
    
def test_catalogo_productos( driver ):
    login(driver , "standard_user", "secret_sauce")

    title = driver.find_element(By.CLASS_NAME, "title").text
    assert title == "Products"  

    #validar titulo
    wait = WebDriverWait(driver, 10)
    boton_menu = wait.until(EC.element_to_be_clickable((By.ID, "react-burger-menu-btn")))

    boton_menu.click() 
   
    wait = WebDriverWait(driver, 10)
    menu_items = wait.until(EC.visibility_of_all_elements_located((By.CLASS_NAME, "bm-item")))

    #Definir la lista de textos
    textos_esperados = ["All Items",
    "About",
    "Logout",
    "Reset App State"]

    textos_obtenidos = [item.text.strip() for item in menu_items if item.text.strip() != ""]

    #Validar que las listas coincidan
    assert textos_obtenidos == textos_esperados, f"Error: Se esperaba {textos_esperados} pero se obtuvo {textos_obtenidos}"

    print("¡Validación exitosa! Todos los elementos del menú coinciden correctamente.")


    #validar productos
    productos = driver.find_elements(By.CSS_SELECTOR, "[data-test='inventory-item']")

    assert len(productos) > 0
    nombre = productos[0].find_element(By.CLASS_NAME,"inventory_item_name").text
    assert nombre == "Sauce Labs Backpack"

def test_agregar_al_carrito( driver):
    login(driver , "standard_user", "secret_sauce")
    wait = WebDriverWait(driver , 10)


    nombre_producto = driver.find_element(By.CLASS_NAME, "inventory_item_name").text

     #agregar producto
    bnt_add = wait.until(
        EC.element_to_be_clickable((By.XPATH,"//button[contains(text(),'Add to cart')]"))
    )
    bnt_add.click()

    #validar contador
    badge = driver.find_element(By.CLASS_NAME, "shopping_cart_badge")
    assert badge.text == "1"

    driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()

    #validar productos en el carrito
    producto_carrito = driver.find_element(By.CLASS_NAME, "inventory_item_name").text
    assert producto_carrito == nombre_producto