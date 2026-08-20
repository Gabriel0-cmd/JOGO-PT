# ============================================================
# JOGO DE TERROR / METROIDVANIA
# CAPÍTULO 1 - O ECO DA CASA
# ============================================================
#
# 25 FASES
# Sistema:
# - 5 vidas
# - XP
# - Inventário
# - Itens examináveis
# - Itens desbloqueados por XP
# - Decisões narrativas
# - Múltiplos caminhos
#
# ============================================================


# ============================================================
# SISTEMA DE ESTADO
# ============================================================

state = {
    "vida": 5,
    "vida_max": 5,
    "xp": 0,
    "inv": [],
    "fase": 1,
    "memorias": [],
    "flags": set()
}


# ============================================================
# UTILIDADES
# ============================================================

def pausa():
    input("\nPressione ENTER para continuar...")


def titulo(numero, nome):
    print("\n")
    print("=" * 60)
    print(f"                    FASE {numero}")
    print(f"                 {nome.upper()}")
    print("=" * 60)


def ganhar_xp(valor):
    state["xp"] += valor

    print(f"\n✨ Você recebeu {valor} XP.")
    print(f"✨ XP atual: {state['xp']}")

    verificar_desbloqueios()


def perder_vida(valor=1):
    state["vida"] -= valor

    print(f"\n💔 Você perdeu {valor} vida.")
    print(f"❤️ Vida atual: {state['vida']}/{state['vida_max']}")

    if state["vida"] <= 0:
        print("""
============================================================
                         VOCÊ MORREU
============================================================

A escuridão se fecha ao seu redor.

Por um instante, você escuta a voz da menina.

"Você sempre esquece."

Depois...

silêncio.

FIM.
""")
        return True

    return False


def recuperar_vida(valor=1):
    antes = state["vida"]

    state["vida"] = min(
        state["vida_max"],
        state["vida"] + valor
    )

    recuperado = state["vida"] - antes

    if recuperado > 0:
        print(f"\n❤️ Você recuperou {recuperado} vida.")
        print(f"❤️ Vida atual: {state['vida']}/{state['vida_max']}")


def pegar(item):
    if item not in state["inv"]:
        state["inv"].append(item)
        print(f"\n🎒 Você adquiriu: {item}")
        return True

    print(f"\nVocê já possui: {item}")
    return False


def possui(item):
    return item in state["inv"]


def marcar(flag):
    state["flags"].add(flag)


def tem_flag(flag):
    return flag in state["flags"]


def escolher(msg, opcoes):
    while True:
        resposta = input(msg).strip()

        if resposta in opcoes:
            return resposta

        print("\n⚠️ Essa escolha não existe.")


# ============================================================
# SISTEMA DE EXPERIÊNCIA
# ============================================================

def verificar_desbloqueios():

    xp = state["xp"]

    if xp >= 20 and "leitura_basica" not in state["flags"]:
        marcar("leitura_basica")

        print("""
📖 NOVA HABILIDADE

Sua experiência permite interpretar símbolos
e pequenos textos ocultos.

Agora alguns objetos poderão revelar informações
que antes pareciam apenas rabiscos.
""")

    if xp >= 50 and "memoria" not in state["flags"]:
        marcar("memoria")

        print("""
🧠 NOVA HABILIDADE

Você começou a recuperar fragmentos da memória.

Alguns objetos antigos agora podem despertar
lembranças escondidas.
""")

    if xp >= 80 and "percepcao" not in state["flags"]:
        marcar("percepcao")

        print("""
👁️ NOVA HABILIDADE

Sua percepção aumentou.

Você consegue perceber detalhes que antes
passariam despercebidos.
""")

    if xp >= 120 and "ritual" not in state["flags"]:
        marcar("ritual")

        print("""
🔮 NOVA HABILIDADE

Você aprendeu a reconhecer os símbolos
da antiga casa.

Algumas passagens poderão ser abertas.
""")


# ============================================================
# EXAMINAR ITEM
# ============================================================

def examinar_item(item):

    if not possui(item):
        print(f"\nVocê não possui {item}.")
        return

    textos = {

        "Caderno Rasgado": """
O caderno está quase destruído.

As poucas páginas restantes falam sobre
uma casa construída sobre algo chamado:

"O Coração Adormecido."

Uma anotação chama sua atenção:

"Não desperte aquilo que lembra seu nome."
""",

        "Lanterna": """
A lanterna é velha, mas estranhamente
continua funcionando.

Na parte inferior existe uma pequena inscrição:

"A luz revela o caminho.
Mas também revela quem está olhando."
""",

        "Chave de Bronze": """
A chave possui um símbolo de olho.

Quando você a aproxima da luz,
o metal parece formar pequenas letras:

"ABRA SOMENTE QUANDO ELE DORMIR."
""",

        "Página Rasgada": """
A página possui uma única frase:

"Quando as luzes morrerem,
não respire."
""",

        "Boneca Antiga": """
A boneca possui cabelos pretos.

Você percebe que existe algo escrito
na parte de trás de sua cabeça:

"Ela sabe o caminho."
""",

        "Livro Antigo": """
O livro descreve pessoas que desapareceram
na região.

Todas tinham uma coisa em comum:

haviam sonhado com a mesma menina.
""",

        "Pedra Negra": """
A pedra parece absorver a luz.

Quando você segura o objeto,
escuta uma voz distante:

"Um."

Depois:

"Dois."

E então:

"Três."
""",

        "Memória Fragmentada": """
A memória mostra uma floresta.

Você está segurando a mão de uma criança.

Alguém grita seu nome.

Depois tudo fica vermelho.
""",

        "Fotografia Antiga": """
Na fotografia existe você.

Ao seu lado está a menina.

Atrás de vocês existe uma criatura.

Mas ela não parece ameaçadora.

Parece estar protegendo vocês.
""",

        "Medalha": """
A medalha possui o símbolo de uma mão.

Na parte de trás está gravado:

"PARA QUEM ESCOLHER FICAR."
""",

        "Pingente": """
O pingente possui uma pequena pedra azul.

Quando você segura o objeto,
uma lembrança surge:

"Não deixe ele acordar."
""",

        "Mapa Antigo": """
O mapa mostra a floresta.

No centro existe um ponto vermelho.

Ao lado está escrita uma palavra:

"ORIGEM."
""",

        "Memória Completa": """
Agora você se lembra.

A casa não era uma prisão para você.

Era uma prisão criada por você.

E a criatura...

era parte de você.
""",

        "Chave da Porta": """
Uma pequena chave.

O símbolo da porta está gravado nela.

Você sente que ela pertence a algum lugar
muito importante.
"""
    }

    if item in textos:
        print(textos[item])
    else:
        print("\nVocê observa o objeto cuidadosamente.")
        print("Não parece haver mais nada para descobrir.")


