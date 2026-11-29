"""Lista de produtos acompanhados.

Cada item tem:
  id        identificador curto (único)
  query     busca enviada ao Zoom (zoom.com.br agrega Amazon, Magalu, Casas Bahia,
            Americanas, Fast Shop, Mercado Livre e outras)
  match     regex que o nome do produto precisa casar (escolhe o modelo certo)
  exclude   regex opcional que descarta resultados (ex.: versões quente/frio)
  quality   nota de qualidade 1-5 — julgamento a partir de guias/reputação da
            marca (Zoom, Buscapé, AnalisaMelhor, my-best etc.). Ajuste à vontade.
  note      por que está na lista / o que observar

Para adicionar um produto, copie um item e ajuste query/match. Rode
`python3 tracker.py --dry-run` para ver qual produto o match escolhe.
"""

CATEGORIES = {
    "robo": {
        "label": "Robô aspirador (120 m², com mapeamento a laser)",
        "quantity": 1,
        "require": r"Rob[ôo]",
        "exclude": r"Pe[çc]a|Filtro|Escova|Kit|Refil|Bateria|Mop de reposi|Acess[óo]rio|Saco",
        "tips": [
            "Para 120 m², priorize LiDAR/laser (mapa por cômodo) e autonomia de 150 min ou mais.",
            "Base autoesvaziante é conforto, não obrigação — encarece bastante.",
        ],
    },
    "ventilador": {
        "label": "Ventilador de teto",
        "quantity": 1,
        "require": r"Teto",
        "exclude": r"L[âa]mpada|Pe[çc]a|Controle Remoto Universal|Parede|Coluna|Mesa|Circulador",
        "tips": [
            "Motor inverter/DC: muito mais silencioso e consome ~30 W contra ~130 W dos comuns.",
            "Confira altura do pé-direito e tamanho do cômodo (pás de 100–130 cm para quartos/salas).",
        ],
    },
    "cooktop": {
        "label": "Cooktop a gás (4–5 bocas)",
        "quantity": 1,
        "require": r"Cooktop",
        "exclude": r"Indu[çc][ãa]o|El[ée]tric|\b[123] Bocas?|[123] Queimadores|Pe[çc]a|Grade|Mangueira|Regulador|Kit",
        "tips": [
            "Confira se o prédio usa gás natural (encanado) ou GLP (botijão): quase todos vêm para GLP e precisam de kit de conversão para GN.",
            "Meça o recorte da bancada: os de 5 bocas têm ~75 cm de largura, os de 4 bocas ~58–60 cm.",
            "Tripla chama esquenta wok e panela grande muito mais rápido; acendimento superautomático precisa de tomada perto.",
            "A instalação deve ser feita por técnico de gás (muitas lojas não incluem).",
        ],
    },
    "louca": {
        "label": "Lava-louças 14 serviços",
        "quantity": 1,
        "require": r"14 Servi",
        "exclude": r"Pe[çc]a|Detergente|Secante|Sal |Cesto|Pastilha|Industrial|Embutir",
        "tips": [
            "As de 14 serviços têm ~60 cm de largura e ~85 cm de altura: meça o nicho ou o espaço no piso.",
            "Precisa de ponto de água e esgoto perto; verifique se a instalação está inclusa.",
        ],
    },
    "tv": {
        "label": "Smart TV Samsung Mini LED M75H (55–75\")",
        "quantity": 1,
        "basket_item": "tv-samsung-m75h-75",  # tamanho que entra na cesta; troque se escolherem outro
        "require": r"M75H",
        "exclude": r"Suporte|Controle Remoto|Cabo|Capa|Pel[íi]cula|Rack|Painel",
        "tips": [
            "Mesma TV em tamanhos diferentes — a cesta usa a de 75\" (troque basket_item em watchlist.py).",
            "Não existe versão de 70\"; a linha tem 50, 55, 65, 75 e 85.",
            "Distância do sofá: ~2,0 m para 55\", ~2,4 m para 65\", ~2,8 m para 75\".",
        ],
    },
    "soundbar": {
        "label": "Soundbar Samsung Q600H",
        "quantity": 1,
        "require": r"Soundbar",
        "exclude": r"Controle|Capa|Suporte|Cabo|\+ Soundbar",
        "tips": [
            "Não aparece como produto no Zoom, só como ofertas avulsas: o histórico é montado pelas nossas coletas.",
            "Às vezes sai mais barato em kit com a TV — compare o kit com a soma TV + soundbar.",
        ],
    },
}

