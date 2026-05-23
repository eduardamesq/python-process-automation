# bibliotecas = pacotes de código que já foram escritos por outras pessoas e que podemos usar para facilitar o nosso trabalho
# pip install pyautogui = comando para instalar a biblioteca pyautogui, que é usada para automação de tarefas no computador
# Passo a passo do seu progrma
# Passo 1: Entrar no sistema da empresa
# Passo 2: Fazer login com suas credenciais
# Passo 3: Abrir a base de dados
# Passo 4: Cadastrar 1 produto
# Passo 5: Repetir o passo 4 até acabae a lista de produtos

import pyautogui
import time

# pyautogui.click(x=100, y=200) # Clica na posição (100, 200) da tela
# pyautogui.write('Olá, mundo!') # Escreve o texto "
# pyautogui.press('enter') # Pressiona a tecla "Enter"
# pyautogui.hotkey('ctrl', 's') # Pressiona as teclas "Ctrl" + "S" para salvar um arquivo
# pyautogui.moveTo(x=500, y=500) # Move o mouse para a posição (500, 500)
# pyautogui.scroll(100) # Rola a tela para cima
# pyautogui.screenshot('screenshot.png') # Tira um screenshot da tela e salva como "screenshot.png"
# pyautogui.alert('Isso é um alerta!') # Exibe um alerta com a mensagem "Isso é um alerta!"
# pyautogui.confirm('Deseja continuar?') # Exibe uma caixa de confirmação com a mensagem "Deseja continuar?" e retorna "OK" ou "Cancel"
# pyautogui.prompt('Qual é o seu nome?') # Exibe uma caixa de prompt com a mensagem "Qual é o seu nome?" e retorna o texto digitado pelo usuário

pyautogui.PAUSE = 0.5 # Define um tempo de pausa de 0.5 segundo entre cada ação do pyautogui
link = "https://dlp.hashtagtreinamentos.com/python/intensivao/login"

# Passo 1: Entrar no sistema da empresa
# abriria o navegador
pyautogui.press("win")
pyautogui.write("chrome")
pyautogui.press("enter")

pyautogui.write(link)
pyautogui.press("enter")
time.sleep(3) # Espera 3 segundos para a página carregar

# Passo 2: Fazer login com suas credenciais
pyautogui.click(x=829, y=404)
pyautogui.write("pythonimpressionador@gmail.com")
pyautogui.press("tab") #passar para o próximo campo
pyautogui.write("12345678")
pyautogui.press("tab") #passar para o próximo campo (botão de login)
pyautogui.press("enter")
#dar uma pausa maior para a página carregar
time.sleep(4)

# Passo 3: Abrir a base de dados
import pandas
tabela = pandas.read_csv("Produtos.csv")

for linha in tabela.index:
    # Passo 4: Cadastrar 1 produto  

    # código
    pyautogui.click(x=805, y=290) #clicar no campo
    pyautogui.click(x=805, y=290)
    codigo = str(tabela.loc[linha, "codigo"])   
    pyautogui.write(codigo) #escrever o código do produto
    pyautogui.press("tab") #passar para o próximo campo
    # marca
    marca = str(tabela.loc[linha, "marca"]) 
    pyautogui.write(marca) #escrever a marca do produto
    pyautogui.press("tab") #passar para o próximo campo
    # tipo
    tipo = str(tabela.loc[linha, "tipo"])   
    pyautogui.write(tipo)
    pyautogui.press("tab") #passar para o próximo campo
    # categoria
    categoria = str(tabela.loc[linha, "categoria"])
    pyautogui.write(categoria)
    pyautogui.press("tab") 
    #preco_unitário
    preco_unitario = str(tabela.loc[linha, "preco_unitario"])
    pyautogui.write(preco_unitario)
    pyautogui.press("tab")
    # custo
    custo = str(tabela.loc[linha, "custo"])
    pyautogui.write(custo)
    pyautogui.press("tab")
    # obs
    obs = str(tabela.loc[linha, "obs"])
    if obs!= "nan": #verificar se a célula de obs está vazia
        pyautogui.write(obs)
    pyautogui.press("tab")
    pyautogui.press("enter") #salvar o produto cadastrado