def menu_itens():

    if not state["inv"]:
        print("\n🎒 Seu inventário está vazio.")
        return

    print("\n🎒 INVENTÁRIO")

    for i, item in enumerate(state["inv"], 1):
        print(f"{i} - {item}")

    print("\n0 - Voltar")

    escolha = input("\nQual item deseja examinar? ").strip()

    if escolha == "0":
        return

    if escolha.isdigit():
        numero = int(escolha)

        if 1 <= numero <= len(state["inv"]):
            examinar_item(state["inv"][numero - 1])
            pausa()


# ============================================================
# STATUS
# ============================================================

def mostrar_status():

    print("""
============================================================
                         STATUS
============================================================
""")

    print(f"❤️ Vida: {state['vida']}/{state['vida_max']}")
    print(f"✨ XP: {state['xp']}")
    print(f"🎒 Itens: {len(state['inv'])}")

    if state["inv"]:
        for item in state["inv"]:
            print(f"   • {item}")

    print("============================================================")


# ============================================================
# MENU DURANTE O JOGO
# ============================================================

def menu_jogador():

    while True:

        print("""
------------------------------------------------------------
Você pode:

1 - Continuar a história
2 - Ver status
3 - Examinar um item
------------------------------------------------------------
""")

        op = input("O que você faz? ").strip()

        if op == "1":
            return

        elif op == "2":
            mostrar_status()
            pausa()

        elif op == "3":
            menu_itens()

        else:
            print("\n⚠️ Escolha inválida.")


# ============================================================
# FASE 1
# ============================================================

def fase_1():

    titulo(1, "O Despertar")

    print("""
Você acorda no chão.

A primeira coisa que sente é frio.

A segunda é dor.

A terceira...

é que alguém está respirando perto de você.

Você abre os olhos.

Pedra.

Poeira.

Madeira velha.

Você tenta se lembrar de onde está.

Nada.

Sua memória é como uma parede completamente branca.

À sua frente existe uma porta entreaberta.

À esquerda existe um armário.

E atrás de você existe um corredor escuro.

Então você escuta:

toc...

toc...

toc...

Alguma coisa está batendo dentro da parede.

Você se levanta.

Seu corpo ainda está fraco.

Uma frase surge na sua mente:

"Nunca siga os sussurros."

Você não sabe quem disse isso.

Mas tem certeza de que já ouviu antes.
""")

    menu_jogador()

    op = escolher("""
Você olha para o armário.

Depois para a porta.

Você pensa consigo mesmo:

"Se eu entrar naquele corredor sem saber nada,
posso estar entrando direto na boca do lobo."

Mas ficar parado também parece uma péssima ideia.

O que você decide?

1 - Examinar o armário.
2 - Abrir imediatamente a porta.
3 - Procurar uma saída no corredor.

Escolha: """, ["1", "2", "3"])

    if op == "1":

        ganhar_xp(10)

        print("""
Você se aproxima do armário.

A madeira parece prestes a desmanchar.

Dentro encontra um caderno rasgado.

A primeira página diz:

"Se você acordou novamente,
então falhou outra vez."

Você não entende.

Mas guarda o caderno.
""")

        pegar("Caderno Rasgado")

        return "fase_2"

    elif op == "2":

        ganhar_xp(5)

        print("""
Você decide não perder tempo.

Empurra a porta.

O corredor está vazio.

Você dá um passo.

Depois outro.

Atrás de você...

a porta fecha sozinha.

Você continua.
""")

        marcar("porta_aberta")

        return "fase_3"

    else:

        ganhar_xp(15)

        print("""
Você entra no corredor.

Depois de alguns metros encontra
uma pequena corrente presa na parede.

Ao puxá-la...

uma passagem secreta se abre.

Você acaba de encontrar um caminho
que provavelmente não deveria existir.
""")

        pegar("Fragmento de Corrente")

        return "fase_3"


# ============================================================
# FASE 2
# ============================================================

def fase_2():

    titulo(2, "O Armário")

    print("""
Você abre completamente o armário.

Dentro existem três coisas:

uma lanterna;

uma pequena chave de bronze;

e o caderno rasgado que você encontrou.

Você segura a lanterna.

Ela parece funcionar.

Depois olha para a chave.

O símbolo nela parece um olho.

Por algum motivo...

seu coração acelera.

Você pensa:

"Por que uma chave faria meu corpo lembrar
de alguma coisa que minha cabeça esqueceu?"

Um barulho vem do corredor.

CLANG!

Você congela.

Depois escuta uma voz muito baixa:

"Escolha."

Você olha para os objetos.
""")

    menu_jogador()

    op = escolher("""
Você respira fundo.

"Se eu levar a lanterna, pelo menos consigo enxergar."

Você olha para a chave.

"Mas talvez ela seja exatamente o que eu preciso."

Então percebe que não pode carregar tudo.

O que você escolhe?

1 - Levar a lanterna.
2 - Levar a chave.
3 - Levar o caderno e não tocar nos outros objetos.
4 - Arriscar e levar lanterna e chave.

Escolha: """, ["1", "2", "3", "4"])

    if op == "1":

        pegar("Lanterna")
        ganhar_xp(10)

    elif op == "2":

        pegar("Chave de Bronze")
        ganhar_xp(15)

    elif op == "3":

        pegar("Caderno Rasgado")
        ganhar_xp(15)

    else:

        pegar("Lanterna")
        pegar("Chave de Bronze")
        ganhar_xp(25)

        print("""
Você coloca os dois objetos na mochila.

No instante em que faz isso...

o corredor fica completamente silencioso.

Até o som da sua própria respiração desaparece.

Então o caderno cai sozinho no chão.

Uma página se abre.

Está escrito:

"Ele sabe."
""")

    marcar("armario_explorado")

    pausa()

    return "fase_3"


# ============================================================
# FASE 3
# ============================================================

def fase_3():

    titulo(3, "O Corredor")

    print("""
O corredor parece maior do que deveria.

Você caminha.

Um passo.

Dois.

Três.

A cada passo, o som ecoa por tempo demais.

Então você percebe marcas no chão.

São marcas de unhas.

Alguém tentou fugir dali.

Você encontra três portas.

A primeira possui um espelho quebrado.

A segunda possui um relógio.

A terceira está completamente escura.

Você aproxima o ouvido.

Da porta escura vem uma voz infantil:

"Você demorou."

Seu coração dispara.

A voz continua:

"Eu estava esperando você."

Você sente que conhece aquela voz.

Mas não consegue lembrar de onde.
""")

    menu_jogador()

    op = escolher("""
Você pensa:

"Se essa voz realmente me conhece,
talvez ela saiba quem eu sou."

Mas outra parte de você responde:

"Ou talvez ela queira que você pense isso."

Qual porta você escolhe?

1 - A porta do espelho.
2 - A porta do relógio.
3 - A porta escura.
4 - Voltar para a sala inicial.

Escolha: """, ["1", "2", "3", "4"])

    if op == "1":

        ganhar_xp(15)
        return "fase_4"

    elif op == "2":

        ganhar_xp(10)
        return "fase_4"

    elif op == "3":

        ganhar_xp(20)
        marcar("menina_encontrada")
        return "fase_4"

    else:

        print("""
Você volta.

Mas quando chega à sala...

a porta desapareceu.

Você olha para trás.

O corredor agora é o único caminho.
""")

        ganhar_xp(20)
        return "fase_4"


