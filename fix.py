import os

novo = "Este texto começa sendo grato pelos aprendizados, nomeando, quando for o caso, o que dói, sem julgamento. Ser grato e nomear, já é cuidado."

# arquivo -> flyer
mapa = {
 "01-depressao-maior.html": "flyer_01_pais_sem_cor.jpg",
 "02-distimia.html": "flyer_02_tristeza_longa_data.jpg",
 "03-ansiedade-generalizada.html": "flyer_03_vigilia_sem_tregua.jpg",
 "04-fobia-social.html": "flyer_04_medo_do_olhar.jpg",
 "05-transtorno-de-personalidade-esquizoide.html": "flyer_05_desejo_e_fuga.jpg",
 "06-transtorno-de-personalidade-dependente.html": "flyer_06_mao_que_nao_se_solta.jpg",
 "07-transtorno-de-personalidade-borderline.html": "flyer_07_tempestade_na_pele.jpg",
 "08-transtorno-de-personalidade-narcisista.html": "flyer_08_espelho_que_nao_devolve.jpg",
 "09-transtorno-de-personalidade-antissocial.html": "flyer_09_lei_do_mais_forte.jpg",
 "10-dependencia-quimica.html": "flyer_10_copo_que_governa.jpg",
 "01-procrastinacao.html": "flyer_11_procrastinacao.jpg",
 "02-comunicacao.html": "flyer_12_comunicacao.jpg",
 "03-compaixao.html": "flyer_13_compaixao.jpg",
 "04-autocompaixao.html": "flyer_14_autocompaixao.jpg",
 "05-perdao.html": "flyer_15_perdao.jpg",
 "06-autoperdao.html": "flyer_16_autoperdao.jpg",
 "07-gratidao.html": "flyer_17_gratidao.jpg",
 "mindfulness.html": "flyer_18_mindfulness.jpg",
}

for arquivo, flyer in mapa.items():
    if not os.path.exists(arquivo):
        print("NÃO ACHEI:", arquivo)
        continue
    t = open(arquivo, encoding="utf-8").read()
    # 1 - WhatsApp novo
    t = t.replace("11 96850-8312", "11 92006-6053").replace("96850-8312", "92006-6053")
    # 2 - Texto amplo da gratidão
    t = t.replace("É aqui que o texto começa: nomeando o que dói, sem julgamento e sem rótulo. Nomear já é cuidado.", novo)
    t = t.replace("Este texto começa nomeando o que dói, sem julgamento. Nomear já é cuidado.", novo)
    # 3 - Colocar o flyer logo depois do </header>
    if flyer not in t and "</header>" in t:
        img = f'\n<img src="{flyer}" alt="Flyer" style="width:100%;max-width:680px;display:block;margin:20px auto;border:2px solid #FFD700;">\n'
        t = t.replace("</header>", "</header>" + img, 1)
        print("Flyer colocado em:", arquivo)
    else:
        print("Já tinha flyer ou sem header:", arquivo)
    open(arquivo, "w", encoding="utf-8").write(t)
print("PRONTO - 18 arquivos arrumados")
