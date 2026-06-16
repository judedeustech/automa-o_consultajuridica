# criar o navegador
import pandas as pd
from selenium.webdriver import ActionChains
from selenium import webdriver  # ferramenta que executa o navegador
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options  # importação para nao fechar ao final
from webdriver_manager.chrome import ChromeDriverManager
import os  # para abrir pagina com o caminho personalizado
from selenium.webdriver.common.by import By  # para selecionar elementos
import time

# Configura para o navegador NÃO fechar ao final
chrome_options = Options()
chrome_options.add_experimental_option("detach", True)

servico = Service(ChromeDriverManager().install())
navegador = webdriver.Chrome(service=servico, options=chrome_options)  # para o navegador não fechar

# abrir a pagina index (entrar no site da busca juridica)
caminho = os.getcwd()
arquivo = caminho + r"\index.html"
navegador.get(arquivo)
navegador.maximize_window()  # para maximizar a tela

# importar base de dados

tabela = pd.read_excel("Processos.xlsx")

for linha in tabela.index:
    # para cada processo (linha da tabela)
    navegador.get(arquivo)

    # escolher um estado utlizando ActionChains para clicar no menu, e escolher um item
    menu = navegador.find_element(By.XPATH, '/html/body/div/div')
    ActionChains(navegador).move_to_element(menu).perform()

    cidade = tabela.loc[linha, "Cidade"]

    item = navegador.find_element(By.PARTIAL_LINK_TEXT, cidade)
    item.click()

    # mudar de aba
    abas_origem = navegador.window_handles[0]
    indice = 1 + linha
    nova_aba = navegador.window_handles[indice]
    navegador.switch_to.window(nova_aba)

    # preencher o formulario com dados de busca
    navegador.find_element(By.ID, 'nome').send_keys(tabela.loc[linha, "Nome"])
    navegador.find_element(By.ID, 'advogado').send_keys(tabela.loc[linha, "Advogado"])
    navegador.find_element(By.ID, 'numero').send_keys(tabela.loc[linha, "Processo"])

    # clicar em pesquisar
    navegador.find_element(By.XPATH, '//*[@id="formulario"]/div/button').click()

    # confirmar a pesquisa
    alerta = navegador.switch_to.alert
    alerta.accept()
    # esperar o resultado da pesquisa e agir de acordo com resultado.

    while True:
        try:
            alerta = navegador.switch_to.alert
            break
        except:
            time.sleep(1)

    texto_alerta = alerta.text

    if "Processo encontrado com sucesso" in texto_alerta:
        alerta.accept()
        print("Processo foi encontrado!")
    else:
        print("Processo não encontrado!")
        alerta.accept()

navegador.quit()
tabela.to_excel("Processos Atualizado.xlsx")