# ============================================================
# FASE 4
# ============================================================

def fase_4():

    titulo(4, "O Espelho")

    print("""
A sala está vazia.

Existe apenas uma mesa.

Uma cadeira.

E um espelho enorme.

Você se aproxima.

Seu reflexo aparece.

Por alguns segundos, tudo parece normal.

Então você percebe.

O reflexo não está imitando você.

Ele está olhando para alguma coisa
atrás do seu ombro.

Você lentamente vira a cabeça.

Nada.

Quando olha novamente...

o reflexo está sorrindo.

Você não está.

Ele coloca a mão no vidro.

E escreve:

"VOCÊ JÁ ESTEVE AQUI."

Seu estômago se contrai.

Você olha para suas próprias mãos.

Por um segundo...

elas parecem pertencer a outra pessoa.
""")

    menu_jogador()

    op = escolher("""
Você sabe que precisa fazer alguma coisa.

O espelho parece esconder uma resposta.

Mas continuar olhando talvez seja perigoso.

O que você faz?

1 - Tocar o espelho.
2 - Quebrar o espelho.
3 - Procurar alguma coisa na mesa.
4 - Ignorar o espelho e sair.

Escolha: """, ["1", "2", "3", "4"])

    if op == "1":

        ganhar_xp(25)

        print("""
Você toca o espelho.

Uma memória invade sua cabeça.

Uma floresta.

Uma criança.

Você segurando a mão dela.

E uma voz:

"Prometa que não vai me esquecer."

Você solta o espelho.

Está tremendo.
""")

        state["memorias"].append("A promessa")
        return "fase_5"

    elif op == "2":

        if perder_vida():
            return "fim"

        ganhar_xp(20)

        print("""
Você pega a cadeira e atinge o espelho.

CRAAASH!

Os pedaços caem.

Atrás do espelho existe uma passagem.

Mas entre os cacos...

há uma mão.

Ela tenta alcançar seu rosto.

Você corre.
""")

        return "fase_5"

    elif op == "3":

        ganhar_xp(15)

        print("""
Na gaveta da mesa você encontra
uma página antiga.

Ela diz:

"Quando ele perguntar seu nome,
não responda."

Você guarda a página.
""")

        pegar("Página Rasgada")

        return "fase_5"

    else:

        ganhar_xp(10)

        print("""
Você decide que não quer descobrir.

Sai da sala.

Mas antes de fechar a porta,
escuta o reflexo sussurrar:

"Covarde."

Você não olha para trás.
""")

        return "fase_5"


# ============================================================
# FASE 5
# ============================================================

def fase_5():

    titulo(5, "A Sala do Relógio")

    print("""
O relógio marca 03:17.

TIC.

TAC.

TIC.

TAC.

Você olha para o ponteiro.

Ele para.

Então começa a andar para trás.

03:16.

03:15.

03:14.

Seu corpo inteiro arrepia.

Uma frase aparece lentamente na parede,
como se estivesse sendo escrita por uma mão invisível:

"QUANDO CHEGAR A ZERO,
ELE VAI ACORDAR."

O relógio continua.

03:13.

Você olha ao redor.

Existe uma mesa.

Uma porta.

E uma pequena caixa.

A caixa possui um símbolo de olho.
""")

    menu_jogador()

    op = escolher("""
Você fala consigo mesmo:

"Se eu deixar o relógio continuar,
alguma coisa pode acordar."

Você olha para a caixa.

"Talvez exista uma forma de impedir isso."

Então escuta um ruído atrás da porta.

Você precisa decidir.

1 - Abrir a caixa.
2 - Tentar parar o relógio.
3 - Abrir a porta.
4 - Procurar outra saída.

Escolha: """, ["1", "2", "3", "4"])

    if op == "1":

        if possui("Chave de Bronze"):

            ganhar_xp(30)

            print("""
Você coloca a chave na caixa.

CLIQUE.

A tampa se abre.

Dentro existe uma pedra negra.

Ela parece absorver a luz da sala.

Você sente que já segurou aquela pedra antes.

Muito antes.
""")

            pegar("Pedra Negra")

        else:

            ganhar_xp(15)

            print("""
Você tenta abrir a caixa.

Ela não abre.

Mas encontra uma pequena inscrição:

"O olho abre o que a mão não consegue."
""")

    elif op == "2":

        ganhar_xp(25)

        print("""
Você tenta parar o relógio.

Os ponteiros congelam.

Silêncio.

Você sorri.

Então o relógio começa novamente.

Agora está marcando:

00:00.

TUM.

Uma batida vem debaixo do chão.
""")

        marcar("relogio_zero")

    elif op == "3":

        if perder_vida():
            return "fim"

        print("""
Você abre a porta.

Uma criatura passa correndo pelo corredor.

Você não consegue vê-la direito.

Apenas percebe dois olhos.

E uma boca sorrindo.

Ela desaparece.

Você fecha a porta imediatamente.
""")

    else:

        ganhar_xp(20)

        print("""
Atrás da mesa você encontra uma pequena passagem.

Ela leva para baixo.

Você decide seguir.

""")

    pausa()

    return "fase_6"


# ============================================================
# FASE 6
# ============================================================

def fase_6():

    titulo(6, "O Subsolo")

    print("""
A escada desce muito mais do que deveria.

O ar fica frio.

As paredes estão cobertas de símbolos.

Olho.

Mão.

Porta.

Você reconhece os três.

No final existe uma enorme porta de ferro.

No centro dela existe um encaixe.

Parece feito para a chave de bronze.

Você aproxima a mão.

A porta sussurra:

"Você voltou."
""")

    menu_jogador()

    op = escolher("""
Você responde:

"Eu nunca estive aqui."

A porta permanece em silêncio.

Então você escuta uma risada.

Você tem algumas possibilidades.

1 - Usar a Chave de Bronze.
2 - Examinar os símbolos.
3 - Procurar uma passagem lateral.
4 - Bater na porta e perguntar quem está ali.

Escolha: """, ["1", "2", "3", "4"])

    if op == "1":

        if possui("Chave de Bronze"):

            ganhar_xp(30)

            print("""
A chave entra perfeitamente.

CLIQUE.

A porta se abre.

Do outro lado existe um arquivo antigo.
""")

        else:

            perder_vida()

            print("""
Você tenta forçar a porta.

Uma descarga atravessa seu braço.

A porta continua fechada.
""")

    elif op == "2":

        ganhar_xp(25)

        print("""
Você examina os símbolos.

Percebe que eles formam uma sequência:

Olho.

Mão.

Porta.

Você memoriza.
""")

        marcar("simbolos")

    elif op == "3":

        ganhar_xp(20)

        print("""
Você encontra uma rachadura na parede.

Atrás dela existe um túnel.

Você entra.

A passagem parece ter sido feita
recentemente.
""")

    else:

        ganhar_xp(15)

        print("""
Você bate três vezes.

TOC.

TOC.

TOC.

Uma voz responde:

"Você sabe quem eu sou."

Você não responde.
""")

    pausa()

    return "fase_7"


