# =============================================================
# CASE_DATA.PY — A VERDADE DO CASO (nunca mude isso sem querer)
# A IA interpreta os personagens, mas NÃO decide quem é culpado.
# =============================================================

CASE = {
    "title": "A Morte no Museu",
    "description": (
        "Dr. Eduardo Fonseca, 58 anos, curador-chefe do Museu Histórico Meridional, "
        "foi encontrado morto em sua sala particular na noite de sexta-feira, às 23h40. "
        "Causa da morte: envenenamento. Uma xícara de chá com rastros de arsênico foi "
        "encontrada sobre sua mesa. O museu estava fechado ao público. Apenas três "
        "pessoas tinham acesso ao prédio naquela noite."
    ),
    "victim": {
        "name": "Dr. Eduardo Fonseca",
        "age": 58,
        "role": "Curador-chefe do Museu Histórico Meridional"
    },
    "true_culprit_id": "suspect_2",  # SOLUÇÃO VERDADEIRA — não altere
    "true_motive": (
        "Mariana Souza envenenou Eduardo porque ele descobriu que ela havia "
        "falsificado a autoria de uma peça rara do acervo para vendê-la ilegalmente. "
        "Se ele revelasse o esquema, ela perderia o emprego, a reputação e responderia "
        "criminalmente. Ela preparou o chá durante a reunião de encerramento do dia."
    ),
    "true_timeline": [
        {"time": "19h00", "event": "Museu fecha ao público. Equipe interna permanece."},
        {"time": "20h15", "event": "Eduardo convoca reunião com os três suspeitos em sua sala."},
        {"time": "20h40", "event": "Mariana se oferece para preparar chá para todos."},
        {"time": "20h55", "event": "Reunião termina. Todos saem da sala de Eduardo."},
        {"time": "21h10", "event": "Câmera registra Mariana voltando sozinha à sala de Eduardo — ela diz que foi buscar um documento esquecido."},
        {"time": "21h12", "event": "Mariana sai da sala com uma pasta. Ninguém mais entra."},
        {"time": "22h30", "event": "Registro de acesso mostra que Ricardo saiu do prédio."},
        {"time": "23h00", "event": "Registro de acesso mostra que Mariana saiu do prédio."},
        {"time": "23h15", "event": "Registro de acesso mostra que Carla saiu do prédio."},
        {"time": "23h40", "event": "Segurança encontra Eduardo morto em sua sala."},
    ]
}

