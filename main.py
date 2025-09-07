import random as rd

artikel = {
    'Bananen lose':1,
    'Apfel lose (rot)':2,
    'Sellerie lose':4,
    'Bio Ingwer lose':11,
    'Birnen Abate Fetel lose':18,
    'Apfel lose (grun)':21,
    'Bio Bananen lose': 23,
    'Fleischtomaten lose':26,
    'Tomatem Rispen':27,
    'Weißkohl lose':28,
    'Blaukraut/Rotkohl lose':29,
    'Bananen Chiquita lose':30,
    'Apfel Pink Lady lose':32,
    'Paprika rot lose':44,
    'Wassermelone lose':50,
    'Birne rote lose':80,
    'Trauben hell kernlos lose':81,
    'Wirsing lose':83,
    'Zucchini lose':84,
    'Grapefruit rosé Stück':548,
    'Kiwi gold Stück':566,
    'Lauch/Porree Stück':620,
    'Avocado vorgereift':642,
    'Kiwi Stück':644,
    'Mango':646,
    'Salat Kopfsalat':666,
    'Gurken':683,
    'Kohlrabi':725,
    'Kartoffeln 4kg':739,
    'Lauchzwiebel':745,
    'Radieschen':751,
    'BlumenKohl':883,
    'Schnittbrötchen 1ST':6,
    'Kaiserbrötchen 1ST':7,
    'Laugenbreze 1ST':7418,
    'Laugenstange 1ST':7459,
    'Sonnenblumenkernbötchen 1ST':7467,
    'Mohnbrötchen 1ST':7400,
    'Kürbisbrötchen 1ST':7413,
    'Buttercroissant 1ST':7425,
    'Sesambrötchen 1ST':7521,
    'Weltmeisterbrötchen 1ST':7407,
    'LaugenstangeKäse 1ST':7428,
    'Krapfen 1ST':7476,
    'Nuss-nougat-croissant 1ST':7422,
    'Roggenbrötchen 1ST':7411,
    'Dinkelbrötchen mit Saaten 1ST':7485,
    'Käse-schinken-croissant 1ST':7421,
    'Donut Vollmilch 1ST':7475,
    'QuarkBällchen 1ST':7503,
    'Pinky Donut 1ST':7464,
    'Steinofenbrötchen 1ST':7408,
    'Wüstchendog 1ST':7489,
    'WeizenBaguette 250g':7433,
    'Käse-Laugenbreze 1ST':7497,
    'Quarktasche 1ST':7420,
    'Laugen-Butter-Ecke 1ST':7483,
    'Ciabatta 310g':7443,
    'Apfeltasche 1ST':7132,
    'Steinofenbaguette 405g':7434,
    'Pizza Napoli 1ST':7414
}

while True:
    a = (rd.choice(list(artikel)))
    b = artikel[a]
    test = input(f'code zu {a}: ')
    test = int(test)
    if test != b:
        print(f'Falsch, das richtig ist {b}')
    else:
        print('Richtig!')