# ============================================================
# FASE 7
# ============================================================

def fase_7():

    titulo(7, "O Arquivo")

    print("""
Centenas de caixas estão empilhadas.

Cada uma possui um nome.

Você passa os dedos pelas etiquetas.

Até encontrar a sua.

Seu nome está escrito ali.

Você abre a caixa.

Dentro existem fotografias.

Todas mostram você.

Em lugares diferentes.

Em épocas diferentes.

E em todas elas...

a menina está presente.
""")

    if possui("Pedra Negra"):
        print("""
A Pedra Negra começa a vibrar.

Uma fotografia fica completamente preta.

Então letras aparecem:

"ELA NÃO É A INIMIGA."
""")

        ganhar_xp(15)

    op = escolher("""
Você pensa:

"Se existem fotografias minhas aqui,
alguém estava me observando."

Você pode:

1 - Ler os documentos.
2 - Procurar fotografias da menina.
3 - Procurar uma saída.
4 - Queimar a caixa.

Escolha: """, ["1", "2", "3", "4"])

    if op == "1":

        ganhar_xp(25)

        print("""
Os documentos contam uma história estranha.

Você era uma das pessoas responsáveis
por estudar a criatura.

Mas depois...

seu nome aparece como:

"SUJEITO PRINCIPAL."

Você fecha o documento.
""")

        pegar("Documento Antigo")

    elif op == "2":

        ganhar_xp(30)

        print("""
Você encontra uma fotografia da menina.

Atrás está escrito:

"Ela nasceu aqui."

Você sente uma dor na cabeça.
""")

        state["memorias"].append("A menina")

    elif op == "3":

        ganhar_xp(15)

        print("""
Atrás de uma estante existe uma passagem.
""")

    else:

        perder_vida()

        print("""
Você risca um fósforo.

O fogo sobe rapidamente.

Mas no meio das chamas
você vê dezenas de olhos.

Você apaga o fogo.
""")

    pausa()

    return "fase_8"


# ============================================================
# FASE 8
# ============================================================

def fase_8():

    titulo(8, "A Enfermaria")

    print("""
Você entra em uma antiga enfermaria.

As camas estão vazias.

Mas uma delas possui um monitor funcionando.

BIP...

BIP...

BIP...

O monitor mostra seus próprios sinais vitais.

Você toca na tela.

O número muda.

Agora mostra:

"VOCÊ ESTÁ DORMINDO."

Você recua.

Atrás da cortina existe uma pessoa.

Ela respira lentamente.

Você escuta:

"Não abra."

""")

    op = escolher("""
Você segura a respiração.

A voz continua:

"Se abrir a cortina,
vai descobrir quem você era."

Você pensa:

"Talvez eu precise descobrir."

O que faz?

1 - Abrir a cortina.
2 - Procurar medicamentos.
3 - Desligar o monitor.
4 - Sair.

Escolha: """, ["1", "2", "3", "4"])

    if op == "1":

        ganhar_xp(30)

        print("""
Você abre a cortina.

Não há ninguém.

Apenas uma cadeira.

Sobre ela existe um jaleco.

No bolso está seu nome.
""")

        pegar("Jaleco Antigo")

    elif op == "2":

        pegar("Kit Médico")
        recuperar_vida()
        ganhar_xp(20)

    elif op == "3":

        ganhar_xp(25)

        print("""
Você desliga o monitor.

O som para.

Por três segundos...

silêncio.

Então todos os outros monitores da sala
ligam ao mesmo tempo.

BIP.

BIP.

BIP.
""")

    else:

        ganhar_xp(10)

        print("""
Você sai.

Quando fecha a porta,
ouve a voz:

"Você sempre foge."
""")

    pausa()

    return "fase_9"


# ============================================================
# FASE 9
# ============================================================

def fase_9():

    titulo(9, "A Capela")

    print("""
Você encontra uma pequena capela.

Existe uma vela acesa no altar.

Você não a acendeu.

Atrás do altar existe uma pintura.

Ela mostra uma criatura enorme.

Ao lado dela...

uma criança.

E atrás das duas...

você.

Uma frase está escrita:

"TRÊS COISAS ABRIRÃO A PORTA."

Olho.

Mão.

Porta.

Você lembra dos símbolos.
""")

    if tem_flag("leitura_basica"):

        print("""
Como sua experiência aumentou,
você percebe letras escondidas
embaixo da pintura:

"Não confie no primeiro caminho."
""")

        ganhar_xp(10)

    op = escolher("""
Você observa o altar.

A capela parece esconder alguma coisa.

O que você faz?

1 - Examinar a pintura.
2 - Examinar o altar.
3 - Procurar símbolos.
4 - Apagar a vela.

Escolha: """, ["1", "2", "3", "4"])

    if op == "1":

        ganhar_xp(25)

        pegar("Símbolo Desenhado")

    elif op == "2":

        ganhar_xp(20)

        print("""
Você encontra uma pequena caixa.

Ela possui um símbolo de olho.

Se você possui a chave...

talvez consiga abrir.
""")

        if possui("Chave de Bronze"):

            pegar("Pedra Azul")
            ganhar_xp(20)

    elif op == "3":

        ganhar_xp(30)

        print("""
Você encontra três símbolos escondidos.

Olho.

Mão.

Porta.

Agora sabe que a ordem importa.
""")

        marcar("ordem_simbolos")

    else:

        if perder_vida():
            return "fim"

        print("""
Você apaga a vela.

Tudo fica escuro.

Uma voz aparece ao seu lado:

"Agora você pode me ver."

Você não vê ninguém.

Mas sente uma mão tocar seu ombro.
""")

    pausa()

    return "fase_10"


# ============================================================
# FASE 10
# ============================================================