SUSPECTS = {
    "suspect_1": {
        "id": "suspect_1",
        "name": "Ricardo Alves",
        "age": 44,
        "job": "Restaurador de obras de arte",
        "photo": "ricardo.png",
        "relation_to_victim": "Colega de trabalho há 12 anos. Recentemente tiveram desentendimentos sobre métodos de restauração.",
        "personality": "Seco, direto, ligeiramente hostil. Fala pouco. Respostas curtas e objetivas. Demonstra irritação facilmente mas tenta se controlar. Não gosta de enrolação.",
        "motive": "Acredita que Eduardo bloqueou sua promoção intencionalmente por ciúme profissional.",
        "alibi": "Afirma que ficou em seu ateliê no andar térreo até as 22h30, quando saiu do prédio. O registro de saída confirma o horário, mas não onde ele estava antes.",
        "knows": [
            "Viu Mariana voltando para a sala de Eduardo por volta das 21h10.",
            "Sabe que Eduardo e Mariana discutiram recentemente sobre uma peça do acervo.",
            "Não gosta de Eduardo mas não o matou.",
        ],
        "secrets": [
            "Estava bebendo escondido no ateliê e não quer que isso seja descoberto.",
            "Tem inveja da relação de Mariana com Eduardo, mas não sabe do esquema de falsificação.",
        ],
        "initial_statement": (
            "Fiquei no meu ateliê a noite toda. Tinha um trabalho para terminar. "
            "Saí às 22h30, como sempre. Não sei o que aconteceu com Eduardo."
        ),
        "is_culprit": False,
    },
    "suspect_2": {
        "id": "suspect_2",
        "name": "Mariana Souza",
        "age": 36,
        "job": "Curadora assistente e especialista em autenticação",
        "photo": "mariana.png",
        "relation_to_victim": "Trabalha diretamente com Eduardo há 5 anos. Ele foi seu mentor. Recentemente a relação esfriou.",
        "personality": "Educada, cuidadosa com as palavras. Aparentemente tranquila, mas demonstra tensão sutil quando o assunto é a peça do acervo ou o esquema. Tende a desviar perguntas difíceis com respostas vagas e educadas.",
        "motive": "Eduardo descobriu a falsificação. Ela precisava silenciá-lo antes que ele fosse às autoridades.",
        "alibi": "Afirma que saiu da sala de Eduardo às 20h55 e foi direto para seu escritório. Não menciona espontaneamente que voltou às 21h10.",
        "knows": [
            "Ela é a culpada. Colocou arsênico no chá de Eduardo.",
            "Voltou à sala às 21h10 alegando buscar um documento, mas na verdade verificou se Eduardo havia bebido o chá.",
            "Sabe que Ricardo viu ela voltando, mas acredita que ele não ligou para isso.",
        ],
        "secrets": [
            "Falsificou a autoria de uma escultura colonial rara, substituindo a ficha original do acervo.",
            "Já tinha comprador para a peça — um colecionador particular no exterior.",
            "Eduardo a confrontou dois dias antes do crime com provas da falsificação.",
        ],
        "initial_statement": (
            "Foi uma noite normal. Tivemos a reunião de encerramento com Eduardo, como toda semana. "
            "Depois fui para meu escritório terminar alguns laudos. Saí por volta das 23h."
        ),
        "is_culprit": True,
    },
    "suspect_3": {
        "id": "suspect_3",
        "name": "Carla Diniz",
        "age": 29,
        "job": "Assistente de curadoria e catalogação",
        "photo": "carla.png",
        "relation_to_victim": "Contratada há 8 meses. Admirava Eduardo profissionalmente. Tinha medo dele.",
        "personality": "Nervosa, fala muito quando está desconfortável. Salta de assunto. Genuinamente abalada com a morte. Pode parecer suspeita exatamente por ser transparente demais.",
        "motive": "Nenhum motivo real para o crime. Mas esconde algo não relacionado ao assassinato.",
        "alibi": "Estava catalogando peças no depósito do segundo andar. Saiu às 23h15. Ninguém a viu nesse período.",
        "knows": [
            "Ouviu parte da discussão entre Eduardo e Mariana dois dias antes, sobre 'irregularidades no acervo'.",
            "Não sabe que Mariana é a culpada.",
            "Viu um frasco pequeno cair da bolsa de Mariana durante a reunião — Mariana disse que era remédio.",
        ],
        "secrets": [
            "Estava usando o computador de Eduardo sem permissão para pesquisar vagas em outros museus, por isso ficou no prédio até tarde.",
            "Tem medo de ser demitida se isso for descoberto.",
        ],
        "initial_statement": (
            "Fiquei catalogando as novas aquisições no depósito. É um trabalho que exige concentração. "
            "Saí um pouco depois das 23h. Fiquei chocada quando soube do que aconteceu com o doutor Eduardo."
        ),
        "is_culprit": False,
    }
}

