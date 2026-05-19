# Auto: Ofelia Bonifacio
# Proyecto de Automatizacion de SAUCEDEMO - Swag Labs - Pruebas Automatizadas
  1- Realiza el inicio de sesión con credenciales válidas.
  2- Valida que la interfaz cargue correctamente validando el título "Products".
  3- Despliega el menú lateral controlando las esperas explícitas de la interfaz.
  4- Valida que las opciones del menú coincidan exactamente con la lista esperada en inglés.
  5- Agrega un item al carrito
  6- Valida el item agregado al carrito

# Tecnologías y Herramientas Utilizadas
 1- Python
 2- Framework de pruebas (PyTest)
 3- Herramienta de automatización (Selenium WebDriver)
 4- Navegador web utilizado Google Chrome

# Instalación y Configuración
  Instalar todas las dependencias y librerías necesarias ejecutando:
  pip install selenium - pip install pytest - pip install pytest-html

 
# Ejecución 
 Ejecucion estándar: pytest
 Ejecución con visualización de prints: pytest -v -s
 Generación de reportes: pytest -v -s --html=reporte.html
