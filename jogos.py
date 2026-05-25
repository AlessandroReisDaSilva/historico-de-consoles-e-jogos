import plotly.express as px
import csv
import os
vgsales = []

with open("vgsales.csv", mode="r", encoding="utf-8") as arq:
  dados_csv = csv.DictReader(arq)
  for linha in dados_csv:
    vgsales.append(linha)

def titulo(texto):
  print()
  print("="*40)
  print(texto)
  print("="*40)

def top10_jogos_2010_2001():
    titulo("Top 10 jogos do ano de 2010 para baixo")
  
    grupos = {}

    for jogos in vgsales:
        if str(jogos["Year"]).isdigit() == True and str(jogos["Year"]).isdigit() != "" and str(jogos["Year"]).isspace() == False:
            if int(jogos["Year"]) <=2010:
                jogo = jogos["Name"]
                ano = jogos["Year"]
                grupos[jogo] = grupos.get(jogo, ano)

    grupos2 = dict(sorted(grupos.items(), key=lambda grupos: grupos[1], reverse=True))
    print("N  Jogo..............................: Ano          :")
    print("----------------------------------------------------")
    for x, (jogo, ano) in enumerate(grupos2.items()):
       print(f"{x:2d}|{jogo:30s}|{ano:13s}")
       if x >= 10:
          break
    input()

def top10_jogos_2009_mais_caro():
    titulo("Top 10 jogos mais caros de 2009 nos estados unidos")
  
    grupos = {}

    for jogos in vgsales:
        if str(jogos["EU_Sales"]).isdigit() == True and str(jogos["EU_Sales"]).isdigit() != "" and str(jogos["EU_Sales"]).isspace() == False:
            if str(jogos["Year"]).isdigit() == True and str(jogos["Year"]).isdigit() != "" and str(jogos["Year"]).isspace() == False:
                if int(jogos["Year"]) <=2009:
                    jogo = jogos["Name"]
                    ano = jogos["EU_Sales"]
                    grupos[jogo] = grupos.get(jogo, ano)

    grupos2 = dict(sorted(grupos.items(), key=lambda grupos: grupos[1], reverse=True))
    print("N  Jogo..............................: Preço        :")
    print("----------------------------------------------------")
    for x, (jogo, ano) in enumerate(grupos2.items()):
       print(f"{x:2d}|{jogo:30s}|{ano:13s}")
       if x >= 10:
          break
    input()

def top10_jogos_2009_mais_baratos():
    titulo("Top 10 jogos mais caros de 2009 nos estados unidos")
  
    grupos = {}

    for jogos in vgsales:
        if str(jogos["EU_Sales"]).isdigit() == True and str(jogos["EU_Sales"]).isdigit() != "" and str(jogos["EU_Sales"]).isspace() == False:
            if str(jogos["Year"]).isdigit() == True and str(jogos["Year"]).isdigit() != "" and str(jogos["Year"]).isspace() == False:
                if int(jogos["Year"]) <=2009:
                    jogo = jogos["Name"]
                    ano = jogos["EU_Sales"]
                    grupos[jogo] = grupos.get(jogo, ano)

    grupos2 = dict(sorted(grupos.items(), key=lambda grupos: grupos[1], reverse=False))
    print("N  Jogo..............................: Preço        :")
    print("----------------------------------------------------")
    for x, (jogo, ano) in enumerate(grupos2.items()):
       print(f"{x:2d}|{jogo:30s}|{ano:13s}")
       if x >= 10:
          break
    input()

# fazer os quais os jogos mais recentes do xbox 360

def top10_jogos_xbox360():
    titulo("Top 10 jogos mais recentes do Xbox 360")
  
    grupos = {}

    for jogos in vgsales:
        if jogos["Platform"] == "X360":
            if str(jogos["Year"]).isdigit() == True and str(jogos["Year"]).isdigit() != "" and str(jogos["Year"]).isspace() == False:
                jogo = jogos["Name"]
                ano = jogos["Year"]
                grupos[jogo] = grupos.get(jogo, ano)
    
    grupos2 = dict(sorted(grupos.items(), key=lambda grupos: grupos[1], reverse=True))
    print("N  Jogo..............................: Ano          :")
    print("----------------------------------------------------")
    for x, (jogo, ano) in enumerate(grupos2.items()):
       print(f"{x:2d}|{jogo:30s}|{ano:13s}")
       if x >= 10:
          break
    input()