def fase_10():

    titulo(10, "A Biblioteca")

    print("""
A biblioteca parece não ter fim.

Livros ocupam as paredes.

Você encontra três volumes sobre uma mesa.

O primeiro fala sobre a casa.

O segundo fala sobre a criatura.

O terceiro não possui título.

Você toca o terceiro.

Ele abre sozinho.

A primeira frase diz:

"Você já leu isto antes."

A segunda:

"Você simplesmente não lembra."

""")

    op = escolher("""
Você olha para os três livros.

"Se eu ler sobre a criatura,
talvez descubra como sobreviver."

Você toca o livro sem título.

"Mas talvez minhas próprias memórias
sejam a verdadeira resposta."

O que você lê?

1 - A história da casa.
2 - O livro sobre a criatura.
3 - O livro sem título.
4 - Nenhum. Procurar outra saída.

Escolha: """, ["1", "2", "3", "4"])

    if op == "1":

        ganhar_xp(20)

        print("""
A casa foi construída há mais de cem anos.

Mas os registros dizem que ela
já existia antes da construção.

Como se estivesse esperando alguém.
""")

    elif op == "2":

        ganhar_xp(30)

        print("""
Você descobre uma regra:

"A criatura não consegue enxergar
quem permanece imóvel."

Mas existe outra frase:

"Ela consegue enxergar
quem lembra."
""")

        pegar("Conhecimento da Criatura")

    elif op == "3":

        ganhar_xp(40)

        print("""
As páginas começam a mudar.

Você vê uma floresta.

Uma casa.

A menina.

E você.

Você está segurando uma tocha.

Depois...

fogo.

Você solta o livro.
""")

        pegar("Memória Fragmentada")
        state["memorias"].append("O incêndio")

    else:

        ganhar_xp(15)

        print("""
Atrás da estante existe uma porta.

Você abre.

Uma escada sobe.
""")

    pausa()

    return "fase_11"


# ============================================================
# FASE 11
# ============================================================

def fase_11():

    titulo(11, "A Floresta")

    print("""
A escada termina.

Mas não existe mais torre.

Você está em uma floresta.

Árvores enormes cobrem o céu.

A lua mal consegue atravessar os galhos.

Você olha para trás.

A entrada desapareceu.

Uma placa está presa em uma árvore:

"NÃO CONFIE NA LUZ."

À esquerda existem pequenas luzes azuis.

À direita existe escuridão total.

Você escuta a menina:

"Eu escolheria a luz."

Depois silêncio.

Você olha para a placa novamente.
""")

    op = escolher("""
Você pensa:

"Se ela quer que eu escolha a luz,
talvez seja justamente o que eu não deveria fazer."

O que você decide?

1 - Seguir as luzes.
2 - Entrar na escuridão.
3 - Examinar a placa.
4 - Chamar pela menina.

Escolha: """, ["1", "2", "3", "4"])

    if op == "1":

        ganhar_xp(15)

        print("""
As luzes começam a se afastar.

Você segue.

E segue.

Até perceber que está andando
em círculos.
""")

    elif op == "2":

        ganhar_xp(25)

        print("""
Você entra na escuridão.

Depois de alguns metros,
seus olhos começam a se adaptar.

Você vê marcas profundas nas árvores.

Algo enorme passou por ali.
""")

    elif op == "3":

        ganhar_xp(20)

        pegar("Pista da Floresta")

    else:

        ganhar_xp(30)

        print("""
Você grita:

"Quem é você?"

A menina responde de longe:

"Você já sabe."
""")

    pausa()

    return "fase_12"


# ============================================================
# FASE 12
# ============================================================

def fase_12():

    titulo(12, "A Cabana")

    print("""
Uma pequena cabana aparece entre as árvores.

A porta está aberta.

Dentro existem desenhos.

Todos mostram uma criatura.

Mas em vários desenhos ela aparece
ao lado da menina.

Sobre a mesa existe uma fotografia.

Você pega.

É você.

Ao lado da menina.

No verso:

"ANTES DO PRIMEIRO SONHO."

Você sente uma lembrança surgir.
""")

    op = escolher("""
Existe um barulho no andar de cima.

Você olha para as escadas.

A cabana parece estar esperando
que você faça alguma coisa.

1 - Subir.
2 - Examinar a fotografia.
3 - Procurar algo na lareira.
4 - Sair da cabana.

Escolha: """, ["1", "2", "3", "4"])

    if op == "1":

        ganhar_xp(25)

        print("""
No andar superior existe uma porta trancada.

Atrás dela alguém está respirando.
""")

    elif op == "2":

        ganhar_xp(30)
        pegar("Fotografia Antiga")

    elif op == "3":

        ganhar_xp(20)
        pegar("Medalha")

    else:

        ganhar_xp(10)

        print("""
Você sai.

A porta fecha sozinha.

Quando olha para trás...

a cabana não existe mais.
""")

    pausa()

    return "fase_13"


# ============================================================
# FASE 13
# ============================================================

def fase_13():

    titulo(13, "O Porão")

    print("""
Atrás da lareira existe uma passagem.

Ela leva a um porão.

Correntes estão presas nas paredes.

No centro existe uma cadeira.

Sobre ela existe uma frase:

"ELE NÃO NASCEU MONSTRO."

Você encontra um baú.

Três fechaduras.

Olho.

Mão.

Porta.

Você lembra dos símbolos da torre.
""")

    op = escolher("""
Você se aproxima do baú.

"Se eu conseguir abrir isso,
talvez descubra a verdade."

Mas talvez o baú seja uma armadilha.

O que você faz?

1 - Tentar abrir.
2 - Procurar a chave.
3 - Examinar as fechaduras.
4 - Ignorar o baú.

Escolha: """, ["1", "2", "3", "4"])

    if op == "1":

        if possui("Chave de Bronze") and possui("Medalha"):

            ganhar_xp(40)

            print("""
Você usa a chave.

Depois a medalha.

Duas fechaduras abrem.

A terceira permanece fechada.

Dentro existe uma página:

"Quando ele lembrar quem era,
a casa deixará de existir."
""")

            pegar("Página do Baú")

        else:

            if perder_vida():
                return "fim"

            print("""
Uma descarga atravessa seu corpo.

Você cai.

O baú permanece fechado.
""")

    elif op == "2":

        ganhar_xp(20)
        pegar("Chave Negra")

    elif op == "3":

        ganhar_xp(30)

        print("""
Você percebe que as fechaduras
não são mecânicas.

Elas reagem à memória.

Você precisa lembrar
antes de conseguir abrir.
""")

        marcar("fechaduras_entendidas")

    else:

        ganhar_xp(15)

        print("""
Você decide não tocar.

Atrás das correntes existe uma passagem.
""")

    pausa()

    return "fase_14"


# ============================================================
# FASE 14
# ============================================================

def fase_14():

    titulo(14, "O Túnel")

    print("""
O túnel é estreito.

As paredes parecem pulsar.

Você coloca a mão em uma delas.

Está quente.

Você retira imediatamente.

Então escuta uma respiração.

Atrás de você.

A mesma respiração do espelho.

Você não olha.

Continua andando.

O túnel se divide.

Um caminho sobe.

Outro desce.

Um terceiro continua reto.
""")

    op = escolher("""
Você pensa:

"Se eu subir, talvez encontre uma saída."

"Se eu descer, talvez encontre a origem."

"Se continuar reto, talvez encontre respostas."

Qual caminho você escolhe?

1 - Subir.
2 - Descer.
3 - Continuar reto.

Escolha: """, ["1", "2", "3"])

    if op == "1":

        ganhar_xp(20)
        return "fase_15"

    elif op == "2":

        ganhar_xp(30)
        return "fase_16"

    else:

        ganhar_xp(25)
        return "fase_15"