ITEMS = [

    # ---------------- Robô aspirador ----------------
    {"id": "robo-xiaomi-x20", "cat": "robo", "quality": 4.5,
     "query": "robo aspirador xiaomi x20",
     "match": r"X20",
     "note": "Xiaomi com base autoesvaziante — conforto extra se cair de preço."},
    {"id": "robo-xiaomi-h40", "cat": "robo", "quality": 4.0,
     "query": "robo aspirador xiaomi h40",
     "match": r"H40",
     "note": "Xiaomi laser, boa autonomia; preço médio."},
    {"id": "robo-xiaomi-s40c", "cat": "robo", "quality": 3.5,
     "query": "robo aspirador xiaomi s40c",
     "match": r"S40C",
     "note": "Laser mais barato da Xiaomi; bateria menor — pode precisar recarregar em 120 m²."},
    {"id": "robo-electrolux-erb80", "cat": "robo", "quality": 3.5,
     "query": "robo aspirador electrolux erb80",
     "match": r"ERB80",
     "note": "Electrolux com laser; assistência técnica nacional."},
    {"id": "robo-midea-m7", "cat": "robo", "quality": 3.5,
     "query": "robo aspirador midea connectlaser m7",
     "match": r"M7",
     "note": "Midea laser, aspira e passa pano."},
    {"id": "robo-kabum-700", "cat": "robo", "quality": 3.5,
     "query": "robo aspirador kabum smart 700",
     "match": r"Smart 700",
     "note": "Laser barato e bem avaliado; marca própria do KaBuM!."},

    # ---------------- Ventilador de teto ----------------
    {"id": "vent-arno-ultimate", "cat": "ventilador", "quality": 4.5,
     "query": "ventilador de teto arno ultimate",
     "match": r"Ultimate",
     "note": "Muito silencioso, 6 velocidades, controle remoto."},
    {"id": "vent-ventisol-aires-inv", "cat": "ventilador", "quality": 4.0,
     "query": "ventilador de teto ventisol aires inverter",
     "match": r"Aires.*Inverter|Inverter.*Aires",
     "note": "Motor DC ~30 W, silencioso — bom equilíbrio."},
    {"id": "vent-ventisol-fenix-inv", "cat": "ventilador", "quality": 3.5,
     "query": "ventilador de teto ventisol fenix inverter",
     "match": r"F[eê]nix.*Inverter|Inverter.*F[eê]nix",
     "note": "Fênix (o mais vendido do Brasil) na versão inverter."},
    {"id": "vent-ventisol-legacy-inv", "cat": "ventilador", "quality": 3.5,
     "query": "ventilador de teto ventisol legacy inverter",
     "match": r"Legacy.*Inverter|Inverter.*Legacy",
     "note": "Inverter com LED e controle, preço baixo."},

    # ---------------- Cooktop a gás ----------------
    {"id": "cook-dako-supreme-5", "cat": "cooktop", "quality": 4.0,
     "query": "cooktop dako supreme tripla chama 5 bocas",
     "match": r"Dako Supreme.*5 Bocas|300001514",
     "note": "5 bocas com tripla chama, bem avaliado e barato — forte candidato a custo-benefício."},
    {"id": "cook-dako-supreme-4", "cat": "cooktop", "quality": 4.0,
     "query": "cooktop dako supreme tripla chama 4 bocas",
     "match": r"300001513|Dako Supreme.*Tripla.*4 Bocas",
     "note": "Mesma linha em 4 bocas (bancada menor), nota alta dos usuários."},
    {"id": "cook-fischer-1743", "cat": "cooktop", "quality": 4.0,
     "query": "cooktop fischer tripla chama 5 bocas",
     "match": r"Fischer.*1743|Fischer Tripla chama.*5 Bocas",
     "note": "Fischer 5 bocas tripla chama, muito bem avaliado."},
    {"id": "cook-fischer-infinity", "cat": "cooktop", "quality": 4.0,
     "query": "cooktop fischer infinity 5 bocas",
     "match": r"Infinity",
     "note": "Fischer Infinity 5 bocas, vendido em muitas lojas."},
    {"id": "cook-suggar-fg5535", "cat": "cooktop", "quality": 3.5,
     "query": "cooktop suggar fg5535fvp",
     "match": r"FG5535",
     "note": "Suggar 5 bocas tripla chama, dos mais baratos."},
    {"id": "cook-consul-cd075ae", "cat": "cooktop", "quality": 3.5,
     "query": "cooktop consul facilite cd075ae",
     "match": r"CD075AE",
     "note": "Consul Facilite 5 bocas — sem tripla chama, mas simples e confiável."},
    {"id": "cook-brastemp-bds75ae", "cat": "cooktop", "quality": 4.0,
     "query": "cooktop brastemp bds75ae",
     "match": r"BDS75AE",
     "note": "Brastemp 5 bocas, assistência ampla."},
    {"id": "cook-brastemp-gourmand", "cat": "cooktop", "quality": 4.5,
     "query": "cooktop brastemp gourmand bdk75dr",
     "match": r"BDK75",
     "note": "Brastemp Gourmand: tripla chama e acabamento superior — opção premium."},
    {"id": "cook-electrolux-ie80p", "cat": "cooktop", "quality": 4.5,
     "query": "cooktop electrolux ie80p",
     "match": r"IE80P",
     "note": "Electrolux 4 bocas com tripla chama e mesa de vidro — premium, nota alta."},

    # ---------------- Lava-louças 14 serviços ----------------
    {"id": "louca-electrolux-ls14e", "cat": "louca", "quality": 4.0,
     "query": "lava louças electrolux ls14e",
     "match": r"LS14E",
     "note": "Prática no dia a dia, nota alta dos usuários."},
    {"id": "louca-electrolux-lp14e", "cat": "louca", "quality": 4.0,
     "query": "lava louças electrolux lp14e",
     "match": r"LP14E",
     "note": "Electrolux 14 serviços vendida em muitas lojas."},
    {"id": "louca-samsung-dw60c7050", "cat": "louca", "quality": 4.0,
     "query": "lava louças samsung dw60c7050fs",
     "match": r"DW60C7050F[SG]",
     "note": "Samsung bem avaliada; versão inox ou black inox."},
    {"id": "louca-brastemp-blf60", "cat": "louca", "quality": 4.0,
     "query": "lava louças brastemp blf60",
     "match": r"BLF60",
     "note": "Brastemp 14 serviços (inox ou branca)."},
    {"id": "louca-midea-dwa14s", "cat": "louca", "quality": 3.5,
     "query": "lava louças midea dwa14s",
     "match": r"DWA14S",
     "note": "Midea inox — das mais baratas entre as grandes."},
    {"id": "louca-midea-dwa14", "cat": "louca", "quality": 3.5,
     "query": "lava louças midea dwa14",
     "match": r"DWA14(?!S)",
     "note": "Midea branca, preço baixo."},

    # ---------------- TV Samsung M75H ----------------
    {"id": "tv-samsung-m75h-55", "cat": "tv", "quality": 4.0,
     "query": "samsung mini led m75h 55",
     "match": r"55\".*M75H|UN55M75H",
     "note": "55\" — menor da faixa."},
    {"id": "tv-samsung-m75h-65", "cat": "tv", "quality": 4.0,
     "query": "samsung mini led m75h 65",
     "match": r"65\".*M75H|UN65M75H",
     "note": "65\" — meio-termo."},
    {"id": "tv-samsung-m75h-75", "cat": "tv", "quality": 4.0,
     "query": "samsung mini led m75h 75",
     "match": r"75\".*M75H|UN75M75H",
     "note": "75\" — o tamanho do kit que vocês viram."},

    # ---------------- Soundbar ----------------
    {"id": "soundbar-samsung-q600h", "cat": "soundbar", "quality": 4.0, "offers_only": True,
     "name": "Soundbar Samsung HW-Q600H 3.1.2 canais",
     "query": "hw-q600h",
     "match": r"Q600H",
     "note": "3.1.2 canais com subwoofer e Dolby Atmos — par natural da M75H."},
]
