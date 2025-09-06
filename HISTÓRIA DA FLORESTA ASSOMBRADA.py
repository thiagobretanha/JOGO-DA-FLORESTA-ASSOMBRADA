import random

print("----- ================================ -----")
print('===== HISTÓRIA DA  FLORESTA ASSOMBRADA =====')
print('----- ================================ -----')

comecar = input('Gostaria de começar o jogo?: ')

respostas_positivas = ["sim", "claro", "óbvio", "com certeza", "claro que sim"]

if comecar.lower() in respostas_positivas:
    print('Ok, vamos começar o jogo')

    print('Em um dia bem ensolarado, um garoto chamado João')
    print('Decidiu que iria passear em sua fazenda. Depois dele')
    print('almoçar, soltou o seu cachorro e foi direto passear com')
    print('Seu pet, porém ele não sabia que iria ser o pior dia da')
    print('Vida dele. Enquanto João passeava com seu cachorro pela')
    print('Fazenda, seu pet ficou latindo para a floresta que tinha')
    print('Do lado de sua residencia, João sempre ficava com muito')
    print('Medo deste lugar, pois sempre era tudo escuro, não importava')
    print('Se era dia ou noite, era sempre tudo preto, e quando João')
    print('Tentava entrar na floresta, ele sempre ficava tonto e palido')
    print('Porém nesse dia, ele e seu cachorro foi tentar entrar nela')
    print('E não aconteceu nada, eles decidiram que iriam passear só')
    print('Um pouco por aquele lugar, porém essa foi a pior escolha da')
    print('Vida dele. Depois de alguns minutos que eles entraram na')
    print('Floresta, os dois começaram a se arrepiar de tanto medo,')
    print('João enquanto caminhava, encontrou uma carne bem saborosa')
    print('Em cima de uma tábua de madeira, e seu cachorro estava com')
    print('Muita fome, ele ficou com a língua para fora e os olhos brilhando')
    print('Oque joão deve fazer nesta situação da história?')

    carne = input('Deixar seu cachorro comer a carne / Continuar caminhando e não dar a comida para ele: ').lower()

    respostas_carne = ["deixar seu cachorro comer a carne", "deixar o cachorro comer", "9"]
    respostas_carne_negativa = ["continuar caminhando e não dar a comida para ele", 'continuar caminhando', 'continuar caminhando pela floresta', '0']

    if carne in respostas_carne:
        print('João deixou seu cachorro comer a carne, porém quando ele foi')
        print('Tentar comer, a tábua era uma armadilha, e caiu uma lança da ')
        print('Arvore, matando o cachorro de João, neste momento ele começou')
        print('A chorar, e voltou para sua fazenda, contando para sua vó')
        print('E João naquele dia nunca mais quis voltar para aquela floresta')
        print("                                  ")
        print("-----------FIM DE JOGO------------")
        print("---Na próxima faça outra escolha---")
        print('===================================')
    elif carne in respostas_carne_negativa:
        print('João continou caminhando pela floresta, mesmo com dó de seu pet')
        print('                                                   ')
        print('---(AINDA BEM!!, AQUELA TÁBUA ERA UMA ARMADILHA)---')
        print('                                                   ')
        print('enquanto o garoto andava com seu cachorro, encontrou uma vila ')
        print('No meio do nada, e quando João foi perceber, já estavam')
        print('Muito longe de sua casa na fazenda. Quando eles entraram')
        print('Na vila, eles foram muito bem recebidos pelos moradores de lá,')
        print('Os dois estavam com MUITA fome, e na vila tinha uma mini loginha')
        print('Nela vendia coisas bem variáveis como comidas, objetos de defesa')
        print('armaduras, bebidas, e muito mais. João e seu cachorro entraram na')
        print('loja, e ele perguntou: "Quanto custa 2 salgados e 2 garrafas com água?"')
        print('O atendente respondeu: "2 salgados cinco moedas, 2 garrafas com água')
        print('são cinco moedas, total de 10 moedas". João não tinha nenhum dinheiro')
        print('Então ele perguntou: "Como eu consigo dinheiro bem rápido?"')
        print('O atendente falou que se limpasse sua loja inteira, iria pagar')
        print('20 reais, João concordou em limpar, enquanto seu cachorro ficava lá fora.')
        print('depois de 10 minutos, João conseguiu limpar a loja, comprou 2 salgados e')
        print('2 garrafas de água, ainda sobrou 10 moedas de ouro. Porém enquanto seu')
        print('Cachorro comia o salgado, sem querer comeu insetos que tinham dentro')
        print('Do alimento, infelizmente o cachorro de João acabou falecendo')
        print('Ele ficou muito bravo e triste, e foi bater no atendente que deu o salgado')
        print('Quando João tentou bater nele, o atendente pegou uma pistola que tinha')
        print('Embaixo de sua mesa, o que João deve fazer agora?')

        lojinha = input('Tentar pegar uma faca embaixo da mesa/Fugir daquela vila: ').lower()

        resposta_loja = ['tentar pegar uma faca embaixo da mesa', 'tentar pegar uma faca', 'tenta pega a faca', 'tentar pegar a faca', 'pegar a faca']
        resposta_loja_negativa = ['fugir daquela vila', 'fugir da vila', 'fugir', 'fugir dessa vila']

        if lojinha in resposta_loja:
            print('quando João tentou pegar uma faca que tinha embaixo da mesa')
            print('O atendente deu um tiro com sua pistola bem na mão de João, depois')
            print('Atirou na cabeça do garoto e disse: "Pobre garoto, porque não tentou fugir"')
            print('                         ')
            print('-------------------------------')
            print('==========FIM DE JOGO==========')
            print('(Na próxima faça outra escolha)')
        elif lojinha in resposta_loja_negativa:
            print('João passou pela porta da lojinha e fugiu daquela vila horrorosa')
            print('Ele voltou para a floresta tentando achar sua casa da fazenda')
            print('Caminhando muito triste, João encontrou uma mini cabana')
            print('E quando ele foi ver o que tinha la dentro, se assustou')
            print('Com um macaco pulando para fora da cabana, e o animal')
            print('Perguntou: "Por que você está chorando garoto?"')
            print('Ele respondeu: "É que meu cachorro morreu alguns minutos"')
            print('Atrás, macaco respondeu: "Poxa, sinto muito, quer uma frase"')
            print('De motivação? Oque joão deve fazer?')
            macaco = input('Perguntar uma frase para o macaco / ignora-lo, e seguir em frente')
            macaco_ps = ['perguntar uma frase', 'perguntar uma frase para o macaco', 'perguntar', 'querer uma frase', 'querer uma frase do macaco']
            macaco_ng = ['ignora-lo', 'ignorar o macaco e seguir em frente', 'seguir em frente', 'ignorar o macaco', 'ignorar']
            if macaco in macaco_ps:
                frases = ["Seu cachorro sempre estará no seu coração",
"O amor que ele deu nunca se perde",
"A saudade é prova de um vínculo verdadeiro",
"Ele deixou lembranças que ninguém pode tirar",
"Todo cachorro que amamos vive na memória",
"O carinho que ele trouxe permanece para sempre",
"Ele viveu uma vida cheia de amor ao seu lado",
"Cada lambeijo era uma mensagem de afeto",
"Sua presença foi um presente precioso",
"A felicidade que ele sentia era refletida em você",
"Ele sempre saberá que foi amado",
"A dor passa, mas o amor fica",
"Ele deixa um legado de alegria",
"Lembre-se das brincadeiras felizes",
"Cada momento foi único e especial",
"A amizade dele nunca acaba",
"Ele foi um companheiro fiel até o fim",
"O amor dos animais é eterno",
"Ele escolheu você como família",
"O céu ganhou um amigo especial",
"Ele sempre será lembrado com carinho",
"As lembranças boas fortalecem a saudade",
"Ele trouxe luz à sua vida",
"A vida dele foi completa ao seu lado",
"Ele ensinou o que é amor incondicional",
"Ele será lembrado nos pequenos gestos",
"A saudade é sinal de uma conexão verdadeira",
"Cada rabo abanando era uma celebração",
"Ele viveu intensamente, amando você",
"O amor dele continua em cada memória",
"Ele tocou seu coração de forma única",
"Ele deixou pegadas na sua vida",
"A alegria que ele trouxe não morre",
"Ele foi um anjo de quatro patas",
"Sua ausência dói, mas o amor permanece",
"Ele era puro amor e amizade",
"O céu ficou mais feliz com ele lá",
"Ele sempre será parte da sua história",
"Ele ensinou a importância da lealdade",
"Ele sorriu com você todos os dias",
"Ele sabia reconhecer seu amor",
"Ele confiou em você com todo o coração",
"O amor dele nunca será esquecido",
"Ele vive nas lembranças mais doces",
"Ele foi seu confidente silencioso",
"Ele trouxe alegria sem pedir nada",
"Ele sempre foi família de verdade",
"Cada latido era uma declaração de amor",
"Ele amou você como ninguém mais podia",
"Ele fez a vida valer a pena com pequenos gestos",
"A saudade é prova do quanto ele foi especial",
"Ele ensinou você a amar sem medidas",
"Ele deixou memórias que aquecem o coração",
"Cada olhar dele era cheio de confiança",
"Ele foi um amigo que você nunca esquecerá",
"Ele mostrou a beleza da simplicidade",
"Ele fez do seu mundo um lugar melhor",
"O amor dele era puro e sincero",
"Ele deixou o coração cheio de boas lembranças",
"Ele foi um presente que a vida deu",
"Ele trouxe risadas e alegria todos os dias",
"Ele se despediu, mas deixou amor eterno",
"Ele será sempre lembrado nos momentos felizes",
"Cada passo dele deixou marcas de carinho",
"Ele ensinou você a valorizar o presente",
"Ele amou sem esperar nada em troca",
"Ele fez você sentir alegria genuína",
"Ele deixou histórias que ninguém pode apagar",
"Ele foi especial em cada pequeno gesto",
"O amor dele é imortal",
"Ele foi luz na sua vida",
"Ele confiou e se entregou a você",
"Ele trouxe conforto sem precisar de palavras",
"Ele se tornou lembrança eterna",
"Ele ensinou sobre amizade verdadeira",
"Ele fez seu coração sorrir todos os dias",
"Ele deixou saudade, mas também gratidão",
"Ele viveu como um exemplo de amor",
"Ele mostrou que felicidade está nas pequenas coisas",
"Ele fez parte de sua história para sempre",
"Ele deu alegria sem medida",
"Ele deixou sua marca no mundo e no coração",
"Ele foi seu amigo fiel até o último momento",
"Ele vive na memória e no amor",
"Ele trouxe conforto e carinho sem pedir nada",
"Ele merece ser lembrado com sorrisos",
"Ele amou de forma pura e verdadeira",
"Ele fez sua vida mais completa",
"Ele sempre será lembrado com ternura",
"Ele ensinou você a amar sem condições",
"Ele trouxe leveza aos dias difíceis",
"Ele deixou uma presença que nunca se vai",
"Ele vive nas lembranças mais queridas",
"Ele fez cada momento valer a pena",
"Ele trouxe amor em cada gesto simples",
"Ele foi especial e único",
"Ele deu alegria que ninguém pode substituir",
"Ele sempre será lembrado com amor e gratidão",
"Ele ensinou você a valorizar a vida",
"Ele vive no seu coração, para sempre",]
                print(random.choice(frases))
                print("João ficou feliz e agradeceu o macaco pela linda frase")
                print('Ele seguir em frente em sua busca de sua casa da fazenda')
                print('O garoto ficou feliz, pois finalmente encontrou uma luz')
                print('No fundo da floresta, ele foi correndo para ela, más...')
                print('Ele sem querer tropeçou em uma pedra e caiu de cara na lama')
                print('João não conseguia enchergar de tanta lama que tinha em seu rosto')
                print('quando ele tirou toda sujeira, continuou correndo para o fundo claro')
                print('Da floresta, quando ele chegou no final, viu sua casa e toda')
                print('A fazenda de sua vó, ele foi correndo para sua residencia')
                print('Porém... ele tropeçou em uma pedra grande no chão, e quando ele caiu')
                print('João se assustou levantando de sua cama e percebendo que tudo aquilo')
                print('Era apenas um pesadelo de sua mente, sua vó entrou em seu quarto')
                print('Com seu cachorro bem feliz, pulando no garoto e lambendo seu rosto')
                print('Sua vó disse: "Vem comer meu netinho, se não vai esfriar"')
                print('A vó de João saiu do quarto, o garoto e seu cachorro foram comer')
                print('depois que os dois atravessaram a porta, embaixo da cama de João')
                print('Apareceu o macaco das frases motivacionais, dezendo bem baixinho:')
                print('"Ainda bem que ele não se lembra de nada"')
                print(                        )
                print('-----------------------')
                print('====FIM DA HISTÓRIA====')
                print('-----------------------')
                print('                       ')
                print('Jogo desenvolvido por: Thiago Bretanha')

            elif macaco in macaco_ng:
                print('João ignorou o macaco e seguiu em frente')
                print('Porém ele ficou mais triste ainda pela morte')
                print('De seu pet, João entrou em depressão e morreu de tristeza')
                print('                                  ')
                print('=========FIM DE JOGO============')
                print('-----joão morreu de tristeza----')
                print(' (Na próxima faça outra escolha) ')

        else:
            print('Ok, jogo encerrado')
else:
    print('Ok, jogo encerrado')