# ============================================================
# FASE 15
# ============================================================

def fase_15():

    titulo(15, "As Máquinas")

    print("""
Uma enorme sala mecânica.

Tubos.

Engrenagens.

Correntes.

Tudo continua funcionando
sem eletricidade.

No centro existe uma máquina.

Três alavancas:

VERMELHA.

AZUL.

PRETA.

Uma frase está gravada acima:

"UMA ABRE."

"UMA FECHA."

"UMA ACORDA."

Você escuta algo se aproximando
pelos tubos.

""")

    op = escolher("""
Você olha para as três alavancas.

"Se eu escolher errado,
talvez não tenha uma segunda chance."

Qual você puxa?

1 - Vermelha.
2 - Azul.
3 - Preta.
4 - Não tocar em nenhuma.

Escolha: """, ["1", "2", "3", "4"])

    if op == "1":

        ganhar_xp(30)

        print("""
A alavanca vermelha desce.

As máquinas param.

Uma porta abre.
""")

    elif op == "2":

        ganhar_xp(25)

        print("""
A alavanca azul desce.

Uma comporta fecha atrás de você.

Alguma coisa bate contra ela.

BANG!

Você ganhou tempo.
""")

    elif op == "3":

        if perder_vida():
            return "fim"

        ganhar_xp(35)

        print("""
A alavanca preta desce.

Tudo fica silencioso.

Então as máquinas despertam.

Uma descarga atravessa a sala.

Quando você se levanta,
há uma marca preta na sua mão.
""")

        marcar("marca_preta")

    else:

        ganhar_xp(20)

        print("""
Você decide não tocar.

Uma porta lateral se abre sozinha.

Talvez a máquina estivesse
esperando justamente por isso.
""")

    pausa()

    return "fase_16"


# ============================================================
# FASE 16
# ============================================================

def fase_16():

    titulo(16, "A Cripta")

    print("""
A porta de pedra leva a uma cripta.

Dezenas de túmulos.

Todos possuem nomes.

Até você encontrar um sem nome.

Sobre ele:

"PARA AQUELE QUE VOLTAR."

A pedra se move.

Dentro existe um pingente.

Quando você toca...

uma memória.

A menina está chorando.

Você segura a mão dela.

Uma voz diz:

"Não deixe ele acordar."

Você pergunta:

"Quem?"

A memória termina.
""")

    op = escolher("""
Você sente que o pingente
está ligado às suas memórias.

O que você faz?

1 - Pegar o pingente.
2 - Forçar a memória.
3 - Fechar o túmulo.
4 - Procurar outro túmulo.

Escolha: """, ["1", "2", "3", "4"])

    if op == "1":

        pegar("Pingente")
        ganhar_xp(30)

    elif op == "2":

        ganhar_xp(40)

        print("""
Você força a lembrança.

Agora consegue ouvir a frase completa:

"Não deixe ele acordar...
porque quando ele acordar,
você também vai acordar."

Você não entende.
""")

        state["memorias"].append("O despertar")

    elif op == "3":

        ganhar_xp(15)

        print("""
Você fecha o túmulo.

Uma voz sussurra:

"Você sempre fecha a porta tarde demais."
""")

    else:

        ganhar_xp(20)

        print("""
Outro túmulo possui uma fotografia sua.

Você não toca nela.
""")

    pausa()

    return "fase_17"


# ============================================================
# FASE 17
# ============================================================

def fase_17():

    titulo(17, "O Lago Negro")

    print("""
A cripta termina em uma caverna.

No centro existe um lago.

A água é completamente negra.

Não existe reflexo.

Nem mesmo o seu.

Do outro lado existe uma ponte quebrada.

Ao lado existe um barco.

A menina aparece do outro lado.

Ela olha para você.

"Não entre na água."

Então desaparece.
""")

    op = escolher("""
Você olha para o lago.

"Se ela disse para não entrar,
talvez exista uma razão."

Como você atravessa?

1 - Usar o barco.
2 - Reconstruir a ponte.
3 - Entrar na água.
4 - Procurar outro caminho.

Escolha: """, ["1", "2", "3", "4"])

    if op == "1":

        ganhar_xp(25)

        print("""
Você entra no barco.

TOC.

Algo bate no fundo.

TOC.

Você continua remando.
""")

    elif op == "2":

        ganhar_xp(35)

        print("""
Você usa pedaços de madeira.

Depois de algum tempo,
consegue atravessar.
""")

    elif op == "3":

        if perder_vida():
            return "fim"

        ganhar_xp(30)

        print("""
Você entra na água.

Algo segura sua perna.

Você consegue escapar.

Mas uma marca ficou em sua pele.
""")

        marcar("marca_lago")

    else:

        ganhar_xp(20)

        print("""
Você encontra uma pequena passagem
atrás de uma formação rochosa.
""")

    pausa()

    return "fase_18"


# ============================================================
# FASE 18
# ============================================================

def fase_18():

    titulo(18, "A Aldeia Vazia")

    print("""
Do outro lado existe uma aldeia.

Todas as casas estão vazias.

Portas abertas.

Janelas quebradas.

Nenhuma pessoa.

No centro existe uma estátua.

A criatura está ajoelhada.

Você olha para a base.

Está escrito:

"ELE FOI O PRIMEIRO."

Uma mulher aparece.

Ela olha diretamente para você.

E diz:

"Você finalmente voltou."

Você pergunta:

"Quem é você?"

Ela responde:

"Alguém que você esqueceu."
""")

    op = escolher("""
Você sente que conhece aquela mulher.

O que faz?

1 - Conversar com ela.
2 - Examinar a estátua.
3 - Seguir a mulher.
4 - Ignorá-la.

Escolha: """, ["1", "2", "3", "4"])

    if op == "1":

        ganhar_xp(40)

        print("""
A mulher olha para você.

"Você não se lembra de mim."

Você pergunta:

"Quem é você?"

Ela responde:

"Sua mãe."

Antes que você consiga responder,
ela desaparece.
""")

        pegar("Memória da Mãe")

    elif op == "2":

        ganhar_xp(30)

        print("""
Na base da estátua existem três símbolos.

Olho.

Mão.

Porta.

Atrás deles existe uma frase:

"Somente aquele que lembrar poderá abrir."
""")

    elif op == "3":

        ganhar_xp(35)

        print("""
Você segue a mulher.

Ela entra em uma casa.

Quando você entra...

ela desapareceu.

Mas existe uma porta aberta.
""")

    else:

        ganhar_xp(15)

        print("""
Você ignora a mulher.

Ela diz:

"Você sempre faz isso."
""")

    pausa()

    return "fase_19"


