import os
from datetime import datetime
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By

BASE_URL = "http://localhost:5201"

def screenshot(driver, nombre):
    carpeta = "screenshots"
    os.makedirs(carpeta, exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    ruta = f"{carpeta}/{nombre}_{timestamp}.png"
    driver.save_screenshot(ruta)
    return ruta

def login(driver, usuario="admin", password="admin123", esperar_redireccion=True):
    driver.get(f"{BASE_URL}/Account/Login")
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.ID, "Usuario"))
    )
    driver.find_element(By.ID, "Usuario").clear()
    driver.find_element(By.ID, "Usuario").send_keys(usuario)
    driver.find_element(By.ID, "Password").clear()
    driver.find_element(By.ID, "Password").send_keys(password)
    driver.find_element(By.ID, "btnLogin").click()
    if esperar_redireccion:
        WebDriverWait(driver, 10).until(EC.url_contains("/Estudiantes"))