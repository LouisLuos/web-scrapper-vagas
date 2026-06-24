import time
import pandas as pd
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


listofJobs = []
print(listofJobs)
# Instância o navegador
navegador = webdriver.Chrome()
navegador.get("https://www.linkedin.com/jobs/")
navegador.maximize_window()
time.sleep(3)

# Executa o login no linkedin
emailLoginInput = navegador.find_element("id", "session_key")
emailLoginInput.send_keys("seu email aqui")
passwordLoginInput = navegador.find_element("id", "session_password")
passwordLoginInput.send_keys("sua senha aqui")
enviteInput = navegador.find_element("css selector", "[data-id='sign-in-form__submit-btn']")
enviteInput.click()
time.sleep(2)

# exibir todas as vagas

navegador.get("https://www.linkedin.com/jobs/collections/recommended/?discover=recommended&discoveryOrigin=JOBS_HOME_JYMBII")

vagas = WebDriverWait(navegador, 10).until(
    EC.presence_of_all_elements_located((By.CSS_SELECTOR, "li.scaffold-layout__list-item"))
)

for vaga in vagas:
    try:
        titulo = vaga.find_element(By.CSS_SELECTOR, "a.job-card-list__title--link strong").text
        empresa = vaga.find_element(By.CSS_SELECTOR, "div.artdeco-entity-lockup__subtitle span").text.strip()
        link = vaga.find_element(By.CSS_SELECTOR, "a.job-card-list__title--link").get_attribute("href")
        localizacao = vaga.find_element(By.CSS_SELECTOR, "div.artdeco-entity-lockup__caption span").text.strip()

        listofJobs.append({"titulo": titulo, "empresa": empresa, "link": link, "localizacao": localizacao})
    except:
        print("Elemento não encontrado, pulando vaga...")
        continue

df = pd.DataFrame(listofJobs)
df.to_csv("vagas.csv", index=False, encoding="utf-8-sig")
print(df)

time.sleep(30)