# ============================================================
# FASE 19
# ============================================================

def fase_19():

    titulo(19, "A Casa Abandonada")

    print("""
Você entra na casa.

Ela parece familiar.

Muito familiar.

Você encontra um quarto infantil.

Uma cama.

Brinquedos.

Desenhos.

E uma caixa de música.

Você abre.

A melodia começa.

É a música que sua mãe cantava.

Uma memória aparece.

Você está segurando a mão da menina.

Ela diz:

"Promete?"

Você responde:

"Prometo."

Depois...

a criatura aparece.

Você não sente medo.

Sente tristeza.
""")

    op = escolher("""
Você percebe que essa casa
guarda parte da sua memória.

O que você faz?

1 - Continuar ouvindo a música.
2 - Procurar seus antigos pertences.
3 - Procurar a menina.
4 - Sair imediatamente.

Escolha: """, ["1", "2", "3", "4"])

    if op == "1":

        ganhar_xp(40)

        pegar("Memória Recuperada")

        print("""
A música termina.

Agora você lembra:

Você não foi levado para aquela casa.

Você foi até ela.
""")

    elif op == "2":

        ganhar_xp(30)

        pegar("Chave da Porta")

        print("""
Você encontra uma chave.

O símbolo da porta está gravado nela.
""")

    elif op == "3":

        ganhar_xp(35)

        print("""
A menina aparece no corredor.

Ela olha para você.

"Você prometeu que voltaria."

Você responde:

"Eu voltei."

Ela sorri.
""")

        marcar("promessa_relembrada")

    else:

        ganhar_xp(15)

        print("""
Você tenta sair.

A porta não abre.

A menina sussurra:

"Você ainda está fugindo."
""")

    pausa()

    return "fase_20"


# ============================================================
# FASE 20
# ============================================================

def fase_20():

    titulo(20, "O Corredor dos Espelhos")

    print("""
Um corredor inteiro está coberto por espelhos.

Cada um mostra uma versão sua.

Em um você está velho.

Em outro está morto.

Em outro...

você é a criatura.

O reflexo da criatura olha diretamente
para você.

E diz:

"Você sabe quem eu sou."

Três espelhos se destacam.

Passado.

Presente.

Futuro.
""")

    op = escolher("""
Você precisa escolher uma memória.

Qual espelho encara?

1 - O passado.
2 - O presente.
3 - O futuro.
4 - O espelho onde você é a criatura.

Escolha: """, ["1", "2", "3", "4"])

    if op == "1":

        ganhar_xp(40)

        print("""
Você vê o passado.

Você e a menina tentaram impedir
a criatura de acordar.

Falharam.

Então você apagou suas próprias memórias.
""")

    elif op == "2":

        ganhar_xp(30)

        print("""
Você vê o presente.

A criatura está atrás de você.

Você se vira.

Nada.

Quando olha novamente,
o reflexo desapareceu.
""")

    elif op == "3":

        ganhar_xp(45)

        print("""
Você vê o futuro.

A casa está em chamas.

A menina está parada diante dela.

Você segura uma porta aberta.

Existem vários finais.
""")

    else:

        ganhar_xp(50)

        print("""
Você encara a criatura.

Ela encara você.

Por alguns segundos,
vocês são exatamente iguais.

Então ela diz:

"Eu sou o que você deixou para trás."

""")

        marcar("verdade_criatura")

    pausa()

    return "fase_21"


# ============================================================
# FASE 21
# ============================================================

def fase_21():

    titulo(21, "O Observatório")

    print("""
No topo de uma montanha existe
um antigo observatório.

Um telescópio aponta para a lua.

Você olha através dele.

Não vê a lua.

Vê a casa.

A mesma casa onde tudo começou.

A menina está diante dela.

A criatura está ao lado.

Você percebe:

ela não está perseguindo a menina.

Está protegendo-a.

Então a criatura levanta a cabeça.

Mesmo a quilômetros dali...

ela olha diretamente para você.
""")

    op = escolher("""
Você sente que o observatório
pode revelar a verdade.

O que você faz?

1 - Continuar observando.
2 - Procurar registros.
3 - Destruir o telescópio.
4 - Procurar o caminho até a casa.

Escolha: """, ["1", "2", "3", "4"])

    if op == "1":

        ganhar_xp(35)

        print("""
A criatura levanta a mão.

Ela aponta para o centro da floresta.
""")

    elif op == "2":

        ganhar_xp(30)

        pegar("Mapa Antigo")

        print("""
Você encontra um mapa.

No centro existe uma palavra:

ORIGEM.
""")

    elif op == "3":

        if perder_vida():
            return "fim"

        ganhar_xp(40)

        print("""
Você destrói o telescópio.

Uma explosão de energia atravessa a sala.

A criatura agora sabe exatamente onde você está.
""")

    else:

        ganhar_xp(35)

        print("""
Você encontra um mapa antigo.

O caminho leva ao coração da floresta.
""")

    pausa()

    return "fase_22"


# ============================================================
# FASE 22
# ============================================================

def fase_22():

    titulo(22, "O Coração da Floresta")

    print("""
Você chega ao centro da floresta.

As árvores formam um círculo perfeito.

No centro existe uma árvore enorme.

Ela pulsa.

Como um coração.

Você toca o tronco.

Uma voz surge dentro da sua cabeça:

"Você voltou."

Você reconhece a voz.

É a criatura.

A árvore começa a abrir.

Dentro existe uma passagem.
""")

    op = escolher("""
Você sente que está muito perto da verdade.

O que faz?

1 - Entrar na árvore.
2 - Perguntar quem é a criatura.
3 - Procurar a menina.
4 - Destruir a árvore.

Escolha: """, ["1", "2", "3", "4"])

    if op == "1":

        ganhar_xp(35)

        print("""
Você entra.

A passagem fecha atrás de você.

Você sente que está caminhando
dentro da própria memória.
""")

    elif op == "2":

        ganhar_xp(45)

        print("""
Você pergunta:

"Quem é você?"

A resposta vem imediatamente:

"Eu sou você."
""")

        pegar("Verdade")

    elif op == "3":

        ganhar_xp(35)

        print("""
A menina aparece.

Ela segura sua mão.

"Agora você precisa escolher
quem vai sair daqui."
""")

        marcar("menina_coracao")

    else:

        if perder_vida():
            return "fim"

        print("""
Você tenta destruir a árvore.

Uma onda de energia atravessa seu corpo.

A árvore permanece intacta.
""")

    pausa()

    return "fase_23"


# ============================================================
# FASE 23
# ============================================================