def u_entre_os_consoles_de_2005_2011():
    titulo("Unição entre os consoles de 2005 para o de 2011")
  
    grupos = {}

    for jogos in vgsales:
        if str(jogos["Year"]).isdigit() == True and str(jogos["Year"]).isdigit() != "" and str(jogos["Year"]).isspace() == False:
            if int(jogos["Year"]) == 2005:
                jogo = jogos["Platform"]
                grupos[jogo] = grupos.get(jogo)

    grupos2 = set(grupos)

    grupos3 = {}

    for jogos in vgsales:
        if str(jogos["Year"]).isdigit() == True and str(jogos["Year"]).isdigit() != "" and str(jogos["Year"]).isspace() == False:
            if int(jogos["Year"]) == 2011:
                jogo = jogos["Platform"]
                grupos3[jogo] = grupos3.get(jogo)

    grupos4 = set(grupos3)
    resultado = grupos4.union(grupos2)
    print(resultado)
    input()

def d_entre_os_consoles_de_2005_2011():
    titulo("Diferença entre os consoles de 2005 para o de 2011")
  
    grupos = {}

    for jogos in vgsales:
        if str(jogos["Year"]).isdigit() == True and str(jogos["Year"]).isdigit() != "" and str(jogos["Year"]).isspace() == False:
            if int(jogos["Year"]) == 2005:
                jogo = jogos["Platform"]
                grupos[jogo] = grupos.get(jogo)

    grupos2 = set(grupos)

    grupos3 = {}

    for jogos in vgsales:
        if str(jogos["Year"]).isdigit() == True and str(jogos["Year"]).isdigit() != "" and str(jogos["Year"]).isspace() == False:
            if int(jogos["Year"]) == 2011:
                jogo = jogos["Platform"]
                grupos3[jogo] = grupos3.get(jogo)

    grupos4 = set(grupos3)
    resultado = grupos4.difference(grupos2)
    print(resultado)
    input()

def NES():
    grupos = {}

    for jogos in vgsales:
        if jogos["Platform"] == "NES":
            jogo = jogos["Name"]
            ano = jogos["Year"]
            grupos[jogo] = grupos.get(jogo, ano)

    grupos2 = dict(sorted(grupos.items(), key=lambda grupos: grupos[1], reverse=True))

    fig = px.bar(
        x=grupos2.keys(),
        y=grupos2.values(),
        title="Grafico de jogos de Nintendinho"
    )

    fig.show()
    input()

def NES2():
    grupos = {}

    for jogos in vgsales:
        if jogos["Platform"] == "NES":
            if str(jogos["Year"]).isdigit() == True and str(jogos["Year"]).isdigit() != "" and str(jogos["Year"]).isspace() == False:
                if int(jogos["Year"]) == 1984:
                    jogo = jogos["Name"]
                    ano = jogos["Year"]
                    grupos[jogo] = grupos.get(jogo, ano)

    grupos2 = dict(sorted(grupos.items(), key=lambda grupos: grupos[1], reverse=True))

    fig = px.bar(
        x=grupos2.keys(),
        y=grupos2.values(),
        title="Grafico de jogos de Nintendinho de 1984"
    )

    fig.show()
    input()

while True:
    titulo("jogos")
    print("1. Top 10 jogos do ano de 2010 para baixo")
    print("2. Top 10 jogos mais caros de 2009 nos estados unidos")
    print("3. Top 10 Jogos mais baratos de 2009 nos estados unidos")
    print("4. Top 10 jogos mais recentes do Xbox 360")
    print("5. Unição entre os consoles de 2005 para o de 2011")
    print("6. Diferença entre os consoles de 2005 para o de 2011")
    print("7. Grafico de jogos de Nintendinho")
    print("8. Grafico de jogos de Nintendinho de 1997")
    print("9. Finalizar")
    opcao = input("Opção: ")
    try:
        if opcao.isspace() == False and opcao.isdigit() == True and opcao != "":
            opcao = int(opcao)
            if opcao == 1:
                top10_jogos_2010_2001()
            elif opcao == 2:
                top10_jogos_2009_mais_caro()
            elif opcao == 3:
                top10_jogos_2009_mais_baratos()
            elif opcao == 4:
                top10_jogos_xbox360()
            elif opcao == 5:
                u_entre_os_consoles_de_2005_2011()
            elif opcao == 6:
                d_entre_os_consoles_de_2005_2011()
            elif opcao == 7:
                NES()
            elif opcao == 8:
                NES2()
            else:
                break
        else:
            print("Erro")
    except IndexError:
        print("Erro")