// Product catalogue. Prices are in CZK. After changing it run: python3 build.py
window.PRODUCTS = [
  {
    "id": "basic",
    "name": "Betlémské sirky basic",
    "price": 59,
    "short": "Betlémské světlo kdykoliv a kdekoliv.",
    "claim": "Betlémské světlo kdykoliv a kdekoliv.",
    "text": [
      "Klasická krabička do kapsy, do šuplíku i do bot pod stromeček. Betlémské sirky nikdy nevyhasnou, protože nezapálená sirka zhasnout nemůže.",
      "Betlémské světlo tak máte doma kdykoli. I v červenci, i ve sklepě, i když skauti zrovna nejdou kolem."
    ],
    "specs": [
      ["Rozměry krabičky", "53 × 37 × 15 mm"],
      ["Délka sirky", "45 mm"],
      ["Počet", "40 kusů"],
      ["Materiál", "Dřevo, červená hlavička"],
      ["Doba hoření", "Jedna svíčka, při šikovnosti čtyři"],
      ["Škrtátko", "Po obou stranách"]
    ],
    "images": [
      ["basic.webp", "Pootevřená červená krabička Betlémských sirek, před ní dvě sirky"],
      ["basic-hlavicky.webp", "Detail sirek v otevřené krabičce"],
      ["basic-rozmery.webp", "Krabička shora s rozměry 53 × 37 mm, výška 15 mm"]
    ]
  },
  {
    "id": "trojbaleni",
    "name": "Betlémské sirky 3 za cenu 2",
    "price": 118,
    "was": 177,
    "short": "Betlémské světlo kdykoliv a kdekoliv. Nyní ve výhodném balení.",
    "claim": "Betlémské světlo kdykoliv a kdekoliv. Nyní ve výhodném balení.",
    "text": [
      "Červená, zelená a bílá krabička. Jedna domů, jedna k babičce a jedna do bundy pro případ, že světlo zhasne po cestě.",
      "Se sto dvaceti sirkami vystačíte od Štědrého dne až do dubna, když každý den zapálíte jednu svíčku."
    ],
    "specs": [
      ["Obsah balení", "3 krabičky po 40 kusech"],
      ["Rozměry krabičky", "53 × 37 × 15 mm"],
      ["Rozměry balení", "53 × 37 × 45 mm"],
      ["Délka sirky", "45 mm"],
      ["Barvy", "Červená, zelená, bílá"],
      ["Barva plamene", "U všech stejná"]
    ],
    "images": [
      ["trojbaleni.webp", "Tři krabičky na sobě: červená, zelená a bílá"],
      ["basic-hlavicky.webp", "Detail sirek v otevřené krabičce"],
      ["basic-rozmery.webp", "Krabička shora s rozměry 53 × 37 mm, výška 15 mm"]
    ]
  },
  {
    "id": "krbove",
    "name": "Betlémské krbové sirky",
    "price": 149,
    "new": true,
    "short": "Zapalte si v krbu betlémský oheň.",
    "claim": "Zapalte si v krbu betlémský oheň.",
    "text": [
      "Prodloužená sirka pro krby, kamna a svíčky na dně hluboké zavařovačky. Prsty zůstanou venku, světlo se dostane dovnitř.",
      "Betlémské krbové sirky nikdy nevyhasnou o nic méně než ty krátké. Jen je u toho víc času na proslov."
    ],
    "specs": [
      ["Rozměry krabičky", "110 × 65 × 20 mm"],
      ["Délka sirky", "98 mm"],
      ["Počet", "50 kusů"],
      ["Materiál", "Dřevo, červená hlavička"],
      ["Doba hoření", "Krb, nebo jedna koleda bez refrénu"],
      ["Krb", "Není součástí balení"]
    ],
    "images": [
      ["krbove.webp", "Pootevřená zelená krabička Betlémských krbových sirek, před ní dvě dlouhé sirky"],
      ["krbove-hlavicky.webp", "Detail dlouhých sirek v otevřené krabičce"],
      ["krbove-zavarovacka.webp", "Dlouhé sirky v zavařovačce s etiketou Betlémské sirky", "* Betlémská zavařovačka se prodává zvlášť."],
      ["krbove-rozmery.webp", "Krabička shora s rozměry 110 × 65 mm, výška 20 mm"]
    ]
  },
  {
    "id": "zavarovacka",
    "name": "Betlémská zavařovačka",
    "price": 399,
    "addon": true,
    "short": "Betlémské světlo se nosí v zavařovačce. Betlémské sirky taky.",
    "claim": "Speciální sklenice s etiketou na Betlémské sirky.",
    "text": [
      "Poctivá zavařovačka, ve které mají sirky konečně důstojné místo na poličce. Krbové sirky z ní koukají tak akorát, aby šly dobře vytáhnout.",
      "A když si přece jen dojdete pro betlémské světlo, vložte dovnitř svíčku a doneste ho domů v ní. Sirky mějte pro jistotu v kapse."
    ],
    "specs": [
      ["Výška", "100 mm"],
      ["Průměr", "79 mm"],
      ["Objem", "370 ml"],
      ["Materiál", "Sklo, papírová etiketa"],
      ["Sirky", "Na obrázku ano, v balení ne"],
      ["Okurky", "Vejdou se, ale nedoporučujeme"]
    ],
    "images": [
      ["krbove-zavarovacka.webp", "Zavařovačka s etiketou Betlémské sirky, plná dlouhých sirek"],
      ["zavarovacka-mobil.webp", "Zavařovačka se sirkami vedle zavařovačky s hořící svíčkou"]
    ]
  }
];