def fase_23():

    titulo(23, "A Origem")

    print("""
Você entra em uma enorme sala subterrânea.

No centro existe uma criatura.

Agora você consegue vê-la claramente.

Ela possui seu rosto.

Seu corpo.

Suas memórias.

Ela é você.

Ou uma parte de você.

A criatura fala:

"Quando tentou destruir este lugar,
você falhou."

"Então criou uma prisão."

"Apagou suas memórias."

"E me deixou aqui."

Você entende.

O monstro nunca foi um invasor.

Era uma parte de você.

Uma parte que você tentou esquecer.
""")

    op = escolher("""
A criatura se aproxima.

"Agora precisa decidir."

Você olha para ela.

O que responde?

1 - "Eu aceito minhas memórias."
2 - "Você não faz parte de mim."
3 - "Quero saber quem é a menina."
4 - "Quero destruir tudo."

Escolha: """, ["1", "2", "3", "4"])

    if op == "1":

        ganhar_xp(60)

        pegar("Memória Completa")

        print("""
Todas as memórias retornam.

A floresta.

A casa.

A menina.

O incêndio.

Sua promessa.

Você lembra de tudo.
""")

    elif op == "2":

        if perder_vida():
            return "fim"

        ganhar_xp(40)

        print("""
Você rejeita a criatura.

Ela grita.

A sala treme.

Você permanece de pé.

Mas sabe que ainda não acabou.
""")

    elif op == "3":

        ganhar_xp(45)

        print("""
A criatura responde:

"Ela é a única coisa que você
nunca conseguiu esquecer."

Você finalmente entende.
""")

    else:

        if perder_vida():
            return "fim"

        ganhar_xp(50)

        print("""
Você tenta destruir tudo.

A sala começa a ruir.

A criatura segura seu braço.

"Você ainda não aprendeu."
""")

    pausa()

    return "fase_24"


# ============================================================
# FASE 24
# ============================================================

def fase_24():

    titulo(24, "O Confronto")

    print("""
A criatura se levanta.

Agora ela possui exatamente
a sua aparência.

Ela olha para você.

"Um de nós precisa ficar."

A sala começa a desaparecer.

Três caminhos surgem.

Uma porta.

Uma janela.

Uma passagem escura.

Você entende.

A porta representa fugir.

A janela representa esquecer.

A passagem representa lembrar.
""")

    op = escolher("""
Você respira fundo.

Talvez não exista uma escolha certa.

Talvez exista apenas a escolha
que você consegue viver com ela.

O que você faz?

1 - Abrir a porta.
2 - Atravessar a janela.
3 - Entrar na passagem escura.
4 - Estender a mão para a criatura.

Escolha: """, ["1", "2", "3", "4"])

    if op == "1":

        ganhar_xp(40)

        print("""
Você abre a porta.

Do outro lado está a casa.

A menina espera.

Ela pergunta:

"Você vai ficar?"
""")

    elif op == "2":

        ganhar_xp(45)

        print("""
Você atravessa a janela.

Tudo fica branco.

Você sente suas memórias desaparecendo.

Mas desta vez...

você escolhe não esquecer.
""")

    elif op == "3":

        ganhar_xp(55)

        print("""
Você entra na passagem.

A criatura vem atrás.

Você não corre.

Você não luta.

Você apenas continua andando.

Ela começa a desaparecer.

Até restar apenas uma voz:

"Agora somos um."
""")

    else:

        ganhar_xp(60)

        print("""
Você estende a mão.

A criatura segura.

Por um instante...

vocês deixam de ser duas coisas.

Todas as suas memórias retornam.

Você entende finalmente:

A criatura nunca quis matar você.

Ela queria ser lembrada.
""")

        marcar("uniao")

    pausa()

    return "fase_25"


# ============================================================
# FASE 25
# ============================================================

def fase_25():

    titulo(25, "O Despertar")

    print("""
Silêncio.

Você abre os olhos.

O chão é de pedra.

O cheiro é de mofo e ferrugem.

A velha porta está à sua frente.

O armário quebrado está à esquerda.

O corredor está esperando.

Você reconhece tudo.

Mas desta vez...

você se lembra.

A menina está parada no corredor.

Ela não parece assustadora.

Ela apenas pergunta:

"Você conseguiu lembrar?"

Você olha para suas mãos.

A marca do olho desapareceu.

A casa começa a desmoronar.

Uma porta se abre no final do corredor.

Do outro lado existe luz.

Luz verdadeira.

Você caminha.

Antes de atravessar,
ouve a voz da criatura:

"Agora escolha quem você será."

Você olha para trás.

A menina sorri.

E desaparece.

Você atravessa a porta.
""")

    print("""
============================================================
                    CAPÍTULO 1
                     TERMINADO
============================================================

Você sobreviveu às 25 fases.

Mas agora sabe a verdade.

Você não foi perseguido pela criatura.

Você criou a criatura.

E deixou uma parte de si mesma
presa naquela casa.

Talvez sair tenha sido apenas
o começo.

A floresta ainda existe.

A casa ainda existe.

E em algum lugar...

a menina ainda está esperando.
============================================================
""")

    mostrar_status()

    print("""
============================================================
                     FIM DO CAPÍTULO 1
============================================================
""")

    pausa()

    return "fim"


# ============================================================
# DICIONÁRIO DE CENAS
# ============================================================

cenas = {
    "fase_1": fase_1,
    "fase_2": fase_2,
    "fase_3": fase_3,
    "fase_4": fase_4,
    "fase_5": fase_5,
    "fase_6": fase_6,
    "fase_7": fase_7,
    "fase_8": fase_8,
    "fase_9": fase_9,
    "fase_10": fase_10,
    "fase_11": fase_11,
    "fase_12": fase_12,
    "fase_13": fase_13,
    "fase_14": fase_14,
    "fase_15": fase_15,
    "fase_16": fase_16,
    "fase_17": fase_17,
    "fase_18": fase_18,
    "fase_19": fase_19,
    "fase_20": fase_20,
    "fase_21": fase_21,
    "fase_22": fase_22,
    "fase_23": fase_23,
    "fase_24": fase_24,
    "fase_25": fase_25
}


# ============================================================
# INÍCIO DO JOGO
# ============================================================

def iniciar_jogo():

    print("""
============================================================
                 O ECO DA CASA
                  CAPÍTULO 1
============================================================

Um jogo de terror narrativo.

Você acordou em um lugar
que parece conhecer.

O problema...

é que você não consegue lembrar
de ter estado aqui.

Você possui:

❤️ 5 vidas
✨ 0 XP
🎒 Inventário vazio

Suas escolhas irão determinar
o que você descobre.

Alguns objetos podem ser examinados.

Algumas informações só aparecem
quando você possui experiência suficiente.

E algumas coisas...

você talvez preferisse nunca lembrar.
""")

    pausa()

    cena = "fase_1"

    while cena != "fim":

        if cena not in cenas:
            print(f"""
ERRO: A cena '{cena}' não existe.

O jogo será encerrado para evitar
um erro inesperado.
""")
            break

        state["fase"] += 1

        cena = cenas[cena]()

        if cena == "fim":
            break


# ============================================================
# EXECUTAR
# ============================================================

if __name__ == "__main__":
    iniciar_jogo()