EVIDENCE = [
    {
        "id": "ev_01",
        "title": "Laudo toxicológico",
        "category": "Relatório pericial",
        "content": "Causa da morte: envenenamento por arsênico. Concentração letal. Arsênico identificado na xícara de chá encontrada sobre a mesa da vítima. Tempo estimado de morte: entre 22h e 23h30.",
        "icon": "🧪"
    },
    {
        "id": "ev_02",
        "title": "Xícara de chá",
        "category": "Objeto",
        "content": "Xícara encontrada sobre a mesa de Eduardo. Contém resíduos de arsênico. Impressões digitais de Eduardo e rastros de outra pessoa não identificados ainda.",
        "icon": "☕"
    },
    {
        "id": "ev_03",
        "title": "Registro de câmera — 21h10",
        "category": "Vídeo de segurança",
        "content": "Câmera do corredor do 3º andar registra Mariana Souza entrando na sala de Eduardo às 21h10 e saindo às 21h12 com uma pasta. Eduardo não aparece nas imagens após as 20h55.",
        "icon": "📹"
    },
    {
        "id": "ev_04",
        "title": "Registros de acesso — portaria",
        "category": "Documento",
        "content": "Ricardo Alves: saída 22h30. Mariana Souza: saída 23h00. Carla Diniz: saída 23h15. Nenhum registro de entrada após 20h00.",
        "icon": "🚪"
    },
    {
        "id": "ev_05",
        "title": "Ficha de autenticação — Escultura Nº 7741",
        "category": "Documento",
        "content": "A ficha original da escultura colonial 'Repouso' (século XVIII) foi substituída. A nova ficha atribui a obra a um artesão desconhecido, desvalorizando-a no acervo oficial. A ficha original, encontrada na gaveta de Eduardo, atribui a peça ao escultor Mestre Benedito Leal — peça avaliada em R$ 2,4 milhões.",
        "icon": "📄"
    },
    {
        "id": "ev_06",
        "title": "E-mail de Eduardo — rascunho não enviado",
        "category": "Comunicação",
        "content": "Rascunho encontrado no computador de Eduardo, com data de dois dias antes do crime: 'Mariana, precisamos conversar urgentemente. Encontrei as fichas originais. Não posso ficar em silêncio sobre isso. Você sabe as consequências.' O e-mail não foi enviado.",
        "icon": "📧"
    },
    {
        "id": "ev_07",
        "title": "Mensagem de texto — Mariana para número desconhecido",
        "category": "Comunicação",
        "content": "Dois dias antes do crime: 'O problema está maior do que pensei. Ele descobriu. Preciso de mais tempo.' Remetente: Mariana Souza. Destinatário: número não cadastrado.",
        "icon": "📱"
    },
    {
        "id": "ev_08",
        "title": "Depoimento de Ricardo Alves",
        "category": "Depoimento",
        "content": "Ricardo afirma: 'Fiquei no meu ateliê. Saí às 22h30.' Quando pressionado, admite ter visto Mariana voltando para a sala de Eduardo por volta das 21h10, mas não achou relevante na hora.",
        "icon": "🗣️"
    },
    {
        "id": "ev_09",
        "title": "Depoimento de Carla Diniz",
        "category": "Depoimento",
        "content": "Carla menciona ter visto um frasco pequeno cair da bolsa de Mariana durante a reunião das 20h15. 'Ela disse que era remédio para enxaqueca. Eu não pensei nada na hora.'",
        "icon": "🗣️"
    },
    {
        "id": "ev_10",
        "title": "Histórico de buscas — computador de Mariana",
        "category": "Digital",
        "content": "Encontrado no histórico do navegador, semana anterior ao crime: pesquisas sobre 'sintomas de envenenamento por arsênico', 'dose letal arsênico adulto', 'arsênico em produtos de limpeza', 'quanto tempo arsênico age no organismo'.",
        "icon": "💻"
    },
    {
        "id": "ev_11",
        "title": "Contato internacional — colecionador",
        "category": "Digital",
        "content": "E-mail encontrado na conta pessoal de Mariana, três semanas antes do crime: troca de mensagens com 'H. Vandermeer' discutindo 'a peça que mencionamos' e um valor de '€180.000 mediante entrega da documentação correta'.",
        "icon": "🌐"
    },
    {
        "id": "ev_12",
        "title": "Planta do museu — acesso ao 3º andar",
        "category": "Documento",
        "content": "Apenas funcionários com autorização de nível 3 podem acessar o 3º andar após o fechamento. Ricardo tem nível 2. Carla tem nível 1. Mariana tem nível 3 — igual ao de Eduardo.",
        "icon": "🗺️"
    }
]
