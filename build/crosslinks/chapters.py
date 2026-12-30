"""Hand-made map of matching chapters across editions of the same series.

SERIES[series] = {"books": [...slugs in date order], "topics": {topic: {slug: [chapter names as printed in data/<slug>.json]}}}
A chapter may sit under more than one topic (e.g. 1905 "Justice, Police and Sanitation").
Topics present in only one edition are left out.
"""

SERIES = {
    "japan": {
        "name": "The Japan Year Book",
        "books": [
            "japan-1905",
            "japan-1910",
            "japan-1920-21",
            "japan-1930",
            "japan-1935",
            "japan-1939-40",
            "japan-1946-48"
        ],
        "topics": {
            "Weights, Measures and Moneys": {
                "japan-1905": [
                    "Weights, Measures and Moneys"
                ],
                "japan-1910": [
                    "Weights, Measures and Moneys"
                ],
                "japan-1920-21": [
                    "Weights, Measures and Moneys"
                ],
                "japan-1930": [
                    "Weights, Measures and Moneys"
                ],
                "japan-1935": [
                    "Weights and Measures"
                ],
                "japan-1939-40": [
                    "Japanese Weights and Measures"
                ]
            },
            "Geography": {
                "japan-1905": [
                    "Geography"
                ],
                "japan-1910": [
                    "Geography"
                ],
                "japan-1920-21": [
                    "Geography"
                ],
                "japan-1930": [
                    "Geography"
                ],
                "japan-1935": [
                    "Geography"
                ],
                "japan-1939-40": [
                    "Geography"
                ],
                "japan-1946-48": [
                    "Geography"
                ]
            },
            "Earthquakes, Volcanoes and Mineral Springs": {
                "japan-1910": [
                    "Earthquakes, Volcanoes and Mineral Springs"
                ],
                "japan-1920-21": [
                    "Earthquakes, Volcanoes and Mineral Springs"
                ],
                "japan-1930": [
                    "Geology, Volcanoes and Mineral Springs",
                    "Earthquakes in Japan"
                ]
            },
            "History": {
                "japan-1920-21": [
                    "Outline of Japanese History"
                ],
                "japan-1939-40": [
                    "Outline of History"
                ],
                "japan-1946-48": [
                    "Outline of the Cultural History"
                ]
            },
            "Population": {
                "japan-1905": [
                    "Population"
                ],
                "japan-1910": [
                    "Population"
                ],
                "japan-1920-21": [
                    "Population"
                ],
                "japan-1930": [
                    "Population and Emigration"
                ],
                "japan-1935": [
                    "Population"
                ],
                "japan-1939-40": [
                    "Population"
                ],
                "japan-1946-48": [
                    "Population"
                ]
            },
            "Imperial Court": {
                "japan-1905": [
                    "Imperial Court"
                ],
                "japan-1910": [
                    "Imperial Court"
                ],
                "japan-1920-21": [
                    "Imperial Court"
                ],
                "japan-1930": [
                    "Imperial Court"
                ],
                "japan-1935": [
                    "The Imperial Court"
                ],
                "japan-1939-40": [
                    "The Imperial Court"
                ],
                "japan-1946-48": [
                    "Imperial Court"
                ]
            },
            "Government and Politics": {
                "japan-1905": [
                    "Politics"
                ],
                "japan-1910": [
                    "Politics"
                ],
                "japan-1920-21": [
                    "Politics"
                ],
                "japan-1930": [
                    "Politics and Local Government"
                ],
                "japan-1935": [
                    "Government",
                    "Parties and Politics"
                ],
                "japan-1939-40": [
                    "Government",
                    "Parties and Politics"
                ],
                "japan-1946-48": [
                    "Government",
                    "Parties and Politics"
                ]
            },
            "Local Government": {
                "japan-1905": [
                    "Local Administration"
                ],
                "japan-1910": [
                    "Local Administration"
                ],
                "japan-1920-21": [
                    "Local Government"
                ],
                "japan-1930": [
                    "Politics and Local Government"
                ]
            },
            "Civil and Military Service": {
                "japan-1920-21": [
                    "Civil and Military Service"
                ],
                "japan-1930": [
                    "Civil and Military Service"
                ]
            },
            "Diplomacy and Foreign Relations": {
                "japan-1905": [
                    "Diplomacy and Dip'tic and Consular Services"
                ],
                "japan-1910": [
                    "Diplomacy and Diplomatic Service"
                ],
                "japan-1920-21": [
                    "Diplomacy"
                ],
                "japan-1930": [
                    "Diplomacy"
                ],
                "japan-1935": [
                    "Foreign Relations"
                ],
                "japan-1939-40": [
                    "Foreign Relations"
                ]
            },
            "Army, Navy and National Defence": {
                "japan-1905": [
                    "Army and the Navy"
                ],
                "japan-1910": [
                    "Army and the Navy"
                ],
                "japan-1920-21": [
                    "The Army, Navy and Aviation"
                ],
                "japan-1930": [
                    "National Defence"
                ],
                "japan-1935": [
                    "National Defence"
                ],
                "japan-1939-40": [
                    "National Defence"
                ]
            },
            "Finance": {
                "japan-1905": [
                    "Finances",
                    "War Finance"
                ],
                "japan-1910": [
                    "Finances"
                ],
                "japan-1920-21": [
                    "Finance"
                ],
                "japan-1930": [
                    "Finance"
                ],
                "japan-1935": [
                    "Public Finance"
                ],
                "japan-1939-40": [
                    "Public Finance"
                ],
                "japan-1946-48": [
                    "Public Finance"
                ]
            },
            "Banking": {
                "japan-1905": [
                    "Banks and Banking Business"
                ],
                "japan-1910": [
                    "Banks and Banking Business"
                ],
                "japan-1920-21": [
                    "Banks and Banking Business"
                ],
                "japan-1930": [
                    "Banks and Banking Business"
                ],
                "japan-1935": [
                    "Banking and the Money Market"
                ],
                "japan-1939-40": [
                    "Banking and the Money Market"
                ],
                "japan-1946-48": [
                    "Banking and Money Market"
                ]
            },
            "Insurance": {
                "japan-1920-21": [
                    "Insurance"
                ],
                "japan-1930": [
                    "Insurance"
                ],
                "japan-1935": [
                    "Insurance"
                ],
                "japan-1939-40": [
                    "Insurance"
                ],
                "japan-1946-48": [
                    "Insurance"
                ]
            },
            "Agriculture": {
                "japan-1905": [
                    "Agriculture"
                ],
                "japan-1910": [
                    "Agriculture"
                ],
                "japan-1920-21": [
                    "Agriculture"
                ],
                "japan-1930": [
                    "Agriculture"
                ],
                "japan-1935": [
                    "Agriculture"
                ],
                "japan-1939-40": [
                    "Agriculture"
                ],
                "japan-1946-48": [
                    "Agriculture"
                ]
            },
            "Sericulture and Raw Silk": {
                "japan-1930": [
                    "Sericulture"
                ],
                "japan-1935": [
                    "Sericulture and Raw Silk"
                ],
                "japan-1939-40": [
                    "Sericulture and Raw Silk"
                ],
                "japan-1946-48": [
                    "Sericulture and Raw Silk"
                ]
            },
            "Forestry": {
                "japan-1905": [
                    "Forestry and Fishery"
                ],
                "japan-1910": [
                    "Forestry"
                ],
                "japan-1920-21": [
                    "Forestry"
                ],
                "japan-1930": [
                    "Forestry"
                ],
                "japan-1935": [
                    "Forestry"
                ],
                "japan-1939-40": [
                    "Forestry"
                ],
                "japan-1946-48": [
                    "Forestry"
                ]
            },
            "Fisheries": {
                "japan-1905": [
                    "Forestry and Fishery"
                ],
                "japan-1910": [
                    "Fishery"
                ],
                "japan-1920-21": [
                    "Fishery"
                ],
                "japan-1930": [
                    "Fishery"
                ],
                "japan-1935": [
                    "Fisheries"
                ],
                "japan-1939-40": [
                    "Fisheries"
                ],
                "japan-1946-48": [
                    "Fisheries"
                ]
            },
            "Mining": {
                "japan-1905": [
                    "Mines and Mining"
                ],
                "japan-1910": [
                    "Mines and Mining"
                ],
                "japan-1920-21": [
                    "Mines and Mining"
                ],
                "japan-1930": [
                    "Mines and Mining"
                ],
                "japan-1935": [
                    "Mining"
                ],
                "japan-1939-40": [
                    "Mining"
                ],
                "japan-1946-48": [
                    "Mining"
                ]
            },
            "Industry": {
                "japan-1905": [
                    "Manufacturing Industry"
                ],
                "japan-1910": [
                    "Industry"
                ],
                "japan-1920-21": [
                    "Industry"
                ],
                "japan-1930": [
                    "Industry"
                ],
                "japan-1935": [
                    "The Textile Industry",
                    "Machinery and Engineering",
                    "Miscellaneous Industries",
                    "Miscellaneous Industries (Continued)",
                    "Foodstuffs"
                ],
                "japan-1939-40": [
                    "The Textile Industry",
                    "Machinery and Engineering",
                    "Foodstuffs (Manufactured)",
                    "Chemical Industry",
                    "Miscellaneous Industries"
                ],
                "japan-1946-48": [
                    "Textile Industry",
                    "Chemical Industry",
                    "Miscellaneous Industries"
                ]
            },
            "Public Utilities": {
                "japan-1935": [
                    "Utilities"
                ],
                "japan-1939-40": [
                    "Utilities"
                ],
                "japan-1946-48": [
                    "Public Utilities"
                ]
            },
            "Patents, Designs and Trade-Marks": {
                "japan-1905": [
                    "Patents, Designs and Trade Marks"
                ],
                "japan-1910": [
                    "Patents, Trade-marks and Designs"
                ],
                "japan-1920-21": [
                    "Patents, Designs, Trade-Marks and Utility Models"
                ]
            },
            "Home Trade and Commerce": {
                "japan-1905": [
                    "Mercantile Establishments"
                ],
                "japan-1910": [
                    "Home Trade",
                    "Economic Corporations"
                ],
                "japan-1920-21": [
                    "Trade"
                ],
                "japan-1930": [
                    "Trade"
                ],
                "japan-1935": [
                    "Home Trade and Commerce"
                ],
                "japan-1939-40": [
                    "Commerce and Industry"
                ]
            },
            "Foreign Trade": {
                "japan-1905": [
                    "Foreign Trade"
                ],
                "japan-1910": [
                    "Foreign Trade"
                ],
                "japan-1920-21": [
                    "Foreign Trade"
                ],
                "japan-1930": [
                    "Foreign Trade"
                ],
                "japan-1935": [
                    "Foreign Trade"
                ],
                "japan-1939-40": [
                    "Foreign Trade"
                ],
                "japan-1946-48": [
                    "Foreign Trade"
                ]
            },
            "Communications (Post, Telegraph, Telephone)": {
                "japan-1905": [
                    "Communications",
                    "Communications (Post, Telegraph and Telephone)"
                ],
                "japan-1910": [
                    "Communications"
                ],
                "japan-1920-21": [
                    "Communications"
                ],
                "japan-1930": [
                    "Post, Telegraph & Telephone"
                ],
                "japan-1935": [
                    "Communications"
                ],
                "japan-1939-40": [
                    "Communications"
                ],
                "japan-1946-48": [
                    "Communications"
                ]
            },
            "Railways and Land Transport": {
                "japan-1905": [
                    "Railways"
                ],
                "japan-1910": [
                    "Railways"
                ],
                "japan-1920-21": [
                    "Railways"
                ],
                "japan-1930": [
                    "Railways"
                ],
                "japan-1935": [
                    "Land and Air Transportation"
                ],
                "japan-1939-40": [
                    "Land and Air Transportation"
                ],
                "japan-1946-48": [
                    "Transportation"
                ]
            },
            "Shipping and Shipbuilding": {
                "japan-1905": [
                    "Mercantile Marine"
                ],
                "japan-1910": [
                    "Mercantile Marine"
                ],
                "japan-1920-21": [
                    "Mercantile Marine & Shipbuilding Industry"
                ],
                "japan-1930": [
                    "Shipping and Shipbuilding"
                ],
                "japan-1935": [
                    "Sea Transportation"
                ],
                "japan-1939-40": [
                    "Sea Transportation"
                ],
                "japan-1946-48": [
                    "Transportation"
                ]
            },
            "Public Works and Construction": {
                "japan-1910": [
                    "Construction & Public Works"
                ],
                "japan-1920-21": [
                    "Public Works"
                ],
                "japan-1930": [
                    "Construction"
                ]
            },
            "Education": {
                "japan-1905": [
                    "Education"
                ],
                "japan-1910": [
                    "Education"
                ],
                "japan-1920-21": [
                    "Education"
                ],
                "japan-1930": [
                    "Education"
                ],
                "japan-1935": [
                    "Education"
                ],
                "japan-1939-40": [
                    "Education"
                ],
                "japan-1946-48": [
                    "Education"
                ]
            },
            "Religion": {
                "japan-1905": [
                    "Religions"
                ],
                "japan-1910": [
                    "Religions and Religious Works"
                ],
                "japan-1920-21": [
                    "Religions and Religious Work"
                ],
                "japan-1930": [
                    "Religion and Religious Works"
                ],
                "japan-1935": [
                    "Religion"
                ],
                "japan-1939-40": [
                    "Religion"
                ],
                "japan-1946-48": [
                    "Religion"
                ]
            },
            "Justice, Police and Prisons": {
                "japan-1905": [
                    "Justice, Police and Sanitation"
                ],
                "japan-1910": [
                    "Justice, Prisons, Police and Sanitation"
                ],
                "japan-1920-21": [
                    "Justice, Prisons, Police and Sanitation"
                ],
                "japan-1930": [
                    "Justice, Police and Prisons"
                ],
                "japan-1935": [
                    "Justice and Police"
                ],
                "japan-1939-40": [
                    "Justice and Police"
                ],
                "japan-1946-48": [
                    "Justice and Police"
                ]
            },
            "Medicine and Sanitation": {
                "japan-1905": [
                    "Justice, Police and Sanitation"
                ],
                "japan-1910": [
                    "Justice, Prisons, Police and Sanitation"
                ],
                "japan-1920-21": [
                    "Justice, Prisons, Police and Sanitation"
                ],
                "japan-1930": [
                    "Medicine and Sanitation"
                ],
                "japan-1935": [
                    "Medicine and Sanitation"
                ],
                "japan-1939-40": [
                    "Medicine and Sanitation"
                ],
                "japan-1946-48": [
                    "Medicine and Sanitation"
                ]
            },
            "Charity, Relief and Social Work": {
                "japan-1910": [
                    "Charity and Relief"
                ],
                "japan-1920-21": [
                    "Charity and Relief"
                ],
                "japan-1930": [
                    "Social Problems and Facts"
                ],
                "japan-1935": [
                    "Social Problems and Social Works"
                ],
                "japan-1939-40": [
                    "Social Problems and Social Works"
                ],
                "japan-1946-48": [
                    "Social Work"
                ]
            },
            "Labour": {
                "japan-1910": [
                    "Social Politics & Labour Problems"
                ],
                "japan-1920-21": [
                    "Social Politics and Labor Problems"
                ],
                "japan-1930": [
                    "Labor"
                ],
                "japan-1935": [
                    "Labour and Labour Movements"
                ],
                "japan-1939-40": [
                    "Labour and Labour Movements"
                ],
                "japan-1946-48": [
                    "Labor and Labor Movement"
                ]
            },
            "Press and Publications": {
                "japan-1905": [
                    "The Press"
                ],
                "japan-1910": [
                    "The Press"
                ],
                "japan-1920-21": [
                    "Press and Publication"
                ],
                "japan-1930": [
                    "Press and Publication"
                ],
                "japan-1935": [
                    "Press and Publications"
                ],
                "japan-1939-40": [
                    "Press and Publications"
                ],
                "japan-1946-48": [
                    "Press and Publications"
                ]
            },
            "Arts, Literature and Music": {
                "japan-1910": [
                    "Arts and Crafts of Modern Japan"
                ],
                "japan-1920-21": [
                    "Arts and Crafts"
                ],
                "japan-1930": [
                    "Arts and Crafts"
                ],
                "japan-1935": [
                    "Literature, Arts and Music"
                ],
                "japan-1939-40": [
                    "Literature, Arts and Music"
                ],
                "japan-1946-48": [
                    "Literature, Arts and Music"
                ]
            },
            "Sports": {
                "japan-1920-21": [
                    "Sports and Amusements",
                    "Sports and Amusement"
                ],
                "japan-1930": [
                    "Sports"
                ],
                "japan-1935": [
                    "Sports"
                ],
                "japan-1939-40": [
                    "Sports"
                ],
                "japan-1946-48": [
                    "Sports"
                ]
            },
            "Amusements": {
                "japan-1920-21": [
                    "Sports and Amusements",
                    "Sports and Amusement"
                ],
                "japan-1930": [
                    "Amusements"
                ],
                "japan-1935": [
                    "Amusements and Calendar of Annual Events"
                ],
                "japan-1939-40": [
                    "Amusements and Calendar of Annual Events"
                ],
                "japan-1946-48": [
                    "Amusements and Calendar of Annual Events"
                ]
            },
            "Great Cities": {
                "japan-1930": [
                    "Six Premier Cities"
                ],
                "japan-1935": [
                    "Tokyo",
                    "Five Big Cities"
                ],
                "japan-1939-40": [
                    "Tokyo",
                    "Five Big Cities"
                ]
            },
            "Korea (Chosen)": {
                "japan-1905": [
                    "Korea"
                ],
                "japan-1910": [
                    "Korea"
                ],
                "japan-1920-21": [
                    "Chosen (Korea)"
                ],
                "japan-1930": [
                    "Chosen (Korea)"
                ],
                "japan-1935": [
                    "Chosen (Korea)"
                ],
                "japan-1939-40": [
                    "Chosen (Korea)",
                    "Chosen"
                ]
            },
            "Taiwan (Formosa)": {
                "japan-1905": [
                    "Formosa"
                ],
                "japan-1910": [
                    "Formosa"
                ],
                "japan-1920-21": [
                    "Taiwan (Formosa)"
                ],
                "japan-1930": [
                    "Taiwan (Formosa)"
                ],
                "japan-1935": [
                    "Taiwan (Formosa)"
                ],
                "japan-1939-40": [
                    "Taiwan (Formosa)"
                ]
            },
            "Karafuto (Saghalien)": {
                "japan-1910": [
                    "Karafuto"
                ],
                "japan-1920-21": [
                    "Karafuto (Saghalien)"
                ],
                "japan-1930": [
                    "Karafuto (Saghalien, Southern Half Below 50°)"
                ],
                "japan-1935": [
                    "Karafuto (Saghalien)"
                ],
                "japan-1939-40": [
                    "Karafuto (Saghalien)",
                    "Karafuto"
                ]
            },
            "South Manchuria and Manchoukuo": {
                "japan-1910": [
                    "South Manchuria"
                ],
                "japan-1920-21": [
                    "South Manchuria, the South Sea Islands and Tsingtao"
                ],
                "japan-1930": [
                    "South Manchuria & South Sea Islands",
                    "South Manchuria and the South Sea Islands"
                ],
                "japan-1935": [
                    "Manchoukuo"
                ],
                "japan-1939-40": [
                    "Manchoukuo"
                ]
            },
            "South Sea Islands": {
                "japan-1920-21": [
                    "South Manchuria, the South Sea Islands and Tsingtao"
                ],
                "japan-1930": [
                    "South Manchuria & South Sea Islands",
                    "South Manchuria and the South Sea Islands"
                ],
                "japan-1935": [
                    "South Sea Islands under Japan's Mandate"
                ],
                "japan-1939-40": [
                    "South Sea Islands under Japan's Mandate"
                ]
            },
            "Progress of Science": {
                "japan-1935": [
                    "Progress of Science"
                ],
                "japan-1939-40": [
                    "Progress of Science"
                ]
            },
            "Customs Tariff": {
                "japan-1905": [
                    "Appendix: Import Tariff List"
                ],
                "japan-1935": [
                    "Appendix: Customs Tariff"
                ]
            }
        }
    },
    "china": {
        "name": "The China Year Book",
        "books": [
            "china-1912",
            "china-1922",
            "china-1929-30",
            "china-1938"
        ],
        "topics": {
            "Calendar": {
                "china-1912": [
                    "Calendars"
                ],
                "china-1938": [
                    "Calendar"
                ]
            },
            "General Information: Area and Population": {
                "china-1912": [
                    "The Chinese Empire"
                ],
                "china-1922": [
                    "Area and Population of China",
                    "Geography"
                ],
                "china-1929-30": [
                    "General Information"
                ],
                "china-1938": [
                    "General Information"
                ]
            },
            "Fauna": {
                "china-1912": [
                    "Fauna"
                ],
                "china-1922": [
                    "Fauna"
                ]
            },
            "Climate and Meteorology": {
                "china-1912": [
                    "Climate and Meteorology"
                ],
                "china-1922": [
                    "Climate & Meteorology"
                ],
                "china-1938": [
                    "The Climate of China"
                ]
            },
            "People and Language": {
                "china-1912": [
                    "People and Language"
                ],
                "china-1922": [
                    "People & Language"
                ]
            },
            "Products and Agriculture": {
                "china-1912": [
                    "Products"
                ],
                "china-1922": [
                    "Products"
                ],
                "china-1929-30": [
                    "Products—General, Pastoral and Agricultural"
                ]
            },
            "Mines and Minerals": {
                "china-1912": [
                    "Mines and Mining"
                ],
                "china-1922": [
                    "Mines and Minerals"
                ],
                "china-1929-30": [
                    "Mines and Minerals"
                ],
                "china-1938": [
                    "Mineral Industry"
                ]
            },
            "Money, Currency and Banking": {
                "china-1912": [
                    "Money, Weights and Measures"
                ],
                "china-1922": [
                    "Money, Weights & Measures",
                    "Currency"
                ],
                "china-1929-30": [
                    "Currency, Banks, Weights and Measures"
                ],
                "china-1938": [
                    "Currency and Banking"
                ]
            },
            "Manufactures and Industry": {
                "china-1912": [
                    "Manufactures"
                ],
                "china-1922": [
                    "Manufactures"
                ],
                "china-1938": [
                    "Modern Chinese Industries"
                ]
            },
            "Commerce": {
                "china-1912": [
                    "Commerce"
                ],
                "china-1922": [
                    "Commerce"
                ],
                "china-1929-30": [
                    "Trade and Commerce"
                ],
                "china-1938": [
                    "The Foreign Trade of China"
                ]
            },
            "Customs Revenue and Trade Statistics": {
                "china-1912": [
                    "Trade Statistics",
                    "Trade Statistics—Silk",
                    "Trade Statistics—Tea",
                    "Trade Statistics—Bullion",
                    "Trade Statistics—Bullion and Specie"
                ],
                "china-1922": [
                    "Customs Revenue and Trade Statistics"
                ],
                "china-1929-30": [
                    "Customs Revenue and Trade Returns"
                ],
                "china-1938": [
                    "Customs Revenue and Trade Statistics"
                ]
            },
            "Customs Tariff": {
                "china-1922": [
                    "The Chinese Customs Tariff"
                ],
                "china-1929-30": [
                    "Customs Import Tariff of the Republic of China"
                ],
                "china-1938": [
                    "Customs Import Tariff of the Republic of China"
                ]
            },
            "Communications": {
                "china-1912": [
                    "Communications",
                    "The Chinese Imperial Post Office"
                ],
                "china-1922": [
                    "Communications"
                ],
                "china-1929-30": [
                    "Communications—Railways and Roads",
                    "Communications—Posts, Telegraphs and Aviation"
                ],
                "china-1938": [
                    "Communications"
                ]
            },
            "Government": {
                "china-1912": [
                    "The Government",
                    "Constitutional Reform"
                ],
                "china-1922": [
                    "The Chinese Government"
                ],
                "china-1929-30": [
                    "The Chinese Government",
                    "The Kuomintang"
                ],
                "china-1938": [
                    "The Kuomintang and the Government"
                ]
            },
            "Army and Navy": {
                "china-1912": [
                    "Defence",
                    "The Navy"
                ],
                "china-1922": [
                    "Defence"
                ],
                "china-1929-30": [
                    "Army and Navy"
                ],
                "china-1938": [
                    "Army and Navy"
                ]
            },
            "Finance": {
                "china-1912": [
                    "Finance"
                ],
                "china-1922": [
                    "Finance",
                    "The New Consortium"
                ],
                "china-1929-30": [
                    "Finance"
                ],
                "china-1938": [
                    "Finance"
                ]
            },
            "Shipping": {
                "china-1912": [
                    "Shipping"
                ],
                "china-1929-30": [
                    "Shipping"
                ],
                "china-1938": [
                    "Shipping"
                ]
            },
            "Education": {
                "china-1912": [
                    "Education"
                ],
                "china-1922": [
                    "Education"
                ],
                "china-1929-30": [
                    "Education"
                ],
                "china-1938": [
                    "Education"
                ]
            },
            "Religions": {
                "china-1912": [
                    "Religions"
                ],
                "china-1922": [
                    "Religions"
                ],
                "china-1929-30": [
                    "Religions"
                ],
                "china-1938": [
                    "Religions"
                ]
            },
            "Public Justice": {
                "china-1922": [
                    "Public Justice"
                ],
                "china-1929-30": [
                    "Public Justice"
                ],
                "china-1938": [
                    "Public Justice"
                ]
            },
            "River Conservancy and Harbours": {
                "china-1922": [
                    "River Conservancy & Harbour Works"
                ],
                "china-1929-30": [
                    "River Conservancy and Harbour Works"
                ],
                "china-1938": [
                    "River Conservancy and Harbours"
                ]
            },
            "Public Health": {
                "china-1929-30": [
                    "Public Health and Medical Events during 1927 and 1928"
                ],
                "china-1938": [
                    "Public Health"
                ]
            },
            "Labour": {
                "china-1929-30": [
                    "Labour"
                ],
                "china-1938": [
                    "Labour"
                ]
            },
            "Colonies, Leased Territories and Concessions": {
                "china-1929-30": [
                    "Colonies, Leased Territories and Settlements"
                ],
                "china-1938": [
                    "Colonies, Leased Territories, Concessions, Etc.",
                    "Colonies, Leased Territories, Concessions, etc."
                ]
            },
            "Greater China": {
                "china-1929-30": [
                    "Greater China"
                ],
                "china-1938": [
                    "Greater China"
                ]
            },
            "International Problems": {
                "china-1922": [
                    "China's War & Post-War Problems"
                ],
                "china-1929-30": [
                    "China's International Problems"
                ]
            },
            "Miscellaneous": {
                "china-1912": [
                    "Miscellaneous"
                ],
                "china-1922": [
                    "Miscellaneous"
                ],
                "china-1929-30": [
                    "Miscellaneous"
                ],
                "china-1938": [
                    "Miscellaneous"
                ]
            }
        }
    },
    "china-handbook": {
        "name": "China Handbook",
        "books": [
            "china-1937-43",
            "china-1950"
        ],
        "topics": {
            "General Information": {
                "china-1937-43": [
                    "Chapter I. General Information",
                    "General Information"
                ],
                "china-1950": [
                    "General Information"
                ]
            },
            "Government Structure": {
                "china-1937-43": [
                    "Government Structure"
                ],
                "china-1950": [
                    "Government Structure"
                ]
            },
            "Political Parties": {
                "china-1937-43": [
                    "The Kuomintang"
                ],
                "china-1950": [
                    "Political Parties"
                ]
            },
            "Public Finance": {
                "china-1937-43": [
                    "Public Finance"
                ],
                "china-1950": [
                    "Public Finance"
                ]
            },
            "Communications": {
                "china-1937-43": [
                    "Communications"
                ],
                "china-1950": [
                    "Communications",
                    "Postal Service and Tele-Communications"
                ]
            },
            "Courts, Police and Prisons": {
                "china-1937-43": [
                    "Courts and Prisons"
                ],
                "china-1950": [
                    "Judicial System and Police"
                ]
            },
            "Military Affairs and Defence": {
                "china-1937-43": [
                    "Military Affairs"
                ],
                "china-1950": [
                    "National Defense"
                ]
            },
            "Education": {
                "china-1937-43": [
                    "Education and Research"
                ],
                "china-1950": [
                    "Education"
                ]
            },
            "Industry": {
                "china-1937-43": [
                    "Industry and Labor"
                ],
                "china-1950": [
                    "Industry"
                ]
            },
            "Labour": {
                "china-1937-43": [
                    "Industry and Labor"
                ],
                "china-1950": [
                    "Labor"
                ]
            },
            "Mineral Resources": {
                "china-1937-43": [
                    "Mineral Resources"
                ],
                "china-1950": [
                    "Mineral Resources"
                ]
            },
            "Money and Banking": {
                "china-1937-43": [
                    "Money and Banking"
                ],
                "china-1950": [
                    "Banking"
                ]
            },
            "Foreign Trade": {
                "china-1937-43": [
                    "Foreign Trade"
                ],
                "china-1950": [
                    "Foreign Trade"
                ]
            },
            "Agriculture": {
                "china-1937-43": [
                    "Agricultural Economy"
                ],
                "china-1950": [
                    "Agriculture",
                    "Food",
                    "Forestry, Animal Husbandry and Fisheries",
                    "Land"
                ]
            },
            "Prices": {
                "china-1937-43": [
                    "Price and Commodity Control"
                ],
                "china-1950": [
                    "Commodity Prices"
                ]
            },
            "Public Health and Medicine": {
                "china-1937-43": [
                    "Public Health and Medicine"
                ],
                "china-1950": [
                    "Public Health and Medicine"
                ]
            },
            "The Press": {
                "china-1937-43": [
                    "The Press"
                ],
                "china-1950": [
                    "The Press"
                ]
            },
            "Relief": {
                "china-1937-43": [
                    "Relief Activities"
                ],
                "china-1950": [
                    "Relief and Rehabilitation"
                ]
            }
        }
    },
    "korea-jijo": {
        "name": "朝鮮事情 (Chōsen jijō)",
        "books": [
            "korea-1935",
            "korea-1940",
            "korea-1942",
            "korea-1943",
            "korea-1944"
        ],
        "topics": {
            "總說 General Survey": {
                "korea-1935": [
                    "第一章 總說"
                ],
                "korea-1940": [
                    "一 總說"
                ],
                "korea-1942": [
                    "一 總說"
                ],
                "korea-1943": [
                    "一 總說"
                ],
                "korea-1944": [
                    "一 總說"
                ]
            },
            "行政 Administration": {
                "korea-1940": [
                    "二 行政組織"
                ],
                "korea-1942": [
                    "二 行政"
                ],
                "korea-1943": [
                    "二 行政"
                ]
            },
            "財政 Finance": {
                "korea-1935": [
                    "第六章 財政及經濟"
                ],
                "korea-1940": [
                    "三 財政"
                ],
                "korea-1942": [
                    "三 財政"
                ],
                "korea-1943": [
                    "九 財政"
                ],
                "korea-1944": [
                    "九 財政"
                ]
            },
            "金融 Banking": {
                "korea-1935": [
                    "第六章 財政及經濟"
                ],
                "korea-1940": [
                    "一四 金融"
                ],
                "korea-1942": [
                    "四 金融"
                ],
                "korea-1943": [
                    "一〇 金融"
                ],
                "korea-1944": [
                    "一〇 金融"
                ]
            },
            "教育 Education": {
                "korea-1935": [
                    "第五章 教育"
                ],
                "korea-1940": [
                    "四 教育"
                ],
                "korea-1942": [
                    "一五 教育"
                ],
                "korea-1943": [
                    "一五 教育"
                ],
                "korea-1944": [
                    "一五 教育"
                ]
            },
            "地籍圖・林野圖及地形圖 Maps": {
                "korea-1935": [
                    "第十九章 地籍圖・林野圖及地形圖"
                ],
                "korea-1940": [
                    "五 地籍圖・林野圖及地形圖"
                ]
            },
            "警察 Police": {
                "korea-1935": [
                    "第十六章 警察"
                ],
                "korea-1940": [
                    "一〇 警察"
                ]
            },
            "衞生 Public Health": {
                "korea-1935": [
                    "第十七章 衞生"
                ],
                "korea-1940": [
                    "一一 衛生"
                ],
                "korea-1942": [
                    "二〇 衞生"
                ],
                "korea-1943": [
                    "二〇 衞生"
                ],
                "korea-1944": [
                    "二〇 衞生"
                ]
            },
            "專賣 Monopolies": {
                "korea-1935": [
                    "第七章 專賣"
                ],
                "korea-1940": [
                    "一二 專賣"
                ],
                "korea-1942": [
                    "一二 專賣"
                ],
                "korea-1943": [
                    "一二 專賣"
                ],
                "korea-1944": [
                    "一二 專賣"
                ]
            },
            "交通・通信 Transport and Communications": {
                "korea-1935": [
                    "第二章 交通"
                ],
                "korea-1940": [
                    "一三 交通通信"
                ],
                "korea-1942": [
                    "一三 交通・通信"
                ],
                "korea-1943": [
                    "一三 交通・通信"
                ],
                "korea-1944": [
                    "一三 交通・通信"
                ]
            },
            "農業 Agriculture": {
                "korea-1935": [
                    "第八章 農業"
                ],
                "korea-1940": [
                    "一五 農業",
                    "一七 農山漁村の振興・更生事業"
                ],
                "korea-1942": [
                    "五 農業"
                ],
                "korea-1943": [
                    "三 農業"
                ],
                "korea-1944": [
                    "三 農業"
                ]
            },
            "林業 Forestry": {
                "korea-1935": [
                    "第十二章 林業"
                ],
                "korea-1940": [
                    "一六 林業"
                ],
                "korea-1942": [
                    "六 林業"
                ],
                "korea-1943": [
                    "四 林業"
                ],
                "korea-1944": [
                    "四 林業"
                ]
            },
            "水產業 Fisheries": {
                "korea-1935": [
                    "第十四章 水產業"
                ],
                "korea-1940": [
                    "一八 水産業"
                ],
                "korea-1942": [
                    "七 水產業"
                ],
                "korea-1943": [
                    "五 水產業"
                ],
                "korea-1944": [
                    "五 水產業"
                ]
            },
            "鑛業 Mining": {
                "korea-1935": [
                    "第十三章 鑛業"
                ],
                "korea-1940": [
                    "一九 鑛業"
                ],
                "korea-1942": [
                    "八 鑛業"
                ],
                "korea-1943": [
                    "六 鑛業"
                ],
                "korea-1944": [
                    "六 鑛業"
                ]
            },
            "工業 Manufacturing Industry": {
                "korea-1935": [
                    "第十章 工業"
                ],
                "korea-1940": [
                    "二〇 工業"
                ],
                "korea-1942": [
                    "九 工業"
                ],
                "korea-1943": [
                    "七 工業"
                ],
                "korea-1944": [
                    "七 工業"
                ]
            },
            "商業 Commerce": {
                "korea-1935": [
                    "第九章 商業"
                ],
                "korea-1940": [
                    "二一 商業"
                ],
                "korea-1942": [
                    "一〇 商業"
                ],
                "korea-1943": [
                    "八 商業"
                ],
                "korea-1944": [
                    "八 商業"
                ]
            },
            "貿易 Trade": {
                "korea-1935": [
                    "第十一章 貿易"
                ],
                "korea-1940": [
                    "二三 貿易"
                ],
                "korea-1942": [
                    "一一 貿易"
                ],
                "korea-1943": [
                    "一一 貿易"
                ],
                "korea-1944": [
                    "一一 貿易"
                ]
            },
            "軍事 Military Affairs": {
                "korea-1935": [
                    "第二十二章 軍事"
                ],
                "korea-1940": [
                    "二六 軍事"
                ],
                "korea-1942": [
                    "二六 軍事"
                ],
                "korea-1943": [
                    "二六 軍事"
                ],
                "korea-1944": [
                    "二六 軍事"
                ]
            },
            "在外朝鮮人 Koreans Abroad": {
                "korea-1940": [
                    "二七 在外朝鮮人に對する保護施設"
                ],
                "korea-1942": [
                    "二七 在外朝鮮人に對する保護施設"
                ],
                "korea-1943": [
                    "二七 在外朝鮮人に對する保護施設"
                ],
                "korea-1944": [
                    "二七 在外朝鮮人に對する保護施設"
                ]
            },
            "附錄 參考統計表 Reference Statistical Tables": {
                "korea-1940": [
                    "附錄 參考統計表"
                ],
                "korea-1942": [
                    "附錄 參考統計表"
                ],
                "korea-1943": [
                    "附錄 參考統計表"
                ],
                "korea-1944": [
                    "附錄 參考統計表"
                ]
            },
            "附錄 朝鮮地圖 Map of Korea (place list)": {
                "korea-1940": [
                    "附錄 朝鮮地圖"
                ],
                "korea-1942": [
                    "附錄 朝鮮地圖"
                ],
                "korea-1943": [
                    "附錄 朝鮮地圖"
                ],
                "korea-1944": [
                    "附錄 朝鮮地圖"
                ]
            }
        }
    }
}

# Annual Report on Reforms and Progress / Administration of Chosen (English, Government-General), 1911-12 to 1929-30.
# Combined chapters (e.g. "Finance and Economy", "Production and Industry") sit under several topics.
_KA_BOOKS = ["korea-1907", "korea-1908-09", "korea-1909-10", "korea-1910-11", "korea-1911-12", "korea-1912-13", "korea-1913-14", "korea-1914-15", "korea-1915-16", "korea-1916-17",
             "korea-1917-18", "korea-1918-21", "korea-1921-22", "korea-1922-23", "korea-1923-24", "korea-1924-25",
             "korea-1926-27", "korea-1927-28", "korea-1928-29", "korea-1929-30"]
_KA = {
    "General survey and population": {
        "Front Matter": "*", "Introduction": "*", "General Remarks": "*",
        "I. Central Administration": "*", "I. General Administration": "*", "I. Government Organization": "*",
        "Government Organization": "*"},
    "Local administration": {
        "II. Local Administration": "*", "XVIII. Local Administration": "*", "Local Administration": "*"},
    "Justice and prisons": {"III. Justice": "*", "XIV. Justice": "*", "Justice": "*"},
    "Police and peace and order": {"IV. Peace and Order": "*", "XV. Peace and Order": "*", "Police": "*"},
    "Finance": {"V. Finance": "*", "II. Finance": "*", "Finance": "*", "Finance and Economy": "*"},
    "Currency and banking": {"VI. Currency, Banking, etc.": "*", "VI. Currency and Banking": "*",
                             "IV. Currency, Banking, etc.": "*", "Economic Conditions": "*", "Finance and Economy": "*"},
    "Government undertakings and monopolies": {"VII. Government Undertakings": "*", "III. Government Undertakings": "*",
                                               "Finance and Economy": "*"},
    "Civil engineering": {"VIII. Civil Engineering Works": "*", "VIII. Civil Engineering": "*",
                          "VII. Civil Engineering Works": "*", "Civil Engineering": "*", "XVII. Investigation Works": "*"},
    "Communications and transport": {"IX. Communications": "*", "VI. Traffic and Communication": "*", "Communications": "*"},
    "Commerce and foreign trade": {"X. Commerce": "*", "V. Foreign Trade": "*", "V. Trade": "*",
                                   "Economic Conditions": "*", "Finance and Economy": "*"},
    "Agriculture": {"XI. Agriculture": "*", "VIII. Agriculture": "*", "Industry": "*",
                    "Production and Industry": "*", "Industries": "*"},
    "Companies and manufacturing": {"XII. Trade and Industry": "*", "IX. Trade and Industry": "*", "Industry": "*",
                                    "Production and Industry": "*", "Industries": "*", "Economic Conditions": "*"},
    "Mining, forestry and fishery": {"XIII. Forestry": "*", "XIV. Mining": "*", "XV. Fishery": "*", "XV. Fishing": "*",
                                     "XIII. Mining, Forestry and Fishery": "*", "XIII. Mining": "*", "XIV. Forestry": "*",
                                     "X. Mining": "*", "XI. Forestry": "*", "XII. Fishery": "*", "Industry": "*",
                                     "Production and Industry": "*", "Industries": "*"},
    "Sanitation": {"XVI. Sanitation": "*", "XIV. Sanitation": "*", "Sanitation": "*", "Public Hygiene": "*"},
    "Education": {"XVII. Education": "*", "XV. Education": "*", "XIII. Education": "*", "Education": "*"},
    "Religion and charity": {"Shrines and Religion": "*", "Shrines and Religions": "*", "Charity and Relief": "*"},
    "Statistical appendix": {"Statistical Tables": "*", "Statistics": "*", "Tables": "*", "Appendix": "*"},
}
_KA_EXTRA = {  # 1907-1911 reports (user, 2026-10-28)
    "General survey and population": ["Introduction", "General", "Imperial Household", "Central Administration", "Administration"],
    "Local administration": ["Local Administration", "Japanese Settlement Municipality Administration"],
    "Justice and prisons": ["Judiciary", "Justice"],
    "Police and peace and order": ["Peace and Order", "Defence"],
    "Finance": ["Finance"],
    "Currency and banking": ["Currency", "Banking, Etc", "Currency, Banking, Etc"],
    "Government undertakings and monopolies": ["Government Undertakings", "Public Undertakings"],
    "Communications and transport": ["Communications"],
    "Commerce and foreign trade": ["Commerce", "Foreign Commerce"],
    "Agriculture": ["Agriculture", "Agricultural, and Industrial"],
    "Companies and manufacturing": ["Trade and Industry", "Agricultural, and Industrial"],
    "Mining, forestry and fishery": ["Mining", "Forestry", "Fishery", "Mining, Forestry and Fishing", "Mining, Forestry and Fishery"],
    "Sanitation": ["Sanitation"],
    "Education": ["Education", "Education, Etc"],
    "Religion and charity": ["Charities"],
}
import re as _re
def _kan(c): return _re.sub(r'[^a-z, ]', '', _re.sub(r'^[IVXL]+\.\s*', '', str(c or '')).lower()).strip(' ,')


def _ka_topics():
    import json, os
    d = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data")
    chs = {}
    for b in _KA_BOOKS:
        f = os.path.join(d, b + ".json")
        if os.path.exists(f):
            with open(f, encoding="utf-8") as fh:
                chs[b] = list(dict.fromkeys(t.get("chapter") for t in json.load(fh)))
    out = {}
    for topic, names in _KA.items():
        extra = {_kan(x) for x in _KA_EXTRA.get(topic, [])} | {_kan(x) for x in names}
        m = {b: [c for c in cs if c in names or (b in _KA_BOOKS[:4] and _kan(c) in extra)] for b, cs in chs.items()}
        m = {b: v for b, v in m.items() if v}
        if len(m) >= 2:
            out[topic] = m
    return out


SERIES["korea-annual"] = {"name": "Annual Report on Reforms and Progress / Administration of Chosen",
                          "books": _KA_BOOKS, "topics": _ka_topics()}


_JT = ["japan-tokei-1930", "japan-tokei-1935", "japan-tokei-1938", "japan-tokei-1940"]
_jt = lambda z, a, b, c: {k: v for k, v in zip(_JT, (z, a, b, c)) if v}
SERIES["japan-tokei"] = {"name": "日本帝國統計年鑑 (Statistical Yearbook of the Empire of Japan)", "books": _JT, "topics": {
    "Weights, measures and currency": _jt(None, ["度量衡比較及合數", "貨幣純分比價及爲替相場"], ["度量衡比較及合數", "貨幣純分比價及爲替相場"], ["度量衡比較、合數及略算法"]),
    "Land and climate": _jt(["1 土地及氣象"], ["1 土地及氣象"], ["1 土地"], ["1 土地"]),
    "Population": _jt(["2 人口"], ["2 人口"], ["2 人口"], ["2 人口"]),
    "Agriculture, forestry and fisheries": _jt(["3 農林及水產"], ["3 農林及水産"], ["3 農林及水産"], ["3 農林及水產"]),
    "Mining and industry": _jt(["4 鑛業及工業"], ["4 鑛業及工業"], ["4 鑛業及工業"], ["4 工業"]),
    "Commerce and banking": _jt(["5 商業及金融"], ["5 商業及金融"], ["5 商業及金融", "15 産業團體"], ["5 商業及金融"]),
    "Foreign trade": _jt(["6 貿易"], ["6 貿易"], ["6 貿易"], ["6 貿易"]),
    "Transport and communications": _jt(["7 交通"], ["7 交通"], ["7 交通"], ["7 交通"]),
    "Social work and welfare": _jt(["8 社會事業"], ["8 社會事業"], ["8 社會事業"], ["8 厚生"]),
    "Labour": _jt(["9 勞働"], ["9 勞働"], ["9 勞働及職業紹介"], ["9 勞働"]),
    "Education, shrines and religion": _jt(["10 敎育及宗敎"], ["10 教育及宗教"], ["10 教育、神社及宗教"], ["10 教育、神社及宗教"]),
    "Police, public health and disasters": _jt(["11 警察、衛生及災害"], ["11 警察、衞生及災害"], ["11 警察、衛生及災害"], ["11 警察、衛生及災害"]),
    "Justice": _jt(["12 司法"], ["12 司法"], ["12 司法"], ["12 司法"]),
    "Public finance": _jt(["13 財政"], ["13 財政"], ["13 財政"], ["13 財政"]),
    "Elections, officials, military, honours and pensions": _jt(["14 選擧、官公吏、軍事及恩賞"], ["14 選擧、官公吏、軍事及恩賞"], ["14 選擧、官公吏、軍事及恩賞"], ["14 恩給其ノ他"]),
    "International tables": _jt(["國際統計表"], ["國際統計表"], ["國際統計表"], None)}}
# 第45回 (1926): 36 smaller chapters, mapped onto the same topics (user, 2026-12-01); its 36th chapter (colonies and
# Hokkaidō) and the list of sources have no counterpart in the later editions
_JT26 = {"Weights, measures and currency": ["16 貨幣及度量衡"], "Land and climate": ["1 土地", "2 氣象"],
         "Population": ["3 人口"],
         "Agriculture, forestry and fisheries": ["4 農業", "5 家畜及家禽", "6 山林及狩獵", "7 漁業及製鹽"],
         "Mining and industry": ["8 鑛業", "9 工業及賃金", "13 電氣事業及瓦斯事業"],
         "Commerce and banking": ["11 內國商業物價及會社", "12 産業組合及同業組合", "17 銀行及金融", "18 保險"],
         "Foreign trade": ["10 外國貿易"], "Transport and communications": ["14 交通", "15 通信及郵便爲替貯金"],
         "Social work and welfare": ["19 官廳現業員共濟組合", "20 救育及慈惠"],
         "Labour": ["25 勞働調査", "26 職業紹介", "27 勞働爭議及小作爭議"],
         "Education, shrines and religion": ["23 教育", "24 社寺及教會"],
         "Police, public health and disasters": ["21 災害", "22 衞生", "28 警察"],
         "Justice": ["29 裁判及登記", "30 行刑"], "Public finance": ["32 財政"],
         "Elections, officials, military, honours and pensions": ["31 陸軍及海軍", "33 爵位勳章及褒章", "34 議員選擧", "35 官吏公吏及恩給"]}
SERIES["japan-tokei"]["books"] = ["japan-tokei-1926"] + _JT
for _k, _v in _JT26.items():
    SERIES["japan-tokei"]["topics"][_k] = {"japan-tokei-1926": _v, **SERIES["japan-tokei"]["topics"][_k]}
# 1921 (第三十九回): Roman-numbered chapters; the colonies chapter XXXIV has no topic of its own (as in 1926)
_JT21 = {"Weights, measures and currency": ["XVI 貨幣及度量衡"], "Land and climate": ["I 土地", "II 氣象"],
         "Population": ["III 人口"],
         "Agriculture, forestry and fisheries": ["IV 農業", "V 家畜及家禽", "VI 山林及狩獵", "VII 漁業及製鹽"],
         "Mining and industry": ["VIII 鑛業", "IX 工業及賃金", "XIII 電氣事業及瓦斯事業"],
         "Commerce and banking": ["XI 內國商業及會社", "XII 產業組合及同業組合", "XVII 銀行及金融", "XVIII 保險"],
         "Foreign trade": ["X 外國貿易"], "Transport and communications": ["XIV 交通", "XV 通信及郵便爲替貯金事業"],
         "Social work and welfare": ["XIX 官廳使用現業員共濟組合", "XX 救育及慈惠"],
         "Education, shrines and religion": ["XXIII 敎育", "XXIV 社寺及敎會"],
         "Police, public health and disasters": ["XXI 災害", "XXII 衛生", "XXV 警察"],
         "Justice": ["XXVI 裁判及登記", "XXVII 監獄"], "Public finance": ["XXX 財政"],
         "Elections, officials, military, honours and pensions": ["XXVIII 陸軍", "XXIX 海軍", "XXXI 爵位勳章及褒章", "XXXII 議員選擧",
                                                                 "XXXIII 官吏公吏及恩給"]}
SERIES["japan-tokei"]["books"] = ["japan-tokei-1921"] + SERIES["japan-tokei"]["books"]
for _k, _v in _JT21.items():
    SERIES["japan-tokei"]["topics"][_k] = {"japan-tokei-1921": _v, **SERIES["japan-tokei"]["topics"][_k]}
# 1915 (第三十四回): chapters I–XXXIII named as in 1921; its separate chapters XXXIV–XXXVIII (Hokkaidō, Korea, Taiwan,
# Karafuto, Kwantung) have no topic of their own (as the 1921 colonies chapter)
SERIES["japan-tokei"]["books"] = ["japan-tokei-1915"] + SERIES["japan-tokei"]["books"]
for _k, _v in _JT21.items():
    SERIES["japan-tokei"]["topics"][_k] = {"japan-tokei-1915": _v, **SERIES["japan-tokei"]["topics"][_k]}
# 1937 (第五十六回) and 1939 (第五十八回), added 2026-12-09; same chapters as 1935/1938 (1937's 摘要表 summary tables have
# no topic of their own; 1939's 15 産業團體 goes with commerce and banking, as in 1938)
_JTWM = ["度量衡比較及合數", "貨幣純分比價及爲替相場"]
_JT37 = {"Weights, measures and currency": _JTWM, "Land and climate": ["1 土地"], "Population": ["2 人口"],
         "Agriculture, forestry and fisheries": ["3 農林及水産"], "Mining and industry": ["4 鑛業及工業"],
         "Commerce and banking": ["5 商業及金融"], "Foreign trade": ["6 貿易"], "Transport and communications": ["7 交通"],
         "Social work and welfare": ["8 社會事業"], "Labour": ["9 勞働"], "Education, shrines and religion": ["10 教育及宗教"],
         "Police, public health and disasters": ["11 警察、衛生及災害"], "Justice": ["12 司法"], "Public finance": ["13 財政"],
         "Elections, officials, military, honours and pensions": ["14 選擧、官公吏、軍事及恩賞"], "International tables": ["國際統計表"]}
_JT39 = {"Weights, measures and currency": _JTWM, "Land and climate": ["1 土地"], "Population": ["2 人口"],
         "Agriculture, forestry and fisheries": ["3 農林及水産"], "Mining and industry": ["4 鑛業及工業"],
         "Commerce and banking": ["5 商業及金融", "15 産業團體"], "Foreign trade": ["6 貿易"],
         "Transport and communications": ["7 交通"], "Social work and welfare": ["8 社會事業"], "Labour": ["9 勞働及職業紹介"],
         "Education, shrines and religion": ["10 教育、神社及宗教"], "Police, public health and disasters": ["11 警察、衞生及災害"],
         "Justice": ["12 司法"], "Public finance": ["13 財政"], "Elections, officials, military, honours and pensions": ["14 選擧、官公吏及恩賞"],
         "International tables": ["國際統計表"]}
_b = SERIES["japan-tokei"]["books"]
_b.insert(_b.index("japan-tokei-1938"), "japan-tokei-1937")
_b.insert(_b.index("japan-tokei-1940"), "japan-tokei-1939")
for _new, _map in (("japan-tokei-1937", _JT37), ("japan-tokei-1939", _JT39)):
    for _k, _v in _map.items():
        _t = SERIES["japan-tokei"]["topics"][_k]
        _o = [x for x in _b if x in _t or x == _new]
        SERIES["japan-tokei"]["topics"][_k] = {x: (_v if x == _new else _t[x]) for x in _o}
# 1936 (第五十五回), added 2026-12-10; chapters as 1937, but 1 is named 土地及氣象 (its 摘要表 has no topic of its own)
_JT36 = dict(_JT37, **{"Weights, measures and currency": ["貨幣純分比價及爲替相場"], "Land and climate": ["1 土地及氣象"],
                       "Police, public health and disasters": ["11 警察、衞生及災害"]})
_b.insert(_b.index("japan-tokei-1937"), "japan-tokei-1936")
for _k, _v in _JT36.items():
    _t = SERIES["japan-tokei"]["topics"][_k]
    _o = [x for x in _b if x in _t or x == "japan-tokei-1936"]
    SERIES["japan-tokei"]["topics"][_k] = {x: (_v if x == "japan-tokei-1936" else _t[x]) for x in _o}
# 1931 (第五十回), added 2026-12-24; chapters as 1930 (its 摘要表 has no topic of its own)
_JT31 = {"Land and climate": ["1 土地及氣象"], "Population": ["2 人口"], "Agriculture, forestry and fisheries": ["3 農林及水産"],
         "Mining and industry": ["4 鑛業及工業"], "Commerce and banking": ["5 商業及金融"], "Foreign trade": ["6 貿易"],
         "Transport and communications": ["7 交通"], "Social work and welfare": ["8 社會事業"], "Labour": ["9 勞働"],
         "Education, shrines and religion": ["10 敎育及宗敎"], "Police, public health and disasters": ["11 警察、衞生及災害"],
         "Justice": ["12 司法"], "Public finance": ["13 財政"],
         "Elections, officials, military, honours and pensions": ["14 選擧、官公吏、軍事及恩賞"], "International tables": ["國際統計表"]}
_b.insert(_b.index("japan-tokei-1935"), "japan-tokei-1931")
for _k, _v in _JT31.items():
    _t = SERIES["japan-tokei"]["topics"][_k]
    _o = [x for x in _b if x in _t or x == "japan-tokei-1931"]
    SERIES["japan-tokei"]["topics"][_k] = {x: (_v if x == "japan-tokei-1931" else _t[x]) for x in _o}
# 1932 (第五十一回), added 2026-12-24; chapters as 1931 (its 摘要表 has no topic of its own)
_JT32 = {"Land and climate": ["1 土地及氣象"], "Population": ["2 人口"], "Agriculture, forestry and fisheries": ["3 農林及水産"],
         "Mining and industry": ["4 鑛業及工業"], "Commerce and banking": ["5 商業及金融"], "Foreign trade": ["6 貿易"],
         "Transport and communications": ["7 交通"], "Social work and welfare": ["8 社會事業"], "Labour": ["9 勞働"],
         "Education, shrines and religion": ["10 敎育及宗敎"], "Police, public health and disasters": ["11 警察、衞生及災害"],
         "Justice": ["12 司法"], "Public finance": ["13 財政"],
         "Elections, officials, military, honours and pensions": ["14 選擧、官公吏、軍事及恩賞"], "International tables": ["國際統計表"]}
_b.insert(_b.index("japan-tokei-1935"), "japan-tokei-1932")
for _k, _v in _JT32.items():
    _t = SERIES["japan-tokei"]["topics"][_k]
    _o = [x for x in _b if x in _t or x == "japan-tokei-1932"]
    SERIES["japan-tokei"]["topics"][_k] = {x: (_v if x == "japan-tokei-1932" else _t[x]) for x in _o}
# 1933 (第五十二回), added 2026-12-24; chapters as 1932 (its 摘要表 has no topic of its own)
_JT33 = {"Land and climate": ["1 土地及氣象"], "Population": ["2 人口"], "Agriculture, forestry and fisheries": ["3 農林及水産"],
         "Mining and industry": ["4 鑛業及工業"], "Commerce and banking": ["5 商業及金融"], "Foreign trade": ["6 貿易"],
         "Transport and communications": ["7 交通"], "Social work and welfare": ["8 社會事業"], "Labour": ["9 勞働"],
         "Education, shrines and religion": ["10 敎育及宗敎"], "Police, public health and disasters": ["11 警察、衞生及災害"],
         "Justice": ["12 司法"], "Public finance": ["13 財政"],
         "Elections, officials, military, honours and pensions": ["14 選擧、官公吏、軍事及恩賞"], "International tables": ["國際統計表"]}
_b.insert(_b.index("japan-tokei-1935"), "japan-tokei-1933")
for _k, _v in _JT33.items():
    _t = SERIES["japan-tokei"]["topics"][_k]
    _o = [x for x in _b if x in _t or x == "japan-tokei-1933"]
    SERIES["japan-tokei"]["topics"][_k] = {x: (_v if x == "japan-tokei-1933" else _t[x]) for x in _o}
# 1934 (第五十三回), added 2026-12-24; chapters as 1933 (its 摘要表 has no topic of its own)
_JT34 = {"Land and climate": ["1 土地及氣象"], "Population": ["2 人口"], "Agriculture, forestry and fisheries": ["3 農林及水産"],
         "Mining and industry": ["4 鑛業及工業"], "Commerce and banking": ["5 商業及金融"], "Foreign trade": ["6 貿易"],
         "Transport and communications": ["7 交通"], "Social work and welfare": ["8 社會事業"], "Labour": ["9 勞働"],
         "Education, shrines and religion": ["10 敎育及宗敎"], "Police, public health and disasters": ["11 警察、衞生及災害"],
         "Justice": ["12 司法"], "Public finance": ["13 財政"],
         "Elections, officials, military, honours and pensions": ["14 選擧、官公吏、軍事及恩賞"], "International tables": ["國際統計表"]}
_b.insert(_b.index("japan-tokei-1935"), "japan-tokei-1934")
for _k, _v in _JT34.items():
    _t = SERIES["japan-tokei"]["topics"][_k]
    _o = [x for x in _b if x in _t or x == "japan-tokei-1934"]
    SERIES["japan-tokei"]["topics"][_k] = {x: (_v if x == "japan-tokei-1934" else _t[x]) for x in _o}
# 1927 (第四十六回), added 2026-12-24; chapters as 1926, with international tables (its 摘要表 and the colonies chapter have
# no topic of their own)
_JT27 = dict(_JT26, **{"International tables": ["國際統計表"]})
_b.insert(_b.index("japan-tokei-1930"), "japan-tokei-1927")
for _k, _v in _JT27.items():
    _t = SERIES["japan-tokei"]["topics"][_k]
    _o = [x for x in _b if x in _t or x == "japan-tokei-1927"]
    SERIES["japan-tokei"]["topics"][_k] = {x: (_v if x == "japan-tokei-1927" else _t[x]) for x in _o}
# 1928 (第四十七回), added 2026-12-24; chapters as 1930 (衞 for 衛 in chapter 11)
_JT28 = dict(_JT31, **{"Agriculture, forestry and fisheries": ["3 農林及水產"], "Police, public health and disasters": ["11 警察、衞生及災害"]})
_b.insert(_b.index("japan-tokei-1930"), "japan-tokei-1928")
for _k, _v in _JT28.items():
    _t = SERIES["japan-tokei"]["topics"][_k]
    _o = [x for x in _b if x in _t or x == "japan-tokei-1928"]
    SERIES["japan-tokei"]["topics"][_k] = {x: (_v if x == "japan-tokei-1928" else _t[x]) for x in _o}


# 1929 (第四十八回), added 2026-12-24
_JT29 = dict(_JT31, **{"Agriculture, forestry and fisheries": ["3 農林及水產"], "Police, public health and disasters": ["11 警察、衛生及災害"]})
_b.insert(_b.index("japan-tokei-1930"), "japan-tokei-1929")
for _k, _v in _JT29.items():
    _t = SERIES["japan-tokei"]["topics"][_k]
    _o = [x for x in _b if x in _t or x == "japan-tokei-1929"]
    SERIES["japan-tokei"]["topics"][_k] = {x: (_v if x == "japan-tokei-1929" else _t[x]) for x in _o}


_NY = ["nanyo-tokei-1932", "nanyo-tokei-1933", "nanyo-tokei-1934", "nanyo-tokei-1935", "nanyo-tokei-1936", "nanyo-tokei-1937",
       "nanyo-tokei-1938", "nanyo-tokei-1939"]
_NYCH = [("Land and climate", "I 土地及氣象", "1 土地"), ("Population", "II 戶口", "2 戸口"), ("Administration", "III 行政", "3 行政"),
         ("Police", "IV 警察", "4 警察"), ("Public health", "V 衛生", "5 衞生"), ("Justice and prisons", "VI 司法行刑", "6 司法行刑"),
         ("Education", "VII 敎育", "7 敎育"), ("Religion", "VIII 宗敎", "8 宗敎"), ("Industry", "IX 產業", "9 產業"),
         ("Transport and communications", "X 交通及通信", "10 交通及通信"), ("Finance and prices", "XI 金融", "11 金融"),
         ("Trade", "XII 貿易", "12 貿易"), ("Public finance", "XIII 財政", "13 財政"), ("Social work", "XIV 社會事業", "14 社會事業"),
         ("Appendix", "附錄", "附錄")]
def _ny_topics():  # chapters are numbered alike in every edition (I/1 … XIV/14, 附錄); match by number
    import json, os
    d = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data")
    ROMAN = {r: i for i, r in enumerate("I II III IV V VI VII VIII IX X XI XII XIII XIV".split(), 1)}
    num = lambda c: ROMAN.get(str(c).split()[0], None) or (int(str(c).split()[0]) if str(c).split()[0].isdigit() else str(c))
    out = {}
    for b in _NY:
        f = os.path.join(d, b + ".json")
        if not os.path.exists(f): continue
        for c in dict.fromkeys(t.get("chapter") for t in json.load(open(f, encoding="utf-8"))):
            for k, (t, a, _) in enumerate(_NYCH, 1):
                if num(c) == (k if a != "附錄" else "附錄"): out.setdefault(t, {}).setdefault(b, []).append(c)
    return out
SERIES["nanyo-tokei"] = {"name": "南洋廳統計年鑑 (Statistical Yearbook of the South Seas Government)", "books": _NY,
                         "topics": _ny_topics()}

# Japan's annual report to the League of Nations on the South Sea Islands: English editions and the Japanese edition
# (日本帝國委任統治地域行政年報) of the same report (user, 2026-10-28)
_SM = ["mandate-report-1925", "gyosei-nenpo-1928", "gyosei-nenpo-1929", "mandate-report-1930", "mandate-report-1931"]
_SMK = [("General remarks, area and climate", ["General Remarks", "總說"]),
        ("Administration, police and justice", ["Administration", "行政一般", "Justice"]),
        ("Finance", ["Financ", "財政"]),
        ("Education", ["Education", "敎育", "教育"]),
        ("Religion", ["Religion", "宗敎", "宗教"]),
        ("Industry, land and labour", ["Industry", "產業", "産業", "Land System", "土地制度", "Labour", "勞働", "Mining"]),
        ("Communications, navigation and trade", ["Communication", "通信", "Navigation", "Trade", "貿易"]),
        ("Welfare of the islanders and population", ["Well-being", "福祉", "Population", "人口"]),
        ("Public health", ["Public Health", "衞生年報", "衛生年報"]),
        ("Laws and regulations", ["Laws", "法令"])]
def _sm_topics():
    import json, os
    d = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data")
    out = {}
    for b in _SM:
        f = os.path.join(d, b + ".json")
        if not os.path.exists(f): continue
        for c in dict.fromkeys(t.get("chapter") for t in json.load(open(f, encoding="utf-8"))):
            for t, keys in _SMK:
                if c and any(k in c for k in keys):
                    out.setdefault(t, {}).setdefault(b, []).append(c); break
    return out
SERIES["south-seas-mandate"] = {"name": "Annual Report to the League of Nations on the South Sea Islands (English and Japanese editions)",
                                "books": _SM, "topics": _sm_topics()}


# Extra series / editions added from topicmaps/<series>.json (2026-10-28): {"name": ..., "books": [...], "topics":
# {topic: {slug: [chapter names]}}}. Books are merged into an existing series (kept in date order by slug); topics
# merged chapter by chapter. Topics present in only one edition are dropped.
def _merge_topicmaps():
    import json, os, glob, re
    for f in sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), "topicmaps", "*.json"))):
        d = json.load(open(f, encoding="utf-8")); k = os.path.basename(f)[:-5]
        S = SERIES.setdefault(k, {"name": d.get("name", k), "books": [], "topics": {}})
        S["books"] = sorted(set(S["books"]) | set(d.get("books", [])), key=lambda b: (re.search(r"(18|19)\d\d", b).group(0) if re.search(r"(18|19)\d\d", b) else "9999", b))
        for t, m in d.get("topics", {}).items():
            T = S["topics"].setdefault(t, {})
            for b, chs in m.items():
                T[b] = list(dict.fromkeys(T.get(b, []) + list(chs)))
        S["topics"] = {t: m for t, m in S["topics"].items() if len(m) >= 2}
_merge_topicmaps()

# 中華民國統計提要 (Statistical Abstract of the Republic of China): 1935 (36 classes) and 1947 (8 sections) (user, 2026-11-10)
_CT = ["china-tongji-1935", "china-tongji-1947"]
_CT_TOPICS = {
    "Area and population": {"china-tongji-1935": ["第一類 疆界與地勢", "第十類 人口"], "china-tongji-1947": ["第一類 土地與人口"]},
    "Agriculture, forestry and land": {"china-tongji-1935": ["第十九類 土地", "第二十類 農業", "第二十一類 林業", "第二十二類 漁業", "第二十三類 畜牧"],
                                        "china-tongji-1947": ["第二類 農業"]},
    "Mining, industry, commerce and prices": {"china-tongji-1935": ["第二十四類 礦業", "第二十五類 工業", "第二十六類 商業", "第二十七類 貿易", "第二十八類 物價"],
                                              "china-tongji-1947": ["第三類 礦工商業"]},
    "Public finance and banking": {"china-tongji-1935": ["第二十九類 金融", "第三十類 財政"], "china-tongji-1947": ["第四類 財政與金融"]},
    "Communications": {"china-tongji-1935": ["第三十一類 郵政", "第三十二類 電政", "第三十三類 公路", "第三十四類 鐵路", "第三十五類 航政", "第三十六類 水利及公用事業"],
                       "china-tongji-1947": ["第五類 交通"]},
    "Education": {"china-tongji-1935": ["第十三類 教育"], "china-tongji-1947": ["第六類 教育"]},
    "Social affairs and public health": {"china-tongji-1935": ["第十一類 勞工", "第十二類 合作事業", "第十四類 社會病態", "第十五類 衛生", "第十六類 保衛", "第十七類 救濟", "第十八類 人民團體"],
                                         "china-tongji-1947": ["第七類 社會與衛生"]},
    "Government, justice and officials": {"china-tongji-1935": ["第四類 政治組織與行政", "第五類 法制", "第六類 司法", "第七類 官吏與考試", "第八類 監察", "第九類 外交"],
                                          "china-tongji-1947": ["第八類 政治組織"]},
}
SERIES["china-tongji"] = {"name": "中華民國統計提要 (Statistical Abstract of the Republic of China)", "books": _CT, "topics": _CT_TOPICS}


# 朝鮮防疫統計 (Korea epidemic-prevention statistics): editions with the same 76 numbered tables in three parts
SERIES["korea-boeki"] = {"name": "朝鮮防疫統計 (Epidemic Prevention Statistics of Korea)",
                         "books": ["korea-boeki-1938", "korea-boeki-1939"],
                         "topics": {"Acute infectious diseases": {"korea-boeki-1938": ["傳染病"], "korea-boeki-1939": ["傳染病"]},
                                    "Chronic infectious diseases": {"korea-boeki-1938": ["慢性傳染病"], "korea-boeki-1939": ["慢性傳染病"]},
                                    "Endemic diseases": {"korea-boeki-1938": ["地方病"], "korea-boeki-1939": ["地方病"]}}}
SERIES["japan-kenchiku"] = {"name": "建築年鑑 (Architectural Yearbook, Architectural Institute of Japan)",
                            "books": ["japan-kenchiku-1938", "japan-kenchiku-1939", "japan-kenchiku-1940", "japan-kenchiku-1941", "japan-kenchiku-1942"],
                            "topics": {"Review of the year": {"japan-kenchiku-1938": ["II 建築界展望"], "japan-kenchiku-1939": ["II 建築界展望"], "japan-kenchiku-1941": ["III 建築界展望"], "japan-kenchiku-1940": ["II 建築界展望"], "japan-kenchiku-1942": ["II 建築界展望"]},
                                       "Building statistics": {"japan-kenchiku-1938": ["III 建築統計"], "japan-kenchiku-1939": ["III 建築統計"], "japan-kenchiku-1941": ["IV 建築統計"], "japan-kenchiku-1940": ["III 建築統計"], "japan-kenchiku-1942": ["III 建築統計"]},
                                       "Completed buildings": {"japan-kenchiku-1938": ["IV 竣功建築物"], "japan-kenchiku-1939": ["IV 竣功建築物"], "japan-kenchiku-1941": ["V 竣功建築物"], "japan-kenchiku-1940": ["IV 竣功建築物"], "japan-kenchiku-1942": ["VIII 雜誌主要寫眞索引"]},
                                       "Building laws": {"japan-kenchiku-1938": ["V 建築法規"], "japan-kenchiku-1939": ["V 建築法規"], "japan-kenchiku-1941": ["VI 建築關係法規", "VII 格規"], "japan-kenchiku-1940": ["V 建築法規"], "japan-kenchiku-1942": ["IV 建築關係法規"]},
                                       "Books, research and patents": {"japan-kenchiku-1938": ["VI 建築關係新刊圖書", "VIII 研究援助及表彰", "IX 特許、意匠登錄(建築關係)"],
                                                                       "japan-kenchiku-1939": ["VI 建築關係新刊圖書", "VIII 研究援助", "IX 特許・實用新案・意匠"],
                                                                       "japan-kenchiku-1941": ["VIII 建築關係新刊圖書", "X 研究援助"],
                                                                       "japan-kenchiku-1940": ["VII 建築關係新刊圖書", "IX 研究援助"],
                                                                       "japan-kenchiku-1942": ["VI 建築關係新刊圖書", "IX 研究援助"]},
                                       "Offices, societies, schools and journals": {"japan-kenchiku-1938": ["X 諸官公署に於ける主なる建築關係局課", "XI 建築關係團體", "XII 建築關係學校", "XIII 建築關係雜誌及新聞"],
                                                                                    "japan-kenchiku-1939": ["X 諸官公署に於ける主なる建築關係局課", "XI 建築關係團體", "XII 建築關係學校", "XIII 建築關係雜誌及新聞"],
                                                                                    "japan-kenchiku-1941": ["XII 帝國學士院及帝國藝術院會員", "XIII 諸官公署に於ける主なる建築關係局課及營團", "XIV 建築關係團體", "XV 建築關係學校及研究機關", "XVI 建築關係業者", "XVII 建築關係雜誌及新聞發行所"],
                                                                                    "japan-kenchiku-1940": ["XI 諸官公署に於ける主なる建築關係局課", "XII 建築關係團體", "XIII 建築關係學校", "XIV 建築關係雜誌及新聞"],
                                                                                    "japan-kenchiku-1942": ["VII 建築關係雜誌及新聞發行所", "XI 帝國學士院及帝國藝術院會員", "XII 諸官公署及營團に於ける建築關係職員", "XIII 建築關係團體竝統制組合", "XIV 建築關係教育及研究機關", "XV 諸會社に於ける營繕職員"]}}}

SERIES["china-smc"] = {"name": "Shanghai Municipal Council, Report and Budget", "books": ["china-smc-1880", "china-smc-1881", "china-smc-1882", "china-smc-1883", "china-smc-1885", "china-smc-1886", "china-smc-1887", "china-smc-1888", "china-smc-1889", "china-smc-1890", "china-smc-1891", "china-smc-1893", "china-smc-1904", "china-smc-1905", "china-smc-1908", "china-smc-1909", "china-smc-1911", "china-smc-1912", "china-smc-1913", "china-smc-1914", "china-smc-1915", "china-smc-1916", "china-smc-1917", "china-smc-1918", "china-smc-1919", "china-smc-1920", "china-smc-1921", "china-smc-1922", "china-smc-1925", "china-smc-1928", "china-smc-1932", "china-smc-1934", "china-smc-1936"], "topics": {"Council, ratepayers and survey of the year": {"china-smc-1934": ["Public Utilities", "Regulation of Industrial Conditions", "Ricsha Board", "Survey of 1934"], "china-smc-1936": ["Public Utilities", "Regulation of Industrial Conditions", "Ricsha Board", "Survey of 1936"], "china-smc-1932": ["Public Utilities", "Survey for 1932"], "china-smc-1928": ["Introduction", "Council Matters", "Semaphore Service and Chinese Study", "Pension List and Municipal Staff"], "china-smc-1925": ["Introduction", "Council Matters", "Semaphore Service", "Census", "Pension List and Municipal Staff"], "china-smc-1922": ["Introduction", "Council Matters", "Municipal Staff"], "china-smc-1921": ["Introduction", "Council Matters", "Municipal Staff"], "china-smc-1919": ["Council Matters", "Municipal Staff"], "china-smc-1920": ["Introduction", "Council Matters", "Census", "Municipal Staff"], "china-smc-1918": ["Introduction", "Council Matters", "Municipal Staff"], "china-smc-1917": ["Introduction", "Council Matters", "Municipal Staff"], "china-smc-1916": ["Introduction", "Council Matters", "Municipal Staff"], "china-smc-1915": ["Introduction", "Council Matters", "Municipal Staff", "Census"], "china-smc-1914": ["Introduction", "Council Matters", "Municipal Staff"], "china-smc-1913": ["Introduction", "Council Matters", "Municipal Staff"], "china-smc-1912": ["Introduction", "Council Matters", "Municipal Staff"], "china-smc-1911": ["Introduction", "Council Matters", "Municipal Staff"], "china-smc-1909": ["Introduction", "Council Matters", "Municipal Staff"], "china-smc-1908": ["Introduction", "Council Matters", "Municipal Staff"], "china-smc-1905": ["Introduction", "Council Matters", "Municipal Staff", "Census"], "china-smc-1904": ["Introduction", "Council Matters", "Municipal Staff"], "china-smc-1893": ["Introduction", "Council Matters"], "china-smc-1891": ["Council Matters"], "china-smc-1890": ["Council Matters", "Census", "Lighting", "Licences"], "china-smc-1889": ["Council Matters", "Lighting", "Licences"], "china-smc-1888": ["Council Matters", "Lighting", "Licences"], "china-smc-1887": ["Council Matters", "Lighting", "Licences"], "china-smc-1886": ["Council Matters", "Lighting", "Licences"], "china-smc-1885": ["Council Matters", "Census", "Lighting", "Licences"], "china-smc-1883": ["Council Matters", "Lighting", "Licences"], "china-smc-1882": ["Council Matters", "Lighting", "Licences"], "china-smc-1881": ["Council Matters", "Lighting", "Licences"], "china-smc-1880": ["Council Matters", "Census", "Lighting", "Licences"]}, "Volunteer Corps and Fire Brigade": {"china-smc-1934": ["Watch — Fire Brigade", "Watch — Volunteer Corps"], "china-smc-1936": ["Watch — Fire Brigade", "Watch — Volunteer Corps"], "china-smc-1932": ["Watch — Fire Brigade", "Watch — Volunteer Corps"], "china-smc-1928": ["Watch — Fire Brigade", "Watch — Volunteer Corps"], "china-smc-1925": ["Watch — Fire Brigade", "Watch — Volunteer Corps"], "china-smc-1922": ["Watch — Fire Brigade", "Watch — Volunteer Corps"], "china-smc-1921": ["Watch — Fire Brigade", "Watch — Volunteer Corps"], "china-smc-1919": ["Watch — Fire Brigade", "Watch — Volunteer Corps"], "china-smc-1920": ["Watch — Fire Brigade", "Watch — Volunteer Corps"], "china-smc-1918": ["Watch — Fire Brigade", "Watch — Volunteer Corps"], "china-smc-1917": ["Watch — Fire Brigade", "Watch — Volunteer Corps"], "china-smc-1916": ["Watch — Fire Brigade", "Watch — Volunteer Corps"], "china-smc-1915": ["Watch — Fire Brigade", "Watch — Volunteer Corps"], "china-smc-1914": ["Watch — Fire Brigade", "Watch — Volunteer Corps"], "china-smc-1913": ["Watch — Fire Brigade", "Watch — Volunteer Corps"], "china-smc-1912": ["Watch — Fire Brigade", "Watch — Volunteer Corps"], "china-smc-1911": ["Watch — Fire Brigade", "Watch — Volunteer Corps"], "china-smc-1909": ["Watch — Fire Brigade", "Watch — Volunteer Corps"], "china-smc-1908": ["Watch — Fire Brigade", "Watch — Volunteer Corps"], "china-smc-1905": ["Watch — Fire Brigade", "Watch — Volunteer Corps"], "china-smc-1904": ["Watch — Fire Brigade", "Watch — Volunteer Corps"], "china-smc-1893": ["Watch — Fire Brigade", "Watch — Volunteer Corps"], "china-smc-1891": ["Watch — Fire Brigade", "Watch — Volunteer Corps"], "china-smc-1890": ["Watch — Fire Brigade", "Watch — Volunteer Corps"], "china-smc-1889": ["Watch — Fire Brigade", "Watch — Volunteer Corps"], "china-smc-1888": ["Watch — Fire Brigade", "Watch — Volunteer Corps"], "china-smc-1887": ["Watch — Fire Brigade", "Watch — Volunteer Corps"], "china-smc-1886": ["Watch — Fire Brigade", "Watch — Volunteer Corps"], "china-smc-1885": ["Watch — Fire Brigade", "Watch — Volunteer Corps"], "china-smc-1883": ["Watch — Fire Brigade", "Watch — Volunteer Corps"], "china-smc-1882": ["Watch — Fire Brigade", "Watch — Volunteer Corps"], "china-smc-1881": ["Watch — Fire Brigade", "Watch — Volunteer Corps"], "china-smc-1880": ["Watch — Fire Brigade", "Watch — Volunteer Corps"]}, "Police, gaols and courts": {"china-smc-1934": ["Watch — Gaols", "Watch — Municipal Advocate's Report", "Watch — Police Force"], "china-smc-1936": ["Watch — Gaol Branch", "Watch — Municipal Advocate's Report", "Watch — Police Force"], "china-smc-1932": ["Watch — Gaol Branch", "Watch — Municipal Advocate's Report", "Watch — Police Force"], "china-smc-1928": ["Watch — Police Force"], "china-smc-1925": ["Watch — Police Force"], "china-smc-1922": ["Watch — Police Force"], "china-smc-1921": ["Watch — Police Force"], "china-smc-1919": ["Watch — Police Force"], "china-smc-1920": ["Watch — Police Force"], "china-smc-1918": ["Watch — Police Force"], "china-smc-1917": ["Watch — Police Force"], "china-smc-1916": ["Watch — Police Force"], "china-smc-1915": ["Watch — Police Force"], "china-smc-1914": ["Watch — Police Force"], "china-smc-1913": ["Watch — Police Force"], "china-smc-1912": ["Watch — Police Force"], "china-smc-1911": ["Watch — Police Force"], "china-smc-1909": ["Watch — Police Force"], "china-smc-1908": ["Watch — Police Force"], "china-smc-1905": ["Watch — Police Force"], "china-smc-1904": ["Watch — Police Force"], "china-smc-1893": ["Watch — Police Force"], "china-smc-1891": ["Watch — Police Force"], "china-smc-1890": ["Watch — Police Force"], "china-smc-1889": ["Watch — Police Force"], "china-smc-1888": ["Watch — Police Force"], "china-smc-1887": ["Watch — Police Force"], "china-smc-1886": ["Watch — Police Force"], "china-smc-1885": ["Watch — Police Force"], "china-smc-1883": ["Watch — Police Force"], "china-smc-1882": ["Watch — Police Force"], "china-smc-1881": ["Watch — Police Force"], "china-smc-1880": ["Watch — Police Force"]}, "Public health": {"china-smc-1934": ["Health"], "china-smc-1936": ["Health"], "china-smc-1932": ["Health"], "china-smc-1928": ["Health"], "china-smc-1925": ["Health", "Health — Hospitals, Pauper Burials and Milk Supply"], "china-smc-1922": ["Health"], "china-smc-1921": ["Health"], "china-smc-1919": ["Health"], "china-smc-1920": ["Health"], "china-smc-1918": ["Health"], "china-smc-1917": ["Health"], "china-smc-1916": ["Health"], "china-smc-1915": ["Health"], "china-smc-1914": ["Health"], "china-smc-1913": ["Health"], "china-smc-1912": ["Health"], "china-smc-1911": ["Health"], "china-smc-1909": ["Health"], "china-smc-1908": ["Health"], "china-smc-1905": ["Health"], "china-smc-1904": ["Health"], "china-smc-1893": ["Health"], "china-smc-1891": ["Health"], "china-smc-1890": ["Health"], "china-smc-1889": ["Health"], "china-smc-1888": ["Health"], "china-smc-1887": ["Health"], "china-smc-1886": ["Health"], "china-smc-1885": ["Health"], "china-smc-1883": ["Health"], "china-smc-1882": ["Health"], "china-smc-1881": ["Health"], "china-smc-1880": ["Health"]}, "Public works": {"china-smc-1934": ["Works"], "china-smc-1936": ["Works"], "china-smc-1932": ["Works"], "china-smc-1928": ["Works", "Works — Properties, Easements, Road Extensions and Land Commission", "Parks and Open Spaces", "Electricity Department"], "china-smc-1925": ["Works", "Works — Properties, Easements, Road Extensions and Land Commission", "Parks and Open Spaces", "Electricity Department", "Sewage Treatment and Disposal"], "china-smc-1922": ["Works", "Works — Properties, Easements, Road Extensions and Land Commission", "Parks and Open Spaces", "Electricity Department", "Sewage Treatment and Disposal"], "china-smc-1921": ["Works", "Works — Properties, Easements, Road Extensions and Land Commission", "Parks and Open Spaces", "Electricity Department"], "china-smc-1919": ["Works", "Works — Properties, Easements, Road Extensions and Land Commission", "Parks and Open Spaces", "Electricity Department", "Sewage Treatment and Disposal"], "china-smc-1920": ["Works", "Works — Properties, Easements, Road Extensions and Land Commission", "Parks and Open Spaces", "Electricity Department", "Sewage Treatment and Disposal"], "china-smc-1918": ["Works", "Works — Properties, Easements, Road Extensions and Land Commission", "Parks and Open Spaces", "Electricity Department", "Sewage Treatment and Disposal"], "china-smc-1917": ["Works", "Works — Properties, Easements, Road Extensions and Land Commission", "Parks and Open Spaces", "Electricity Department"], "china-smc-1916": ["Works", "Works — Properties, Easements, Road Extensions and Land Commission", "Parks and Open Spaces", "Electricity Department"], "china-smc-1915": ["Works", "Works — Properties, Easements, Road Extensions and Land Commission", "Parks and Open Spaces", "Electricity Department"], "china-smc-1914": ["Works", "Works — Properties, Easements, Road Extensions and Land Commission", "Parks and Open Spaces", "Electricity Department"], "china-smc-1913": ["Works", "Works — Properties, Easements, Road Extensions and Land Commission", "Parks and Open Spaces", "Electricity Department"], "china-smc-1912": ["Works", "Works — Properties, Easements, Road Extensions and Land Commission", "Parks and Open Spaces", "Electricity Department"], "china-smc-1911": ["Works", "Works — Properties, Easements, Road Extensions and Land Commission", "Parks and Open Spaces", "Electricity Department"], "china-smc-1909": ["Works", "Works — Properties, Easements, Road Extensions and Land Commission", "Parks and Open Spaces", "Electricity Department"], "china-smc-1908": ["Works", "Works — Properties, Easements, Road Extensions and Land Commission", "Electricity Department"], "china-smc-1905": ["Works", "Works — Properties, Easements, Road Extensions and Land Commission", "Electricity Department"], "china-smc-1904": ["Works", "Works — Properties, Easements, Road Extensions and Land Commission", "Electricity Department"], "china-smc-1893": ["Works", "Parks and Open Spaces", "Electricity Department"], "china-smc-1891": ["Works", "Parks and Open Spaces"], "china-smc-1890": ["Works", "Parks and Open Spaces"], "china-smc-1889": ["Works", "Parks and Open Spaces"], "china-smc-1888": ["Works", "Parks and Open Spaces"], "china-smc-1887": ["Works", "Parks and Open Spaces"], "china-smc-1886": ["Works", "Parks and Open Spaces"], "china-smc-1885": ["Works", "Parks and Open Spaces"], "china-smc-1883": ["Works", "Parks and Open Spaces"], "china-smc-1882": ["Works", "Parks and Open Spaces"], "china-smc-1881": ["Works", "Parks and Open Spaces"], "china-smc-1880": ["Works", "Parks and Open Spaces"]}, "Education, orchestra and library": {"china-smc-1934": ["Education", "Orchestra and Band", "Public Library"], "china-smc-1936": ["Education", "Public Library"], "china-smc-1932": ["Education", "Orchestra and Band"], "china-smc-1928": ["Education"], "china-smc-1925": ["Education", "Orchestra and Band", "Public Library"], "china-smc-1922": ["Education", "Orchestra and Band", "Public Library"], "china-smc-1921": ["Education", "Orchestra and Band"], "china-smc-1919": ["Education", "Orchestra and Band", "Public Library"], "china-smc-1920": ["Education", "Orchestra and Band", "Public Library"], "china-smc-1918": ["Education", "Orchestra and Band", "Public Library"], "china-smc-1917": ["Education", "Orchestra and Band", "Public Library"], "china-smc-1916": ["Education", "Orchestra and Band", "Public Library"], "china-smc-1915": ["Education", "Orchestra and Band", "Public Library"], "china-smc-1914": ["Education", "Orchestra and Band", "Public Library"], "china-smc-1913": ["Education", "Orchestra and Band", "Public Library"], "china-smc-1912": ["Education", "Orchestra and Band", "Public Library"], "china-smc-1911": ["Education", "Orchestra and Band"], "china-smc-1909": ["Education", "Orchestra and Band"], "china-smc-1908": ["Education", "Orchestra and Band"], "china-smc-1905": ["Education", "Orchestra and Band"], "china-smc-1904": ["Education", "Orchestra and Band"], "china-smc-1893": ["Education", "Orchestra and Band"], "china-smc-1891": ["Education", "Orchestra and Band"], "china-smc-1890": ["Education", "Orchestra and Band"], "china-smc-1889": ["Education", "Orchestra and Band"], "china-smc-1888": ["Education", "Orchestra and Band"], "china-smc-1887": ["Education", "Orchestra and Band"], "china-smc-1886": ["Education", "Orchestra and Band"], "china-smc-1885": ["Education", "Orchestra and Band"], "china-smc-1883": ["Education", "Orchestra and Band"], "china-smc-1882": ["Education", "Orchestra and Band"], "china-smc-1881": ["Education", "Orchestra and Band"], "china-smc-1880": ["Education", "Orchestra and Band"]}, "Treasurer's report and revenue": {"china-smc-1934": ["Finance — Treasurer's Report"], "china-smc-1936": ["Finance — Treasurer's Report"], "china-smc-1932": ["Finance — Treasurer's Report"], "china-smc-1928": ["Finance — Treasurer's Report", "Finance — Commissioner of Revenue's Report"], "china-smc-1925": ["Finance — Treasurer's Report", "Finance — Commissioner of Revenue's Report"], "china-smc-1922": ["Finance — Treasurer's Report", "Finance — Commissioner of Revenue's Report"], "china-smc-1921": ["Finance — Treasurer's Report", "Finance — Commissioner of Revenue's Report"], "china-smc-1919": ["Finance — Treasurer's Report", "Finance — Commissioner of Revenue's Report"], "china-smc-1920": ["Finance — Treasurer's Report", "Finance — Commissioner of Revenue's Report"], "china-smc-1918": ["Finance — Treasurer's Report", "Finance — Superintendent of Revenue's Report"], "china-smc-1917": ["Finance — Treasurer's Report", "Finance — Overseer of Taxes' Report"], "china-smc-1916": ["Finance — Treasurer's Report", "Finance — Overseer of Taxes' Report"], "china-smc-1915": ["Finance — Treasurer's Report", "Finance — Overseer of Taxes' Report"], "china-smc-1914": ["Finance — Treasurer's Report", "Finance — Overseer of Taxes' Report"], "china-smc-1913": ["Finance — Treasurer's Report", "Finance — Overseer of Taxes' Report"], "china-smc-1912": ["Finance — Treasurer's Report", "Finance — Overseer of Taxes' Report"], "china-smc-1911": ["Finance — Treasurer's Report", "Finance — Overseer of Taxes' Report"], "china-smc-1909": ["Finance — Overseer of Taxes' Report"], "china-smc-1908": ["Finance — Overseer of Taxes' Report"], "china-smc-1905": ["Finance — Overseer of Taxes' Report"], "china-smc-1904": ["Finance — Overseer of Taxes' Report"], "china-smc-1893": ["Finance — Overseer of Taxes' Report"], "china-smc-1891": ["Finance — Overseer of Taxes' Report"], "china-smc-1890": ["Finance — Overseer of Taxes' Report"], "china-smc-1889": ["Finance — Overseer of Taxes' Report"], "china-smc-1888": ["Finance — Overseer of Taxes' Report"], "china-smc-1887": ["Finance — Overseer of Taxes' Report"], "china-smc-1886": ["Finance — Overseer of Taxes' Report"], "china-smc-1885": ["Finance — Overseer of Taxes' Report"], "china-smc-1883": ["Finance — Overseer of Taxes' Report"], "china-smc-1882": ["Finance — Overseer of Taxes' Report"], "china-smc-1881": ["Finance — Overseer of Taxes' Report"], "china-smc-1880": ["Finance — Overseer of Taxes' Report"]}, "Financial statement, general": {"china-smc-1934": ["Finance — Financial Statement, General, 1934"], "china-smc-1936": ["Finance — Financial Statement, General, 1936"], "china-smc-1932": ["Finance — Financial Statement, General, 1932"], "china-smc-1928": ["Finance — Financial Statement, General, 1928"], "china-smc-1925": ["Finance — Financial Statement, General, 1925"], "china-smc-1922": ["Finance — Financial Statement, General, 1922"], "china-smc-1921": ["Finance — Financial Statement, General, 1921"], "china-smc-1919": ["Finance — Financial Statement, General, 1919"], "china-smc-1920": ["Finance — Financial Statement, General, 1920"], "china-smc-1918": ["Finance — Financial Statement, General, 1918"], "china-smc-1917": ["Finance — Financial Statement, General, 1917"], "china-smc-1916": ["Finance — Financial Statement, General, 1916"], "china-smc-1915": ["Finance — Financial Statement, General, 1915"], "china-smc-1914": ["Finance — Financial Statement, General, 1914"], "china-smc-1913": ["Finance — Financial Statement, General, 1913"], "china-smc-1912": ["Finance — Financial Statement, General, 1912"], "china-smc-1911": ["Finance — Financial Statement, General, 1911"], "china-smc-1909": ["Finance — Financial Statement, General, 1909"], "china-smc-1908": ["Finance — Financial Statement, General, 1908"], "china-smc-1905": ["Finance — Financial Statement, General, 1905"], "china-smc-1904": ["Finance — Financial Statement, General, 1904"], "china-smc-1893": ["Finance — Financial Statement, General, 1893"], "china-smc-1891": ["Finance — Financial Statement, General, 1891"], "china-smc-1890": ["Finance — Financial Statement, General, 1890"], "china-smc-1889": ["Finance — Financial Statement, General, 1889"], "china-smc-1888": ["Finance — Financial Statement, General, 1888"], "china-smc-1887": ["Finance — Financial Statement, General, 1887"], "china-smc-1886": ["Finance — Financial Statement, General, 1886"], "china-smc-1885": ["Finance — Financial Statement, General, 1885"], "china-smc-1883": ["Finance — Financial Statement, General, 1883"], "china-smc-1882": ["Finance — Financial Statement, General, 1882"], "china-smc-1881": ["Finance — Financial Statement, General, 1881"], "china-smc-1880": ["Finance — Financial Statement, General, 1880"]}, "Education accounts, balance sheet and schedules": {"china-smc-1934": ["Finance — Balance Sheet", "Finance — Comparative Statements and Schedules", "Finance — Financial Statement, Education, 1934", "Finance — Land, Buildings, Stock and Stores", "Finance — Working Accounts"], "china-smc-1936": ["Finance — Balance Sheet", "Finance — Comparative Statements and Schedules", "Finance — Financial Statement, Education, 1936", "Finance — Land, Buildings, Stock and Stores", "Finance — Working Accounts"], "china-smc-1932": ["Finance — Balance Sheet", "Finance — Comparative Statements and Schedules", "Finance — Financial Statement, Education, 1932", "Finance — Land, Buildings, Stock and Stores", "Finance — Working Accounts"], "china-smc-1928": ["Finance — Balance Sheet", "Finance — Comparative Statements and Schedules", "Finance — Financial Statement, Education, 1928", "Finance — Land, Buildings, Stock and Stores", "Finance — Working Accounts"], "china-smc-1925": ["Finance — Balance Sheet", "Finance — Comparative Statements and Schedules", "Finance — Financial Statement, Education, 1925", "Finance — Land, Buildings, Stock and Stores", "Finance — Working Accounts"], "china-smc-1922": ["Finance — Balance Sheet", "Finance — Comparative Statements and Schedules", "Finance — Financial Statement, Education, 1922", "Finance — Land, Buildings, Stock and Stores", "Finance — Working Accounts"], "china-smc-1921": ["Finance — Balance Sheet", "Finance — Comparative Statements and Schedules", "Finance — Financial Statement, Education, 1921", "Finance — Land, Buildings, Stock and Stores", "Finance — Working Accounts"], "china-smc-1919": ["Finance — Balance Sheet", "Finance — Comparative Statements and Schedules", "Finance — Financial Statement, Education, 1919", "Finance — Land, Buildings, Stock and Stores", "Finance — Working Accounts"], "china-smc-1920": ["Finance — Balance Sheet", "Finance — Comparative Statements and Schedules", "Finance — Financial Statement, Education, 1920", "Finance — Land, Buildings, Stock and Stores", "Finance — Working Accounts"], "china-smc-1918": ["Finance — Balance Sheet", "Finance — Comparative Statements and Schedules", "Finance — Financial Statement, Education, 1918", "Finance — Land, Buildings, Stock and Stores", "Finance — Working Accounts"], "china-smc-1917": ["Finance — Balance Sheet", "Finance — Comparative Statements and Schedules", "Finance — Financial Statement, Education, 1917", "Finance — Land, Buildings, Stock and Stores", "Finance — Working Accounts"], "china-smc-1916": ["Finance — Balance Sheet", "Finance — Comparative Statements and Schedules", "Finance — Financial Statement, Education, 1916", "Finance — Land, Buildings, Stock and Stores", "Finance — Working Accounts"], "china-smc-1915": ["Finance — Balance Sheet", "Finance — Comparative Statements and Schedules", "Finance — Financial Statement, Education, 1915", "Finance — Land, Buildings, Stock and Stores", "Finance — Working Accounts"], "china-smc-1914": ["Finance — Balance Sheet", "Finance — Comparative Statements and Schedules", "Finance — Financial Statement, Education, 1914", "Finance — Land, Buildings, Stock and Stores", "Finance — Working Accounts"], "china-smc-1913": ["Finance — Balance Sheet", "Finance — Comparative Statements and Schedules", "Finance — Financial Statement, Education, 1913", "Finance — Land, Buildings, Stock and Stores", "Finance — Working Accounts"], "china-smc-1912": ["Finance — Balance Sheet", "Finance — Comparative Statements and Schedules", "Finance — Financial Statement, Education, 1912", "Finance — Land, Buildings, Stock and Stores", "Finance — Working Accounts"], "china-smc-1911": ["Finance — Balance Sheet", "Finance — Comparative Statements and Schedules", "Finance — Financial Statement, Education, 1911", "Finance — Land, Buildings, Stock and Stores", "Finance — Working Accounts"], "china-smc-1909": ["Finance — Balance Sheet", "Finance — Comparative Statements and Schedules", "Finance — Financial Statement, Education, 1909", "Finance — Land, Buildings, Stock and Stores", "Finance — Working Accounts"], "china-smc-1908": ["Finance — Balance Sheet", "Finance — Financial Statement, Education, 1908", "Finance — Land, Buildings, Stock and Stores", "Finance — Working Accounts"], "china-smc-1905": ["Finance — Balance Sheet", "Finance — Comparative Statements and Schedules", "Finance — Financial Statement, Education, 1905", "Finance — Working Accounts"], "china-smc-1904": ["Finance — Balance Sheet", "Finance — Comparative Statements and Schedules", "Finance — Financial Statement, Education, 1904", "Finance — Working Accounts"], "china-smc-1893": ["Finance — Balance Sheet", "Finance — Comparative Statements and Schedules", "Finance — Financial Statement, Education, 1893", "Finance — Land, Buildings, Stock and Stores", "Finance — Working Accounts"], "china-smc-1891": ["Finance — Balance Sheet", "Finance — Comparative Statements and Schedules", "Finance — Land, Buildings, Stock and Stores", "Finance — Working Accounts"], "china-smc-1890": ["Finance — Balance Sheet", "Finance — Comparative Statements and Schedules", "Finance — Land, Buildings, Stock and Stores", "Finance — Working Accounts"], "china-smc-1889": ["Finance — Balance Sheet", "Finance — Comparative Statements and Schedules", "Finance — Land, Buildings, Stock and Stores", "Finance — Working Accounts"], "china-smc-1888": ["Finance — Balance Sheet", "Finance — Comparative Statements and Schedules", "Finance — Land, Buildings, Stock and Stores", "Finance — Working Accounts"], "china-smc-1887": ["Finance — Balance Sheet", "Finance — Comparative Statements and Schedules", "Finance — Land, Buildings, Stock and Stores", "Finance — Working Accounts"], "china-smc-1886": ["Finance — Balance Sheet", "Finance — Comparative Statements and Schedules", "Finance — Land, Buildings, Stock and Stores", "Finance — Working Accounts"], "china-smc-1885": ["Finance — Balance Sheet", "Finance — Comparative Statements and Schedules", "Finance — Land, Buildings, Stock and Stores", "Finance — Working Accounts"], "china-smc-1883": ["Finance — Balance Sheet", "Finance — Comparative Statements and Schedules", "Finance — Land, Buildings, Stock and Stores", "Finance — Working Accounts"], "china-smc-1882": ["Finance — Balance Sheet", "Finance — Comparative Statements and Schedules", "Finance — Land, Buildings, Stock and Stores", "Finance — Working Accounts"], "china-smc-1881": ["Finance — Balance Sheet", "Finance — Comparative Statements and Schedules", "Finance — Land, Buildings, Stock and Stores", "Finance — Working Accounts"], "china-smc-1880": ["Finance — Balance Sheet", "Finance — Comparative Statements and Schedules", "Finance — Land, Buildings, Stock and Stores", "Finance — Working Accounts"]}, "Budget: estimates, rates and fees": {"china-smc-1934": ["Budget 1935 — Estimates", "Budget 1935 — Rates, Taxes, Dues and Fees"], "china-smc-1936": ["Budget 1937 — Estimates", "Budget 1937 — Rates, Taxes, Dues and Fees"], "china-smc-1932": ["Budget 1933 — Estimates", "Budget 1933 — Rates, Taxes, Dues and Fees"], "china-smc-1928": ["Budget 1929 — Estimates and Rates, Taxes, Dues and Fees"], "china-smc-1925": ["Budget 1926 — Estimates and Rates, Taxes, Dues and Fees"], "china-smc-1922": ["Budget 1923 — Estimates and Rates, Taxes, Dues and Fees"], "china-smc-1921": ["Budget 1922 — Estimates and Rates, Taxes, Dues and Fees"], "china-smc-1919": ["Budget 1920 — Estimates and Rates, Taxes, Dues and Fees"], "china-smc-1920": ["Budget 1921 — Estimates and Rates, Taxes, Dues and Fees"], "china-smc-1918": ["Budget 1919 — Estimates and Rates, Taxes, Dues and Fees"], "china-smc-1917": ["Budget 1918 — Estimates and Rates, Taxes, Dues and Fees"], "china-smc-1916": ["Budget 1917 — Estimates and Rates, Taxes, Dues and Fees"], "china-smc-1915": ["Budget 1916 — Estimates and Rates, Taxes, Dues and Fees"], "china-smc-1914": ["Budget 1915 — Estimates and Rates, Taxes, Dues and Fees"], "china-smc-1913": ["Budget 1914 — Estimates and Rates, Taxes, Dues and Fees"], "china-smc-1912": ["Budget 1913 — Estimates and Rates, Taxes, Dues and Fees"], "china-smc-1911": ["Budget 1912 — Estimates and Rates, Taxes, Dues and Fees"], "china-smc-1909": ["Budget 1910 — Estimates and Rates, Taxes, Dues and Fees"], "china-smc-1908": ["Budget 1909 — Estimates and Rates, Taxes, Dues and Fees"], "china-smc-1905": ["Budget 1906 — Estimates and Rates, Taxes, Dues and Fees"], "china-smc-1904": ["Budget 1905 — Estimates and Rates, Taxes, Dues and Fees"]}, "Budget: general": {"china-smc-1934": ["Budget 1935 — General", "Budget 1935 — Schedule of Pensions"], "china-smc-1936": ["Budget 1937 — General", "Budget 1937 — Schedule of Pensions"], "china-smc-1932": ["Budget 1933 — General", "Budget 1933 — Schedule of Pensions"], "china-smc-1928": ["Budget 1929 — General", "Budget 1929 — Schedule of Pensions"], "china-smc-1925": ["Budget 1926 — General"], "china-smc-1922": ["Budget 1923 — General"], "china-smc-1921": ["Budget 1922 — General"], "china-smc-1919": ["Budget 1920 — General"], "china-smc-1920": ["Budget 1921 — General"], "china-smc-1918": ["Budget 1919 — General"], "china-smc-1917": ["Budget 1918 — General"], "china-smc-1916": ["Budget 1917 — General"], "china-smc-1915": ["Budget 1916 — General"], "china-smc-1914": ["Budget 1915 — General"], "china-smc-1913": ["Budget 1914 — General"], "china-smc-1912": ["Budget 1913 — General"], "china-smc-1911": ["Budget 1912 — General"], "china-smc-1909": ["Budget 1910 — General"], "china-smc-1908": ["Budget 1909 — General"], "china-smc-1905": ["Budget 1906 — General"], "china-smc-1904": ["Budget 1905 — General"], "china-smc-1893": ["Budget 1894 — General"], "china-smc-1891": ["Budget 1892 — General"], "china-smc-1890": ["Budget 1891 — General"], "china-smc-1889": ["Budget 1890 — General"], "china-smc-1888": ["Budget 1889 — General"], "china-smc-1887": ["Budget 1888 — General"], "china-smc-1886": ["Budget 1887 — General"], "china-smc-1885": ["Budget 1886 — General"], "china-smc-1883": ["Budget 1884 — General"], "china-smc-1882": ["Budget 1883 — General"], "china-smc-1881": ["Budget 1882 — General"], "china-smc-1880": ["Budget 1881 — General"]}, "Budget: education": {"china-smc-1934": ["Budget 1935 — Education"], "china-smc-1936": ["Budget 1937 — Education"], "china-smc-1932": ["Budget 1933 — Education"], "china-smc-1928": ["Budget 1929 — Education"], "china-smc-1925": ["Budget 1926 — Education"], "china-smc-1922": ["Budget 1923 — Education"], "china-smc-1921": ["Budget 1922 — Education"], "china-smc-1919": ["Budget 1920 — Education"], "china-smc-1920": ["Budget 1921 — Education"], "china-smc-1918": ["Budget 1919 — Education"], "china-smc-1917": ["Budget 1918 — Education"], "china-smc-1916": ["Budget 1917 — Education"], "china-smc-1915": ["Budget 1916 — Education"], "china-smc-1914": ["Budget 1915 — Education"], "china-smc-1913": ["Budget 1914 — Education"], "china-smc-1912": ["Budget 1913 — Education"], "china-smc-1911": ["Budget 1912 — Education"], "china-smc-1909": ["Budget 1910 — Education"], "china-smc-1908": ["Budget 1909 — Education"], "china-smc-1905": ["Budget 1906 — Education"], "china-smc-1904": ["Budget 1905 — Education"], "china-smc-1893": ["Budget 1894 — Education"]}}}
SERIES["japan-shokugyo-fujin"] = {"name": "職業婦人調査 (Surveys of Working Women, Central Employment Exchange Bureau)",
                                  "books": ["japan-shokugyo-fujin-1926", "japan-shokugyo-fujin-1927"],
                                  "topics": {"Survey method": {"japan-shokugyo-fujin-1926": ["緒言"], "japan-shokugyo-fujin-1927": ["緒言"]},
                                             "Survey results": {"japan-shokugyo-fujin-1926": ["第一章 調査概況"],
                                                                "japan-shokugyo-fujin-1927": ["第二章 職業別調査概況 一 タイピストの部", "第二章 職業別調査概況 二 事務員の部", "第二章 職業別調査概況 三 交換手の部", "第二章 職業別調査概況 四 店員の部", "第三章 勤務先別比較", "第四章 兩都市別比較"]},
                                             "Charts": {"japan-shokugyo-fujin-1926": ["附錄圖表"], "japan-shokugyo-fujin-1927": ["圖表"]}}}
SERIES["japan-kakei"] = {"name": "家計調査報告 (Household Budget Survey Reports, Cabinet Bureau of Statistics)",
  "books": ["japan-kakei-1931", "japan-kakei-1932", "japan-kakei-1933", "japan-kakei-1934", "japan-kakei-1935", "japan-kakei-1936", "japan-kakei-1937", "japan-kakei-1938", "japan-kakei-1939", "japan-kakei-1940"],
  "topics": {
    "Survey method and allotment": {"japan-kakei-1931": ["調査の要綱", "調査に關する諸法規", "調査の結果表章に用ひたる收入分類及支出分類"],
                                    "japan-kakei-1932": ["調查の要綱", "調查に關する諸法規", "調查の結果表章に用ひたる收入分類及支出分類"],
                                    "japan-kakei-1933": ["調査の要綱", "調査に關する諸法規", "調査の結果表章に用ひたる收入分類及支出分類"],
                                    "japan-kakei-1934": ["調査の要綱", "調査に關する諸法規", "調査の結果表章に用ひたる收入分類及支出分類"],
                                    "japan-kakei-1935": ["調査の要綱", "調査に關する諸規程", "調査の結果表章に用ひたる收入分類及支出分類"],
                                    "japan-kakei-1936": ["調査の要綱", "調査に關する諸規程", "調査の結果表章に用ひたる收入分類及支出分類"],
"japan-kakei-1937": ["調査の要綱", "調査に關する諸規程", "調査の結果表章に用ひたる收入分類及支出分類"],
                                    "japan-kakei-1938": ["調査の要綱", "調査に關する諸規程", "調査の結果表章に用ひたる收入分類及支出分類"],
                                    "japan-kakei-1939": ["一 統計表中の用語の解說", "五 調查に關する諸規程", "七 家計簿記入者割當表"],
                                    "japan-kakei-1940": ["一 統計表中の用語の解說", "五 調査に關する諸規程", "七 家計簿記入者割當表"]},
    "Household budgets": {"japan-kakei-1931": ["統計表", "結果の概要 第一部 給料生活者", "結果の概要 第二部 勞働者"],
                          "japan-kakei-1932": ["統計表", "結果の概要 第一部 給料生活者", "結果の概要 第二部 勞働者"],
                          "japan-kakei-1933": ["統計表", "結果の概要 第一部 給料生活者", "結果の概要 第二部 勞働者"],
                          "japan-kakei-1934": ["統計表", "結果の概要 第一部 給料生活者", "結果の概要 第二部 勞働者"],
                          "japan-kakei-1935": ["統計表", "結果の概要 第一部 給料生活者", "結果の概要 第二部 勞働者"],
                          "japan-kakei-1936": ["統計表", "結果の概要 第一部 給料生活者", "結果の概要 第二部 勞働者"],
                          "japan-kakei-1937": ["統計表", "結果の概要 第一部 給料生活者", "結果の概要 第二部 勞働者", "支那事變前と事變下との收支概況"],
                          "japan-kakei-1938": ["統計表", "結果の概要 第一部 給料生活者", "結果の概要 第二部 勞働者"],
                          "japan-kakei-1939": ["二 一世帶一ケ月平均總收入總支出表", "三 一世帶一箇月平均實收入表", "四 一世帶一箇月平均實支出表"],
                          "japan-kakei-1940": ["二 一世帶一ヶ月平均總收入總支出表", "三 一世帶一箇月平均實收入表", "四 一世帶一箇月平均實支出表"]}}}
SERIES["japan-keishicho"] = {"name": "警視廳統計書 (Statistical Report of the Metropolitan Police Board, Tokyo)",
  "books": ["japan-keishicho-1925", "japan-keishicho-1935", "japan-keishicho-1937", "japan-keishicho-1938", "japan-keishicho-1939", "japan-keishicho-1940", "japan-keishicho-1941", "japan-keishicho-1942"],
  "topics": {
    "Organisation": {"japan-keishicho-1925": ["組織"], "japan-keishicho-1935": ["組織"], "japan-keishicho-1937": ["組織"], "japan-keishicho-1938": ["組織"], "japan-keishicho-1939": ["組織"], "japan-keishicho-1940": ["組織"], "japan-keishicho-1941": ["組織"], "japan-keishicho-1942": ["組織"]},
    "Officials": {"japan-keishicho-1925": ["官吏"], "japan-keishicho-1935": ["官吏"], "japan-keishicho-1937": ["官吏"], "japan-keishicho-1938": ["官吏"], "japan-keishicho-1939": ["官吏"], "japan-keishicho-1940": ["官吏"], "japan-keishicho-1941": ["官吏"], "japan-keishicho-1942": ["官吏"]},
    "Appointments and dismissals": {"japan-keishicho-1925": ["任免"], "japan-keishicho-1935": ["任免"], "japan-keishicho-1937": ["任免"], "japan-keishicho-1938": ["任免"], "japan-keishicho-1939": ["任免"], "japan-keishicho-1940": ["任免"], "japan-keishicho-1941": ["任免"], "japan-keishicho-1942": ["任免"]},
    "Service and duties": {"japan-keishicho-1925": ["服務"], "japan-keishicho-1935": ["服務"], "japan-keishicho-1937": ["服務"], "japan-keishicho-1938": ["服務"], "japan-keishicho-1939": ["服務"], "japan-keishicho-1940": ["服務"], "japan-keishicho-1941": ["服務"], "japan-keishicho-1942": ["服務"]},
    "Rewards and punishments": {"japan-keishicho-1925": ["賞罰"], "japan-keishicho-1935": ["賞罰"], "japan-keishicho-1937": ["賞罰"], "japan-keishicho-1938": ["賞罰"], "japan-keishicho-1939": ["賞罰"], "japan-keishicho-1940": ["賞罰"], "japan-keishicho-1941": ["賞罰"], "japan-keishicho-1942": ["賞罰"]},
    "Police mutual-aid association": {"japan-keishicho-1925": ["警察共濟組合"], "japan-keishicho-1935": ["警察共濟組合"], "japan-keishicho-1937": ["警察共濟組合"], "japan-keishicho-1938": ["警察共濟組合"], "japan-keishicho-1939": ["警察共濟組合"], "japan-keishicho-1940": ["警察共濟組合"], "japan-keishicho-1941": ["警察共濟組合"], "japan-keishicho-1942": ["警察共濟組合"]},
    "Accounts": {"japan-keishicho-1925": ["會計"], "japan-keishicho-1935": ["會計"], "japan-keishicho-1937": ["會計"], "japan-keishicho-1938": ["會計"], "japan-keishicho-1939": ["會計"], "japan-keishicho-1940": ["會計"], "japan-keishicho-1941": ["會計"], "japan-keishicho-1942": ["會計"]},
    "Households and population": {"japan-keishicho-1925": ["戸口"], "japan-keishicho-1935": ["戸口"], "japan-keishicho-1937": ["戶口"], "japan-keishicho-1938": ["戶口"], "japan-keishicho-1939": ["戶口"], "japan-keishicho-1940": ["戶口"], "japan-keishicho-1941": ["戶口"], "japan-keishicho-1942": ["戶口"]},
    "Public security": {"japan-keishicho-1925": ["保安"], "japan-keishicho-1935": ["保安"], "japan-keishicho-1937": ["保安"], "japan-keishicho-1938": ["保安"], "japan-keishicho-1939": ["保安"], "japan-keishicho-1940": ["保安"], "japan-keishicho-1941": ["保安"], "japan-keishicho-1942": ["保安"]},
    "Licensed trades": {"japan-keishicho-1925": ["營業"], "japan-keishicho-1935": ["營業"], "japan-keishicho-1937": ["營業"], "japan-keishicho-1938": ["營業"], "japan-keishicho-1939": ["營業"], "japan-keishicho-1940": ["營業"], "japan-keishicho-1941": ["營業"], "japan-keishicho-1942": ["營業"]},
    "Entertainment and morals": {"japan-keishicho-1925": ["風俗"], "japan-keishicho-1935": ["風俗"], "japan-keishicho-1937": ["風俗"], "japan-keishicho-1938": ["風俗"], "japan-keishicho-1939": ["風俗"], "japan-keishicho-1940": ["風俗"], "japan-keishicho-1941": ["風俗"], "japan-keishicho-1942": ["風俗"]},
    "Traffic": {"japan-keishicho-1925": ["交通"], "japan-keishicho-1935": ["交通"], "japan-keishicho-1937": ["交通"], "japan-keishicho-1938": ["交通"], "japan-keishicho-1939": ["交通"], "japan-keishicho-1940": ["交通"], "japan-keishicho-1941": ["交通"], "japan-keishicho-1942": ["交通"]},
    "Factories and buildings": {"japan-keishicho-1925": ["工場", "建築物"], "japan-keishicho-1935": ["工場", "建築"], "japan-keishicho-1937": ["工場及健康保險", "建築"], "japan-keishicho-1938": ["工場及建築竝健康保險"], "japan-keishicho-1939": ["工場及建築竝健康保險"], "japan-keishicho-1940": ["工場及建築並健康保險"], "japan-keishicho-1941": ["工場及建築並健康保險"], "japan-keishicho-1942": ["工場及建築竝健康保險"]},
    "Unnatural deaths and injuries": {"japan-keishicho-1925": ["變死傷"], "japan-keishicho-1935": ["變死傷"], "japan-keishicho-1937": ["變死傷"], "japan-keishicho-1938": ["變死傷"], "japan-keishicho-1939": ["變死傷"], "japan-keishicho-1940": ["變死傷"], "japan-keishicho-1941": ["變死傷"], "japan-keishicho-1942": ["變死傷"]},
    "Lost and found property": {"japan-keishicho-1925": ["遺失物拾得物"], "japan-keishicho-1935": ["遺失物及拾得物"], "japan-keishicho-1937": ["遺失物及拾得物"], "japan-keishicho-1938": ["遺失物及拾得物"], "japan-keishicho-1939": ["遺失物及拾得物"], "japan-keishicho-1940": ["遺失物及拾得物"], "japan-keishicho-1941": ["遺失物及拾得物"], "japan-keishicho-1942": ["遺失物及拾得物"]},
    "Administrative matters": {"japan-keishicho-1925": ["行政雜事項"], "japan-keishicho-1935": ["行政諸事項"], "japan-keishicho-1937": ["行政諸事項"], "japan-keishicho-1938": ["行政諸事項"], "japan-keishicho-1939": ["行政諸事項"], "japan-keishicho-1940": ["行政諸事項"], "japan-keishicho-1941": ["行政諸事項"], "japan-keishicho-1942": ["行政諸事項"]},
    "Crime": {"japan-keishicho-1925": ["犯罪"], "japan-keishicho-1935": ["犯罪"], "japan-keishicho-1937": ["犯罪"], "japan-keishicho-1938": ["犯罪"], "japan-keishicho-1939": ["犯罪"], "japan-keishicho-1940": ["犯罪"], "japan-keishicho-1941": ["犯罪"], "japan-keishicho-1942": ["犯罪"]},
    "Summary judgments of police offences": {"japan-keishicho-1925": ["警察犯卽決"], "japan-keishicho-1935": ["警察犯卽決"], "japan-keishicho-1937": ["警察犯卽決"], "japan-keishicho-1938": ["警察犯卽決"], "japan-keishicho-1939": ["警察犯即決"], "japan-keishicho-1940": ["警察犯即決"], "japan-keishicho-1941": ["警察犯卽決"], "japan-keishicho-1942": ["警察犯卽決"]},
    "Fires": {"japan-keishicho-1925": ["火災"], "japan-keishicho-1935": ["火災"], "japan-keishicho-1937": ["火災"]},
    "Public health": {"japan-keishicho-1925": ["衞生"], "japan-keishicho-1935": ["衛生"], "japan-keishicho-1937": ["衞生"], "japan-keishicho-1938": ["衞生"], "japan-keishicho-1939": ["衞生"], "japan-keishicho-1940": ["衛生"], "japan-keishicho-1941": ["衛生"]}}}

SERIES["taiwan-shakai-kyoiku"] = {"name": "臺灣社會敎育概要 (Outline of Social Education in Taiwan, Government-General of Taiwan)",
  "books": ["taiwan-shakai-kyoiku-1935", "taiwan-shakai-kyoiku-1937"],
  "topics": {
    "General survey and civic education": {"taiwan-shakai-kyoiku-1935": ["公民教育 / 國語普及", "公民教育 / 教化團體聯合統制機關", "公民教育 / 敬神思想の普及施設", "公民教育 / 部落教化施設", "總說 / 本島の一般教育狀勢", "總說 / 本島社會教育の狀勢"], "taiwan-shakai-kyoiku-1937": ["公民敎育 / 一 國語普及", "公民敎育 / 二 部落敎化", "總說 / 一 本島の一般敎育狀勢", "總說 / 二 本島社會敎育の狀勢"]},
    "Youth education": {"taiwan-shakai-kyoiku-1935": ["青少年教育 / 中堅青年養成施設", "青少年教育 / 少年團", "青少年教育 / 青年團", "青少年教育 / 青年補導教育", "青少年教育 / 青年訓練所"], "taiwan-shakai-kyoiku-1937": ["青少年敎育 / 一 青年團", "青少年敎育 / 三 中堅青年養成施設", "青少年敎育 / 二 女子青年團", "青少年敎育 / 五 青年訓練所", "青少年敎育 / 六 少年團", "青少年敎育 / 四 青年補導敎育"]},
    "Adult and general social education": {"taiwan-shakai-kyoiku-1935": ["成人教育 / ラヂオ教育", "成人教育 / 博物館", "成人教育 / 圖書館", "成人教育 / 宗教的教化施設", "成人教育 / 常設的觀覽施設", "成人教育 / 情操教育", "成人教育 / 成人團體", "成人教育 / 成人教育施設", "成人教育 / 映畫教育", "成人教育 / 民衆體育"], "taiwan-shakai-kyoiku-1937": ["一般社會敎育 / 一〇 其の他の施設", "一般社會敎育 / 三 映畫敎育", "一般社會敎育 / 二 民衆體育", "一般社會敎育 / 五 情操敎育"]}}}

SERIES["japan-seikatsu-jikan"] = {"name": "國民生活時間調査 (National Time-Use Survey, NHK, 1941–42; volumes published 1943)",
  "books": ["japan-seikatsu-jikan-nogyo-1943", "japan-seikatsu-jikan-joshi-1943", "japan-seikatsu-jikan-hokyu-1943", "japan-seikatsu-jikan-kouri-1943"],
  "topics": {
    "Survey outline": {"japan-seikatsu-jikan-nogyo-1943": ["調査の要綱"], "japan-seikatsu-jikan-joshi-1943": ["調査の要綱"], "japan-seikatsu-jikan-hokyu-1943": ["調査の要綱"], "japan-seikatsu-jikan-kouri-1943": ["調査の要綱"]},
    "Activity by time of day": {"japan-seikatsu-jikan-nogyo-1943": ["時刻別行爲別人員數百分比表"], "japan-seikatsu-jikan-joshi-1943": ["時刻別行爲別人員數百分比表"], "japan-seikatsu-jikan-hokyu-1943": ["時刻別行爲別人員數百分比表"], "japan-seikatsu-jikan-kouri-1943": ["時刻別行爲別人員數百分比表"]},
    "Time budgets": {"japan-seikatsu-jikan-nogyo-1943": ["行爲別一人一日當消費時間量表"], "japan-seikatsu-jikan-joshi-1943": ["行爲別一人一日當消費時間量表"], "japan-seikatsu-jikan-hokyu-1943": ["行爲別一人一日當消費時間量表"], "japan-seikatsu-jikan-kouri-1943": ["行爲別一人一日當消費時間量表"]},
    "Radio-listening suitability": {"japan-seikatsu-jikan-nogyo-1943": ["時刻別聽取適否參考表 — 地方別"], "japan-seikatsu-jikan-joshi-1943": ["時刻別聽取適否參考表 — 地方別"], "japan-seikatsu-jikan-hokyu-1943": ["時刻別聽取適否參考表"], "japan-seikatsu-jikan-kouri-1943": ["時刻別聽取適否參考表"]},
  }}

SERIES["korea-kokusei"] = {"name": "朝鮮國勢調査 (Census of Korea: 1925 simplified census, 1930 and 1935 censuses)",
                           "books": ["korea-kani-kokusei-1925", "korea-kokusei-1930", "korea-kokusei-1935"],
                           "topics": {"Census results": {"korea-kani-kokusei-1925": ["世帶及人口ノ概況", "年齡及配偶關係別人口全鮮總括表", "府郡島別年齡及配偶關係別人口表", "府郡島別本籍及國籍別人口表", "府面別世帶及人口表", "本籍及國籍別人口全鮮總括表", "簡易國勢調査事務經過概要", "道別世帶及人口表", "道別年齡及配偶關係別人口表", "道別本籍及國籍別人口表", "開港水面表"], "korea-kokusei-1930": ["統計圖", "統計表", "附錄"], "korea-kokusei-1935": ["結果の概要 第一章 人口", "結果の概要 第七章 世帶", "結果の概要 第三章 年齡", "結果の概要 第二章 體性", "結果の概要 第五章 常住人口", "結果の概要 第六章 民籍國籍", "結果の概要 第四章 配偶關係", "統計表", "調査の顛末", "附錄"]}}}

# 2026-11-24: 朝鮮總督府統計年報 1919 added (families merged from the 1919–1939 matching, build/crosslinks/xl_merge_tokei1919.py).
SERIES["korea-tokei"]["books"] = ["korea-tokanfu-1908", "korea-tokanfu-1919", "korea-tokanfu-1939"]
SERIES["korea-tokei"]["topics"]["Land and climate"]["korea-tokanfu-1919"] = ["1 土地", "2 氣象"]
SERIES["korea-tokei"]["topics"]["Population"]["korea-tokanfu-1919"] = ["3 戶口"]
SERIES["korea-tokei"]["topics"]["Education"]["korea-tokanfu-1919"] = ["20 敎育", "21 祠寺及敎會"]
SERIES["korea-tokei"]["topics"]["Social affairs"]["korea-tokanfu-1919"] = ["21 祠寺及敎會", "22 慈惠及救濟"]
SERIES["korea-tokei"]["topics"]["Police"]["korea-tokanfu-1919"] = ["16 警察"]
SERIES["korea-tokei"]["topics"]["Prisons"]["korea-tokanfu-1919"] = ["19 監獄"]
SERIES["korea-tokei"]["topics"]["Justice"]["korea-tokanfu-1919"] = ["18 裁判及登記"]
SERIES["korea-tokei"]["topics"]["Banking and commerce"]["korea-tokanfu-1919"] = ["8 商業及工業", "9 金融"]
SERIES["korea-tokei"]["topics"]["Foreign trade"]["korea-tokanfu-1919"] = ["11 貿易"]
SERIES["korea-tokei"]["topics"]["Railways"]["korea-tokanfu-1919"] = ["12 鐵道"]
SERIES["korea-tokei"]["topics"]["Communications"]["korea-tokanfu-1919"] = ["14 郵便及郵便爲替貯金事業"]
SERIES["korea-tokei"]["topics"]["Public finance"]["korea-tokanfu-1919"] = ["23 財政"]
SERIES["korea-tokei"]["topics"]["Officials"]["korea-tokanfu-1919"] = ["25 官公吏及恩給"]
SERIES["korea-tokei"]["topics"]["Agriculture"] = {"korea-tokanfu-1919": ["4 農業"], "korea-tokanfu-1939": ["3. 農業"]}
SERIES["korea-tokei"]["topics"]["Forestry"] = {"korea-tokanfu-1919": ["5 林業附狩獵"], "korea-tokanfu-1939": ["4. 林業"]}
SERIES["korea-tokei"]["topics"]["Fisheries"] = {"korea-tokanfu-1919": ["6 水產業"], "korea-tokanfu-1939": ["5. 水産業"]}
SERIES["korea-tokei"]["topics"]["Mining and industry"] = {"korea-tokanfu-1919": ["7 鑛業", "8 商業及工業"], "korea-tokanfu-1939": ["6. 鑛業・工業"]}
SERIES["korea-tokei"]["topics"]["Prices and wages"] = {"korea-tokanfu-1919": ["10 物價及勞銀"], "korea-tokanfu-1939": ["9. 物價・賃銀"]}
SERIES["korea-tokei"]["topics"]["Public works and shipping"] = {"korea-tokanfu-1919": ["13 水運", "15 土木及築港"], "korea-tokanfu-1939": ["10. 土木・水運"]}
SERIES["korea-tokei"]["topics"]["Monopolies"] = {"korea-tokanfu-1919": ["24 紅蔘專賣"], "korea-tokanfu-1939": ["13. 專賣"]}
SERIES["korea-tokei"]["topics"]["Public health"] = {"korea-tokanfu-1919": ["17 衛生"], "korea-tokanfu-1939": ["17. 衛生"]}
# 2026-11-24: 統計年報 1913 (大正2) added to korea-tokei (update mode)
SERIES["korea-tokei"]["books"] = ["korea-tokanfu-1908", "korea-tokanfu-1913", "korea-tokanfu-1919", "korea-tokanfu-1939"]
for _top, _chs in {"Land and climate": ["1 土地", "2 氣象", "15 土地調査"], "Population": ["3 戶口"], "Agriculture": ["4 農業"],
                   "Forestry": ["5 林業附狩獵"], "Fisheries": ["6 水產業"], "Mining and industry": ["7 鑛業", "8 商業及工業"],
                   "Banking and commerce": ["8 商業及工業", "9 金融"], "Prices and wages": ["10 物價及勞銀"], "Foreign trade": ["11 貿易"],
                   "Railways": ["12 鐵道"], "Public works and shipping": ["13 水運", "16 土木及築港"], "Communications": ["14 通信"],
                   "Police": ["17 警察"], "Public health": ["18 衛生"], "Justice": ["19 裁判"], "Prisons": ["20 監獄"],
                   "Education": ["21 教育", "22 社寺及教會"], "Social affairs": ["22 社寺及教會", "23 慈惠及救濟"],
                   "Public finance": ["24 財政"], "Monopolies": ["25 紅蔘專賣"], "Officials": ["26 官吏附恩賞"]}.items():
    SERIES["korea-tokei"]["topics"][_top]["korea-tokanfu-1913"] = _chs
# 2026-11-24: 統計年報 1922 (大正11) parts 第2/3其ノ1/4/5/7編 added to korea-tokei (update mode); the 統計便覽 booklet in 第4編 is left out
SERIES["korea-tokei"]["books"] = ["korea-tokanfu-1908", "korea-tokanfu-1913", "korea-tokanfu-1919", "korea-tokanfu-1922", "korea-tokanfu-1939"]
# 2026-11-25: the five 1922 part books joined into one book korea-tokanfu-1922 (user); ids rewritten by merge_1922_ids.py
for _top, _chs in {"Agriculture": ["農業"], "Forestry": ["林業附狩獵"], "Fisheries": ["水產業"], "Mining and industry": ["鑛業", "商業、工業"],
                   "Banking and commerce": ["商業、工業"], "Prices and wages": ["物價及勞銀"], "Railways": ["鐵道"],
                   "Public works and shipping": ["水運", "土木及築港"], "Communications": ["郵便及郵便爲替貯金事業"], "Police": ["警察"],
                   "Public health": ["衛生"], "Education": ["敎育", "社寺及敎會"], "Social affairs": ["社寺及敎會", "慈惠及救濟"],
                   "Officials": ["官公吏及恩給"]}.items():
    SERIES["korea-tokei"]["topics"][_top]["korea-tokanfu-1922"] = _chs
# 2026-11-25: 統計年報 1928 (昭和3) added to korea-tokei (update mode)
SERIES["korea-tokei"]["books"] = ["korea-tokanfu-1908", "korea-tokanfu-1913", "korea-tokanfu-1919", "korea-tokanfu-1922", "korea-tokanfu-1928", "korea-tokanfu-1939"]
for _top, _chs in {"Land and climate": ["1 土地", "2 氣象"], "Population": ["3 戶口"], "Agriculture": ["4 農業"], "Forestry": ["5 林業附狩獵"],
                   "Fisheries": ["6 水產業"], "Mining and industry": ["7 鑛業", "8 商業及工業"], "Banking and commerce": ["8 商業及工業", "10 金融"],
                   "Prices and wages": ["9 物價及勞銀"], "Foreign trade": ["11 貿易"], "Railways": ["12 鐵道"],
                   "Public works and shipping": ["13 水運", "15 土木及築港"], "Communications": ["14 郵便及郵便爲替貯金事業"], "Police": ["16 警察"],
                   "Public health": ["17 衞生"], "Justice": ["18 裁判登記及供託"], "Prisons": ["19 監獄"], "Education": ["20 敎育", "21 社寺及敎會"],
                   "Social affairs": ["21 社寺及敎會", "22 慈惠及救濟"], "Officials": ["23 官公吏及恩給"], "Public finance": ["24 財政"],
                   "Monopolies": ["25 專賣"]}.items():
    SERIES["korea-tokei"]["topics"][_top]["korea-tokanfu-1928"] = _chs

# 2026-11-25: 統計年報 1916 (大正5) added to korea-tokei (update mode)
SERIES["korea-tokei"]["books"] = ["korea-tokanfu-1908", "korea-tokanfu-1913", "korea-tokanfu-1916", "korea-tokanfu-1919", "korea-tokanfu-1922", "korea-tokanfu-1928", "korea-tokanfu-1939"]
for _top, _chs in SERIES["korea-tokei"]["topics"].items():
    if "korea-tokanfu-1913" in _chs:
        _chs["korea-tokanfu-1916"] = [{"15 土地調査": "15 土地調查", "21 教育": "21 教育", "22 社寺及教會": "22 社寺及敎會"}.get(c, c) for c in _chs["korea-tokanfu-1913"]]

# 2026-12-02: 統計年報 1930 (昭和5) added to korea-tokei (update mode); chapters as 1928 except 17 衛生
SERIES["korea-tokei"]["books"] = ["korea-tokanfu-1908", "korea-tokanfu-1913", "korea-tokanfu-1916", "korea-tokanfu-1919", "korea-tokanfu-1922", "korea-tokanfu-1928", "korea-tokanfu-1930", "korea-tokanfu-1939"]
for _top, _chs in SERIES["korea-tokei"]["topics"].items():
    if "korea-tokanfu-1928" in _chs:
        _chs["korea-tokanfu-1930"] = [{"17 衞生": "17 衛生"}.get(c, c) for c in _chs["korea-tokanfu-1928"]]

# 2026-12-23: 統計年報 1925 (大正14) added to korea-tokei (update mode); chapters exactly as 1928
SERIES["korea-tokei"]["books"] = ["korea-tokanfu-1908", "korea-tokanfu-1913", "korea-tokanfu-1916", "korea-tokanfu-1919", "korea-tokanfu-1922", "korea-tokanfu-1925", "korea-tokanfu-1928", "korea-tokanfu-1930", "korea-tokanfu-1939"]
for _top, _chs in SERIES["korea-tokei"]["topics"].items():
    if "korea-tokanfu-1928" in _chs:
        _chs["korea-tokanfu-1925"] = list(_chs["korea-tokanfu-1928"])

# 2026-12-29: 統計年報 1942 (昭和17) added to korea-tokei (update mode); the small two-year tables of the written summary (統計摘要 — N ...) have no counterpart in other editions and are left out
# 2026-12-29: 統計年報 1940 (昭和15), same chapters
SERIES["korea-tokei"]["books"] = SERIES["korea-tokei"]["books"] + ["korea-tokanfu-1927", "korea-tokanfu-1929", "korea-tokanfu-1934", "korea-tokanfu-1932", "korea-tokanfu-1931", "korea-tokanfu-1933", "korea-tokanfu-1935", "korea-tokanfu-1936", "korea-tokanfu-1937", "korea-tokanfu-1938", "korea-tokanfu-1940", "korea-tokanfu-1942"]
for _top, _chs in {"Land and climate": ["1 土地"], "Population": ["2 戶口"], "Agriculture": ["3 農業"], "Forestry": ["4 林業"], "Fisheries": ["5 水產業"],
                   "Mining and industry": ["6 鑛業"], "Banking and commerce": ["7 商業・金融"], "Foreign trade": ["8 貿易"], "Prices and wages": ["9 賃銀"],
                   "Public works and shipping": ["10 土木・水運"], "Communications": ["11 遞信"], "Railways": ["12 鐵道"], "Monopolies": ["13 專賣"],
                   "Education": ["14 神社・敎育"], "Social affairs": ["15 宗敎・社會事業"], "Police": ["16 警察"], "Public health": ["17 衛生", "17 衞生"],
                   "Justice": ["18 裁判・登記・供託"], "Prisons": ["19 監獄"], "Public finance": ["20 財政"], "Officials": ["21 官公吏・恩給", "21 官公吏"]}.items():
    SERIES["korea-tokei"]["topics"][_top]["korea-tokanfu-1942"] = _chs
    SERIES["korea-tokei"]["topics"][_top]["korea-tokanfu-1927"] = {'Land and climate': ['1 土地', '2 氣象'], 'Population': ['3 戶口'], 'Agriculture': ['4 農業'], 'Forestry': ['5 林業附狩獵'], 'Fisheries': ['6 水產業'], 'Mining and industry': ['7 鑛業', '8 商業及工業'], 'Banking and commerce': ['8 商業及工業', '10 金融'], 'Prices and wages': ['9 物價及勞銀'], 'Foreign trade': ['11 貿易'], 'Railways': ['12 鐵道'], 'Public works and shipping': ['13 水運', '15 土木及築港'], 'Communications': ['14 郵便及郵便爲替貯金事業'], 'Police': ['16 警察'], 'Public health': ['17 衞生'], 'Justice': ['18 裁判登記及供託'], 'Prisons': ['19 監獄'], 'Education': ['20 敎育', '21 社寺及敎會'], 'Social affairs': ['21 社寺及敎會', '22 慈惠及救濟'], 'Officials': ['23 官公吏及恩給'], 'Public finance': ['24 財政'], 'Monopolies': ['25 專賣']}[_top]
    SERIES["korea-tokei"]["topics"][_top]["korea-tokanfu-1929"] = {'Land and climate': ['1 土地', '2 氣象'], 'Population': ['3 戶口'], 'Agriculture': ['4 農業'], 'Forestry': ['5 林業附狩獵'], 'Fisheries': ['6 水產業'], 'Mining and industry': ['7 鑛業', '8 商業及工業'], 'Banking and commerce': ['8 商業及工業', '10 金融'], 'Prices and wages': ['9 物價及勞銀'], 'Foreign trade': ['11 貿易'], 'Railways': ['12 鐵道'], 'Public works and shipping': ['13 水運', '15 土木及築港'], 'Communications': ['14 郵便及郵便爲替貯金事業'], 'Police': ['16 警察'], 'Public health': ['17 衞生'], 'Justice': ['18 裁判登記及供託'], 'Prisons': ['19 監獄'], 'Education': ['20 敎育', '21 社寺及敎會'], 'Social affairs': ['21 社寺及敎會', '22 慈惠及救濟'], 'Officials': ['23 官公吏及恩給'], 'Public finance': ['24 財政'], 'Monopolies': ['25 專賣']}[_top]
    SERIES["korea-tokei"]["topics"][_top]["korea-tokanfu-1934"] = ["8 商業及金融"] if _top == "Banking and commerce" else ["11 土木及水運"] if _top == "Public works and shipping" else ["2 戶口", "附錄"] if _top == "Population" else ["6 鑛業", "7 工業"] if _top == "Mining and industry" else ["1 土地・氣象"] if _top == "Land and climate" else ["10 物價・賃銀"] if _top == "Prices and wages" else [f"{int(c.split(' ')[0]) + (int(c.split(' ')[0]) > 6)} {c.split(' ', 1)[1]}" for c in _chs]
    SERIES["korea-tokei"]["topics"][_top]["korea-tokanfu-1932"] = {'Land and climate': ['1 土地', '2 氣象'], 'Population': ['3 戶口'], 'Agriculture': ['4 農業'], 'Forestry': ['5 林業附狩獵'], 'Fisheries': ['6 水產業'], 'Mining and industry': ['7 鑛業', '8 商業及工業'], 'Banking and commerce': ['8 商業及工業', '10 金融'], 'Prices and wages': ['9 物價及賃銀'], 'Foreign trade': ['11 貿易'], 'Railways': ['12 鐵道'], 'Public works and shipping': ['13 水運', '15 土木及築港'], 'Communications': ['14 郵便及郵便爲替貯金事業'], 'Police': ['16 警察'], 'Public health': ['17 衞生'], 'Justice': ['18 裁判登記及供託'], 'Prisons': ['19 監獄'], 'Education': ['20 敎育', '21 社寺及敎會'], 'Social affairs': ['21 社寺及敎會', '22 社會事業'], 'Officials': ['23 官公吏及恩給'], 'Public finance': ['24 財政'], 'Monopolies': ['25 專賣']}[_top]
    SERIES["korea-tokei"]["topics"][_top]["korea-tokanfu-1931"] = {'Land and climate': ['1 土地', '2 氣象'], 'Population': ['3 戶口'], 'Agriculture': ['4 農業'], 'Forestry': ['5 林業附狩獵'], 'Fisheries': ['6 水產業'], 'Mining and industry': ['7 鑛業', '8 商業及工業'], 'Banking and commerce': ['8 商業及工業', '10 金融'], 'Prices and wages': ['9 物價及勞銀'], 'Foreign trade': ['11 貿易'], 'Railways': ['12 鐵道'], 'Public works and shipping': ['13 水運', '15 土木及築港'], 'Communications': ['14 郵便及郵便爲替貯金事業'], 'Police': ['16 警察'], 'Public health': ['17 衞生'], 'Justice': ['18 裁判登記及供託'], 'Prisons': ['19 監獄'], 'Education': ['20 敎育', '21 社寺及敎會'], 'Social affairs': ['21 社寺及敎會', '22 社會事業'], 'Officials': ['23 官公吏及恩給'], 'Public finance': ['24 財政'], 'Monopolies': ['25 專賣']}[_top]
    SERIES["korea-tokei"]["topics"][_top]["korea-tokanfu-1933"] = {'Land and climate': ['1 土地', '2 氣象'], 'Population': ['3 戶口'], 'Agriculture': ['4 農業'], 'Forestry': ['5 林業附狩獵'], 'Fisheries': ['6 水產業'], 'Mining and industry': ['7 鑛業', '8 商業及工業'], 'Banking and commerce': ['8 商業及工業', '10 金融'], 'Prices and wages': ['9 物價及賃銀'], 'Foreign trade': ['11 貿易'], 'Railways': ['12 鐵道'], 'Public works and shipping': ['13 水運', '15 土木及築港'], 'Communications': ['14 遞信事業'], 'Police': ['16 警察'], 'Public health': ['17 衞生'], 'Justice': ['18 裁判登記及供託'], 'Prisons': ['19 監獄'], 'Education': ['20 敎育', '21 社寺及敎會'], 'Social affairs': ['21 社寺及敎會', '22 社會事業'], 'Officials': ['23 官公吏及恩給'], 'Public finance': ['24 財政'], 'Monopolies': ['25 專賣']}[_top]
    SERIES["korea-tokei"]["topics"][_top]["korea-tokanfu-1935"] = ["6 鑛業", "7 工業"] if _top == "Mining and industry" else ["1 土地・氣象"] if _top == "Land and climate" else ["10 物價・賃銀"] if _top == "Prices and wages" else [f"{int(c.split(' ')[0]) + (int(c.split(' ')[0]) > 6)} {c.split(' ', 1)[1]}" for c in _chs]
    SERIES["korea-tokei"]["topics"][_top]["korea-tokanfu-1936"] = ["6 鑛業", "7 工業"] if _top == "Mining and industry" else ["1 土地・氣象"] if _top == "Land and climate" else ["10 物價・賃銀"] if _top == "Prices and wages" else [f"{int(c.split(' ')[0]) + (int(c.split(' ')[0]) > 6)} {c.split(' ', 1)[1]}" for c in _chs]
    SERIES["korea-tokei"]["topics"][_top]["korea-tokanfu-1937"] = ["6 鑛業・工業"] if _top == "Mining and industry" else ["9 物價・賃銀"] if _top == "Prices and wages" else list(_chs)
    SERIES["korea-tokei"]["topics"][_top]["korea-tokanfu-1938"] = ["6 鑛業・工業"] if _top == "Mining and industry" else ["9 物價・賃銀"] if _top == "Prices and wages" else list(_chs)
    SERIES["korea-tokei"]["topics"][_top]["korea-tokanfu-1940"] = ["6 鑛業・工業"] if _top == "Mining and industry" else list(_chs)

SERIES["taiwan-kyoiku"] = {"name": "臺灣の教育 / 臺灣の學校教育",
  "books": ["taiwan-kyoiku-1933", "taiwan-kyoiku-1936", "taiwan-gakko-kyoiku-1941"],
  "topics": {
    "School system": {"taiwan-gakko-kyoiku-1941": ["學制"]},
    "Primary schools (Japanese)": {"taiwan-kyoiku-1933": ["初等普通教育"], "taiwan-kyoiku-1936": ["初等普通教育"], "taiwan-gakko-kyoiku-1941": ["初等普通教育"]},
    "Common schools (Taiwanese)": {"taiwan-kyoiku-1933": ["初等普通教育"], "taiwan-kyoiku-1936": ["初等普通教育"], "taiwan-gakko-kyoiku-1941": ["初等普通教育"]},
    "Elementary school teachers": {"taiwan-kyoiku-1933": ["初等普通教育"], "taiwan-kyoiku-1936": ["初等普通教育"], "taiwan-gakko-kyoiku-1941": ["初等普通教育"]},
    "Indigenous education centres": {"taiwan-kyoiku-1933": ["初等普通教育"], "taiwan-kyoiku-1936": ["初等普通教育"], "taiwan-gakko-kyoiku-1941": ["初等普通教育"]},
    "Education in South China": {"taiwan-kyoiku-1933": ["對岸教育"], "taiwan-kyoiku-1936": ["對岸教育"], "taiwan-gakko-kyoiku-1941": ["初等普通教育"]},
    "Normal education": {"taiwan-kyoiku-1933": ["師範教育"], "taiwan-kyoiku-1936": ["師範教育"], "taiwan-gakko-kyoiku-1941": ["師範教育"]},
    "Middle schools": {"taiwan-kyoiku-1933": ["高等普通教育"], "taiwan-kyoiku-1936": ["高等普通教育"], "taiwan-gakko-kyoiku-1941": ["高等普通教育"]},
    "Higher girls' schools": {"taiwan-kyoiku-1933": ["高等普通教育"], "taiwan-kyoiku-1936": ["高等普通教育"], "taiwan-gakko-kyoiku-1941": ["高等普通教育"]},
    "Higher school and university preparatory course": {"taiwan-kyoiku-1933": ["高等普通教育"], "taiwan-kyoiku-1936": ["高等普通教育"], "taiwan-gakko-kyoiku-1941": ["高等普通教育"]},
    "Vocational education": {"taiwan-kyoiku-1933": ["實業教育"], "taiwan-kyoiku-1936": ["實業教育"], "taiwan-gakko-kyoiku-1941": ["實業教育"]},
    "Specialist education": {"taiwan-kyoiku-1933": ["專門教育"], "taiwan-kyoiku-1936": ["專門教育"], "taiwan-gakko-kyoiku-1941": ["專門教育"]},
    "University education": {"taiwan-kyoiku-1933": ["大學教育"], "taiwan-kyoiku-1936": ["大學教育"], "taiwan-gakko-kyoiku-1941": ["大學教育"]},
    "Education of the blind and deaf": {"taiwan-kyoiku-1933": ["盲啞教育"], "taiwan-kyoiku-1936": ["盲啞教育"], "taiwan-gakko-kyoiku-1941": ["盲啞教育"]},
    "Private schools": {"taiwan-kyoiku-1933": ["私立學校"], "taiwan-kyoiku-1936": ["私立學校"], "taiwan-gakko-kyoiku-1941": ["私立學校"]},
    "Kindergartens": {"taiwan-kyoiku-1933": ["幼稚園"], "taiwan-kyoiku-1936": ["幼稚園"], "taiwan-gakko-kyoiku-1941": ["幼稚園"]},
    "School hygiene": {"taiwan-kyoiku-1936": ["學校衞生"], "taiwan-gakko-kyoiku-1941": ["臺灣學校衛生會"]},
    "Japanese language promotion": {"taiwan-kyoiku-1933": ["社會教育"], "taiwan-kyoiku-1936": ["社會教育"]},
    "Youth education": {"taiwan-kyoiku-1933": ["社會教育"], "taiwan-kyoiku-1936": ["社會教育"], "taiwan-gakko-kyoiku-1941": ["青年補習教育"]},
    "Social education": {"taiwan-kyoiku-1933": ["社會教育"], "taiwan-kyoiku-1936": ["社會教育"]},
    "Education expenditure": {"taiwan-kyoiku-1933": ["教育費"], "taiwan-kyoiku-1936": ["教育費", "附錄"], "taiwan-gakko-kyoiku-1941": ["教育費", "附錄 統計"]},
    "Education associations": {"taiwan-kyoiku-1933": ["臺灣教育會"], "taiwan-kyoiku-1936": ["臺灣教育會"], "taiwan-gakko-kyoiku-1941": ["臺灣教育會", "臺灣教育職員互助會"]},
    "Foundations": {"taiwan-kyoiku-1933": ["各種財團"], "taiwan-kyoiku-1936": ["各種財團"], "taiwan-gakko-kyoiku-1941": ["各種財團"]},
    "Long-term statistics": {"taiwan-kyoiku-1936": ["附錄"], "taiwan-gakko-kyoiku-1941": ["附錄 統計"]}}}

SERIES["japan-takumu"] = {"name": "拓務統計 (Statistics of the Ministry of Colonial Affairs)",
  "books": ["japan-takumu-1931", "japan-takumu-1932", "japan-takumu-1933", "japan-takumu-1934", "japan-takumu-1935", "japan-takumu-1936", "japan-takumu-1937", "japan-takumu-1938", "japan-takumu-1939"],
  "topics": {
    "Land and climate": {"japan-takumu-1931": ["土地及氣象"], "japan-takumu-1932": ["土地及氣象"], "japan-takumu-1933": ["土地及氣象"], "japan-takumu-1934": ["土地及氣象"], "japan-takumu-1935": ["土地及氣象"], "japan-takumu-1936": ["土地及氣象"], "japan-takumu-1937": ["土地及氣象"], "japan-takumu-1938": ["土地"], "japan-takumu-1939": ["土地"]},
    "Population": {"japan-takumu-1931": ["人口"], "japan-takumu-1932": ["人口"], "japan-takumu-1933": ["人口"], "japan-takumu-1934": ["人口"], "japan-takumu-1935": ["人口"], "japan-takumu-1936": ["人口"], "japan-takumu-1937": ["人口"], "japan-takumu-1938": ["人口"], "japan-takumu-1939": ["人口"]},
    "Justice and prisons": {"japan-takumu-1931": ["司法"], "japan-takumu-1932": ["司法"], "japan-takumu-1933": ["司法"], "japan-takumu-1934": ["司法"], "japan-takumu-1935": ["司法"], "japan-takumu-1936": ["司法"], "japan-takumu-1937": ["司法"], "japan-takumu-1938": ["司法"], "japan-takumu-1939": ["司法"]},
    "Religion": {"japan-takumu-1931": ["宗教及教育"], "japan-takumu-1932": ["宗教"], "japan-takumu-1933": ["宗教"], "japan-takumu-1934": ["宗教"], "japan-takumu-1935": ["神社及宗敎"], "japan-takumu-1936": ["神社及宗教"], "japan-takumu-1937": ["神社及宗教"], "japan-takumu-1938": ["神社及宗教"], "japan-takumu-1939": ["神社及宗敎"]},
    "Education": {"japan-takumu-1931": ["宗教及教育"], "japan-takumu-1932": ["教育"], "japan-takumu-1933": ["教育"], "japan-takumu-1934": ["教育"], "japan-takumu-1935": ["教育"], "japan-takumu-1936": ["教育"], "japan-takumu-1937": ["教育"], "japan-takumu-1938": ["教育"], "japan-takumu-1939": ["教育"]},
    "Public health": {"japan-takumu-1931": ["衞生"], "japan-takumu-1932": ["衞生"], "japan-takumu-1933": ["衞生"], "japan-takumu-1934": ["衞生"], "japan-takumu-1935": ["衞生"], "japan-takumu-1936": ["衞生"], "japan-takumu-1937": ["衞生"], "japan-takumu-1938": ["衞生"], "japan-takumu-1939": ["衛生"]},
    "Finance": {"japan-takumu-1931": ["財政"], "japan-takumu-1932": ["財政"], "japan-takumu-1933": ["財政"], "japan-takumu-1934": ["財政"], "japan-takumu-1935": ["財政"], "japan-takumu-1936": ["財政"], "japan-takumu-1937": ["財政"], "japan-takumu-1938": ["財政"], "japan-takumu-1939": ["財政"]},
    "Agriculture, fisheries, mining and industry": {"japan-takumu-1931": ["產業"], "japan-takumu-1932": ["産業"], "japan-takumu-1933": ["產業"], "japan-takumu-1934": ["產業"], "japan-takumu-1935": ["農林業", "水産業", "鑛業及工業"], "japan-takumu-1936": ["農林業", "水產業", "鑛業及工業"], "japan-takumu-1937": ["農林業", "水產業", "鑛業及工業"], "japan-takumu-1938": ["農林業", "水產業", "鑛業及工業"], "japan-takumu-1939": ["農林業", "水産業", "鑛業及工業"]},
    "Commerce and banking": {"japan-takumu-1931": ["商工業及金融"], "japan-takumu-1932": ["商業及金融"], "japan-takumu-1933": ["商業及金融"], "japan-takumu-1934": ["商業及金融"], "japan-takumu-1935": ["商業及金融"], "japan-takumu-1936": ["商業及金融"], "japan-takumu-1937": ["商業及金融"], "japan-takumu-1938": ["商業及金融"], "japan-takumu-1939": ["商業及金融"]},
    "Trade": {"japan-takumu-1931": ["貿易"], "japan-takumu-1932": ["貿易"], "japan-takumu-1933": ["貿易"], "japan-takumu-1934": ["貿易"], "japan-takumu-1935": ["貿易"], "japan-takumu-1936": ["貿易"], "japan-takumu-1937": ["貿易"], "japan-takumu-1938": ["貿易"], "japan-takumu-1939": ["貿易"]},
    "Transport": {"japan-takumu-1931": ["交通"], "japan-takumu-1932": ["交通"], "japan-takumu-1933": ["交通"], "japan-takumu-1934": ["交通"], "japan-takumu-1935": ["交通"], "japan-takumu-1936": ["交通"], "japan-takumu-1937": ["交通"], "japan-takumu-1938": ["交通"], "japan-takumu-1939": ["交通"]},
    "Communications": {"japan-takumu-1931": ["通信"], "japan-takumu-1932": ["通信"], "japan-takumu-1933": ["通信"], "japan-takumu-1934": ["通信"], "japan-takumu-1935": ["通信"], "japan-takumu-1936": ["通信"], "japan-takumu-1937": ["通信"], "japan-takumu-1938": ["通信"], "japan-takumu-1939": ["通信"]},
    "South Manchuria Railway Company": {"japan-takumu-1931": ["南滿洲鐵道株式會社"], "japan-takumu-1932": ["南滿洲鐵道株式會社"], "japan-takumu-1933": ["南滿洲鐵道株式會社"]},
    "Development companies (Oriental Development and others)": {"japan-takumu-1931": ["東洋拓殖株式會社"], "japan-takumu-1932": ["東洋拓殖株式會社"], "japan-takumu-1933": ["東洋拓殖株式會社"], "japan-takumu-1934": ["東洋拓殖株式會社"], "japan-takumu-1935": ["東洋拓殖株式會社"], "japan-takumu-1936": ["東洋拓殖株式會社, 臺灣拓殖株式會社, 南洋拓殖株式會社"], "japan-takumu-1937": ["東洋拓殖株式會社, 臺灣拓殖株式會社, 南洋拓殖株式會社"], "japan-takumu-1938": ["東洋拓殖株式會社, 臺灣拓殖株式會社, 南洋拓殖株式會社"], "japan-takumu-1939": ["東洋拓殖株式會社,臺灣拓殖株式會社,南洋拓殖株式會社"]},
    "Emigration and Japanese abroad": {"japan-takumu-1931": ["移植民及海外拓殖事業"], "japan-takumu-1932": ["移殖民及海外拓殖事業"], "japan-takumu-1933": ["移植民及海外拓殖事業"], "japan-takumu-1934": ["移植民及海外拓殖事業"], "japan-takumu-1935": ["移植民及海外拓殖事業"], "japan-takumu-1936": ["移殖民及海外拓殖事業"], "japan-takumu-1937": ["移殖民及海外拓殖事業"], "japan-takumu-1938": ["移植民及海外拓殖事業"], "japan-takumu-1939": ["移植民及海外拓殖事業"]}}}

# 統計便覽 (pocket statistical handbook of the Government-General of Korea), 2026-12-05. The handbooks have no chapters,
# so the series has one topic that takes every table (chapter None); one matching agent covers the whole series.
SERIES["korea-binran"] = {"name": "統計便覽 (Pocket Statistical Handbook of Korea)",
  "books": ["korea-binran-1921", "korea-binran-1922", "korea-binran-1923", "korea-binran-1925"],
  "topics": {"All tables": {"korea-binran-1921": [None], "korea-binran-1922": [None], "korea-binran-1923": [None], "korea-binran-1925": [None]}}}

# 殖民統計 (Oriental Development Company, reports on its Japanese settlers in Korea, 第2報 1912 …), 2026-12-10. One topic
# that takes every chapter; with one edition so far, its families link the same table given for one year, cumulated
# and compared between rounds of emigrants (第四表/第十六表 etc.). 第3報 1914 added 2026-12-10 (families link the same
# table across the two editions). 第4報 1915 added 2026-12-10 (families link the same table across the three editions).
# 第5報 1916 added 2026-12-10 (families link the same table across the four editions).
# 第6報 1917 added 2026-12-10 (families link the same table across the five editions).
# 第7報 and 第8報, bound together in one volume (1919), added 2026-12-10 as one book korea-shokumin-1919: its chapters
# 殖民統計第七報 / 殖民統計第八報 hold the two reports; each report's tables join the families of their counterparts.
# 第9報 1920 added 2026-12-10 (families link its 9 tables with their counterparts in the six earlier editions).
SERIES["korea-shokumin"] = {"name": "殖民統計 (Colonisation Statistics of the Oriental Development Company)",
  "books": ["korea-shokumin-1912", "korea-shokumin-1914", "korea-shokumin-1915", "korea-shokumin-1916", "korea-shokumin-1917", "korea-shokumin-1919", "korea-shokumin-1920"],
  "topics": {"All tables": {"korea-shokumin-1912": ["1 移住申込", "2 移住承認", "4 移住地", "5 貸附地面積", "6 貸附地價格", "9 移住費", "10 統計表", "附錄"],
                            "korea-shokumin-1914": ["1 移住申込", "2 移住承認", "3 移住地", "4 移住民", "5 割當地面積", "6 割當地價格", "9 移住費貸付", "10 移民ニ關スル諸施設", "統計表", "附錄"],
                            "korea-shokumin-1915": ["2 移住申込", "3 移住承認", "4 移住地", "5 移住民", "6 割當地面積", "7 割當地價格", "10 移住費貸付", "11 移住民ノ保護", "統計表", "附錄"],
                            "korea-shokumin-1916": ["2 移住申込", "3 移住承認", "4 移住地", "5 移住民", "7 割當地價格", "10 移住費", "11 移住民保護", "統計表", "附錄"],
                            "korea-shokumin-1917": ["2 移住申込", "3 移住承認", "4 移住地", "5 移住民", "6 割當地面積", "7 割當地價格", "9 公課", "10 移住費貸付金", "11 移住民保護", "12 統計表", "附錄"],
                            "korea-shokumin-1919": ["圖表", "殖民統計第七報", "殖民統計第八報"],
                            "korea-shokumin-1920": ["一 移住申込及處理", "二 移住民", "三 移住民讓渡地", "四 移住費貸付金"]}}}

# 日本社會衛生年鑑 (Japan Social Hygiene Yearbook, Institute for Science of Labour), 2026-12-10. Editions 昭和2年版 1927,
# 昭和6年版 1931 (第10冊), 昭和7年版 1932 (第11冊), 昭和8年版 1933 (第12冊), 昭和9年版 1934 (第13冊), 昭和10年版 1935
# (第14冊), 昭和13年版 1938 (第17冊), 昭和14年版 1939 (第18冊) and 昭和15年版 1940 (第19冊). The 1927 and 1931–1935
# tables are small unnumbered tables inside the abstracts of the literature review (1927 第四章, 1931–1935 第五章; 1931
# also has one vote table in 第三章, 1933 one list in 第一章 and one statute table in 第二章; 1935 prints its chapter title
# with 衛/獻); 1938 and 1939 add a long appendix of official statistics (附錄 參考資料), which 1940 prints as its 第6章
# 統計資料. One topic takes every chapter; families in families/japan-shakai-eisei--all-tables.json (matched in
# new-series mode when 1938 was added, update mode for 1939, 1940, 1932, 1931, 1933, 1934 and 1935).
SERIES["japan-shakai-eisei"] = {"name": "日本社會衛生年鑑 (Japan Social Hygiene Yearbook)",
  "books": ["japan-shakai-eisei-1927", "japan-shakai-eisei-1931", "japan-shakai-eisei-1932", "japan-shakai-eisei-1933", "japan-shakai-eisei-1934", "japan-shakai-eisei-1935", "japan-shakai-eisei-1938", "japan-shakai-eisei-1939", "japan-shakai-eisei-1940"],
  "topics": {"All tables": {"japan-shakai-eisei-1927": ["第二章 公布されたる重なる法令", "第三章 社會衛生に關する諸種の會議及會合", "第四章 社會衛生學に關する諸文獻の抄錄"],
                            "japan-shakai-eisei-1931": ["第三章 社會衞生に關する諸種の會議及會合", "第五章 社會衞生に關する文獻の抄錄"],
                            "japan-shakai-eisei-1932": ["第五章 社會衞生に關する文獻の抄錄"],
                            "japan-shakai-eisei-1933": ["第一章 緒言", "第二章 公布されたる重なる法令", "第五章 社會衞生に關する諸文献の抄錄"],
                            "japan-shakai-eisei-1934": ["第五章 社會衞生に關する諸文献の抄錄"],
                            "japan-shakai-eisei-1935": ["第五章 社會衛生に關する諸文獻の抄錄"],
                            "japan-shakai-eisei-1938": ["第二章 公布されたる重なる法令", "第四章 社會衞生に關する諸文獻", "附錄 參考資料"],
                            "japan-shakai-eisei-1939": ["第4章 社會衞生に關する諸文獻", "附錄 參考資料"],
                            "japan-shakai-eisei-1940": ["第6章 統計資料"]}}}


# 1924 (第四十三回), added 2026-12-24: 34 chapters as in 1921 (Arabic numbers); the colonies chapter 34 has no topic
_JT24 = {"Weights, measures and currency": ["16 貨幣及度量衡"], "Land and climate": ["1 土地", "2 氣象"],
         "Population": ["3 人口"],
         "Agriculture, forestry and fisheries": ["4 農業", "5 家畜及家禽", "6 山林及狩獵", "7 漁業及製鹽"],
         "Mining and industry": ["8 鑛業", "9 工業及賃金", "13 電氣事業及瓦斯事業"],
         "Commerce and banking": ["11 內國商業及會社", "12 產業組合及同業組合", "17 銀行及金融", "18 保險"],
         "Foreign trade": ["10 外國貿易"], "Transport and communications": ["14 交通", "15 通信及郵便爲替貯金"],
         "Social work and welfare": ["19 官廳現業員共濟組合", "20 救育及慈惠"],
         "Education, shrines and religion": ["23 敎育", "24 社寺及敎會"],
         "Police, public health and disasters": ["21 災害", "22 衛生", "25 警察"],
         "Justice": ["26 裁判及登記", "27 行刑"], "Public finance": ["30 財政"],
         "Elections, officials, military, honours and pensions": ["28 陸軍", "29 海軍", "31 爵位勳章及褒章", "32 議員選擧",
                                                                 "33 官吏公吏及恩給"]}
_b.insert(_b.index("japan-tokei-1926"), "japan-tokei-1924")
for _k, _v in _JT24.items():
    _t = SERIES["japan-tokei"]["topics"][_k]
    _o = [x for x in _b if x in _t or x == "japan-tokei-1924"]
    SERIES["japan-tokei"]["topics"][_k] = {x: (_v if x == "japan-tokei-1924" else _t[x]) for x in _o}
_JT25 = {"Weights, measures and currency": ["16 貨幣及度量衡"], "Land and climate": ["1 土地", "2 氣象"],
         "Population": ["3 人口"],
         "Agriculture, forestry and fisheries": ["4 農業", "5 家畜及家禽", "6 山林及狩獵", "7 漁業及製鹽"],
         "Mining and industry": ["8 鑛業", "9 工業及賃金", "13 電氣事業及瓦斯事業"],
         "Commerce and banking": ["11 內國商業及會社", "12 產業組合及同業組合", "17 銀行及金融", "18 保險"],
         "Foreign trade": ["10 外國貿易"], "Transport and communications": ["14 交通", "15 通信及郵便爲替貯金"],
         "Social work and welfare": ["19 官廳現業員共濟組合", "20 救育及慈惠"],
         "Labour": ["25 職業紹介", "26 勞働爭議及小作爭議"],
         "Education, shrines and religion": ["23 敎育", "24 社寺及敎會"],
         "Police, public health and disasters": ["21 災害", "22 衞生", "27 警察"],
         "Justice": ["28 裁判及登記", "29 行刑"], "Public finance": ["32 財政"],
         "Elections, officials, military, honours and pensions": ["30 陸軍", "31 海軍", "33 爵位勳章及褒章", "34 議員選擧",
                                                                 "35 官吏公吏及恩給"]}
_b.insert(_b.index("japan-tokei-1926"), "japan-tokei-1925")
for _k, _v in _JT25.items():
    _t = SERIES["japan-tokei"]["topics"][_k]
    _o = [x for x in _b if x in _t or x == "japan-tokei-1925"]
    SERIES["japan-tokei"]["topics"][_k] = {x: (_v if x == "japan-tokei-1925" else _t[x]) for x in _o}
_JT22 = {"Weights, measures and currency": ["16 貨幣及度量衡"], "Land and climate": ["1 土地", "2 氣象"],
         "Population": ["3 人口"],
         "Agriculture, forestry and fisheries": ["4 農業", "5 家畜及家禽", "6 山林及狩獵", "7 漁業及製鹽"],
         "Mining and industry": ["8 鑛業", "9 工業及賃金", "13 電氣事業及瓦斯事業"],
         "Commerce and banking": ["11 內國商業及會社", "12 產業組合及同業組合", "17 銀行及金融", "18 保險"],
         "Foreign trade": ["10 外國貿易"], "Transport and communications": ["14 交通", "15 通信及郵便爲替貯金"],
         "Social work and welfare": ["19 官廳現業員共濟組合", "20 救育及慈惠"],
         "Education, shrines and religion": ["23 敎育", "24 社寺及敎會"],
         "Police, public health and disasters": ["21 災害", "22 衞生", "25 警察"],
         "Justice": ["26 裁判及登記", "27 監獄"], "Public finance": ["30 財政"],
         "Elections, officials, military, honours and pensions": ["28 陸軍", "29 海軍", "31 爵位勳章及褒章", "32 議員選擧",
                                                                 "33 官吏公吏及恩給"]}
_b.insert(_b.index("japan-tokei-1924"), "japan-tokei-1922")
for _k, _v in _JT22.items():
    _t = SERIES["japan-tokei"]["topics"][_k]
    _o = [x for x in _b if x in _t or x == "japan-tokei-1922"]
    SERIES["japan-tokei"]["topics"][_k] = {x: (_v if x == "japan-tokei-1922" else _t[x]) for x in _o}
# the 1923 volume has the same 34 chapter names as 1922
_b.insert(_b.index("japan-tokei-1924"), "japan-tokei-1923")
for _k, _v in _JT22.items():
    _t = SERIES["japan-tokei"]["topics"][_k]
    _o = [x for x in _b if x in _t or x == "japan-tokei-1923"]
    SERIES["japan-tokei"]["topics"][_k] = {x: (_v if x == "japan-tokei-1923" else _t[x]) for x in _o}
# No. 40 (December 1921): the same 34 chapters, six of them spelled differently in its contents
_J40 = {"11 內國商業及會社": "11 内國商業及會社", "12 產業組合及同業組合": "12 産業組合及同業組合", "15 通信及郵便爲替貯金": "15 通信及郵便爲替貯金事業",
        "19 官廳現業員共濟組合": "19 官廳使用現業員共濟組合", "23 敎育": "23 教育"}
_b.insert(_b.index("japan-tokei-1922"), "japan-tokei-1921-40")
for _k, _v in _JT22.items():
    _t = SERIES["japan-tokei"]["topics"][_k]
    _o = [x for x in _b if x in _t or x == "japan-tokei-1921-40"]
    SERIES["japan-tokei"]["topics"][_k] = {x: ([_J40.get(c, c) for c in _v] if x == "japan-tokei-1921-40" else _t[x]) for x in _o}
# No. 38 (March 1920): the same 34 chapters, two of them spelled differently in its contents
_J38 = {"15 通信及郵便爲替貯金": "15 通信及郵便爲替貯金事業", "19 官廳現業員共濟組合": "19 官廳使用現業員共濟組合"}
_b.insert(_b.index("japan-tokei-1921"), "japan-tokei-1920")
for _k, _v in _JT22.items():
    _t = SERIES["japan-tokei"]["topics"][_k]
    _o = [x for x in _b if x in _t or x == "japan-tokei-1920"]
    SERIES["japan-tokei"]["topics"][_k] = {x: ([_J38.get(c, c) for c in _v] if x == "japan-tokei-1920" else _t[x]) for x in _o}

_J37 = {"15 通信及郵便爲替貯金": "15 通信及郵便爲替貯金事業", "19 官廳現業員共濟組合": "19 官廳使用現業員共濟組合"}
_b.insert(_b.index("japan-tokei-1920"), "japan-tokei-1918")
for _k, _v in _JT22.items():
    _t = SERIES["japan-tokei"]["topics"][_k]
    _o = [x for x in _b if x in _t or x == "japan-tokei-1918"]
    SERIES["japan-tokei"]["topics"][_k] = {x: ([_J37.get(c, c) for c in _v] if x == "japan-tokei-1918" else _t[x]) for x in _o}

# No. 36: its separate chapters 34-38 (Hokkaido, Korea, Taiwan, Karafuto, Kwantung) have no topic of their own (as in 1915)
_J36 = {"15 通信及郵便爲替貯金": "15 通信及郵便爲替貯金事業", "19 官廳現業員共濟組合": "19 官廳使用現業員共濟組合"}
_b.insert(_b.index("japan-tokei-1918"), "japan-tokei-1918-36")
for _k, _v in _JT22.items():
    _t = SERIES["japan-tokei"]["topics"][_k]
    _o = [x for x in _b if x in _t or x == "japan-tokei-1918-36"]
    SERIES["japan-tokei"]["topics"][_k] = {x: ([_J36.get(c, c) for c in _v] if x == "japan-tokei-1918-36" else _t[x]) for x in _o}

# No. 35: its separate chapters 34-38 (Hokkaido, Korea, Taiwan, Karafuto, Kwantung) have no topic of their own (as in 1915 and No. 36)
_J35 = {"15 通信及郵便爲替貯金": "15 通信及郵便爲替貯金事業", "19 官廳現業員共濟組合": "19 官廳使用現業員共濟組合"}
_b.insert(_b.index("japan-tokei-1918-36"), "japan-tokei-1916")
for _k, _v in _JT22.items():
    _t = SERIES["japan-tokei"]["topics"][_k]
    _o = [x for x in _b if x in _t or x == "japan-tokei-1916"]
    SERIES["japan-tokei"]["topics"][_k] = {x: ([_J35.get(c, c) for c in _v] if x == "japan-tokei-1916" else _t[x]) for x in _o}

# No. 33: its separate chapters 34-38 (Hokkaido, Korea, Taiwan, Karafuto, Kwantung) have no topic of their own (as in 1915, No. 36 and No. 35)
_J33 = {"15 通信及郵便爲替貯金": "15 通信及郵便爲替貯金事業", "19 官廳現業員共濟組合": "19 官廳使用現業員共濟組合"}
_b.insert(_b.index("japan-tokei-1915"), "japan-tokei-1914")
for _k, _v in _JT22.items():
    _t = SERIES["japan-tokei"]["topics"][_k]
    _o = [x for x in _b if x in _t or x == "japan-tokei-1914"]
    SERIES["japan-tokei"]["topics"][_k] = {x: ([_J33.get(c, c) for c in _v] if x == "japan-tokei-1914" else _t[x]) for x in _o}

# No. 30 (December 1911): 34 chapters of its own order; 30-34 (Hokkaido, Korea, Taiwan, Karafuto, Kwantung) have no topic of their own
_J30 = {"Land and climate": ["1 土地", "2 氣象"], "Population": ["3 人口"],
        "Agriculture, forestry and fisheries": ["4 農業", "5 山林及狩獵", "6 漁業及製鹽"], "Mining and industry": ["7 鑛業", "8 工業及賃金"],
        "Commerce and banking": ["10 内國商業及會社", "20 銀行及金融", "21 貯金及保險"], "Foreign trade": ["9 外國貿易"],
        "Transport and communications": ["16 築造", "17 陸運", "18 水運", "19 郵便及電信電話"], "Social work and welfare": ["22 救育及慈惠"],
        "Education, shrines and religion": ["11 敎育", "12 社寺及敎會"], "Police, public health and disasters": ["14 警察", "23 衞生"],
        "Justice": ["13 裁判及登記", "15 監獄"], "Public finance": ["26 財政"],
        "Elections, officials, military, honours and pensions": ["24 陸軍", "25 海軍", "27 爵位勳章及褒章", "28 議員選擧", "29 官吏公吏及恩給"]}
_b.insert(_b.index("japan-tokei-1914"), "japan-tokei-1911")
for _k, _v in _J30.items():
    _t = SERIES["japan-tokei"]["topics"][_k]
    _o = [x for x in _b if x in _t or x == "japan-tokei-1911"]
    SERIES["japan-tokei"]["topics"][_k] = {x: (_v if x == "japan-tokei-1911" else _t[x]) for x in _o}

# No. 29 (December 1910): 33 chapters of its own order; 30-33 (Hokkaido, Korea, Taiwan, Karafuto) have no topic of their own
_J29 = {"Land and climate": ["1 土地", "2 氣象"], "Population": ["3 人口"],
        "Agriculture, forestry and fisheries": ["4 農業", "5 山林及狩獵", "6 漁業及製鹽"], "Mining and industry": ["7 鑛業", "8 工業及賃金"],
        "Commerce and banking": ["10 內國商業及會社", "11 銀行及金融", "23 貯金及保險"], "Foreign trade": ["9 外國貿易"],
        "Transport and communications": ["12 陸運", "13 水運", "14 郵便及電信電話", "15 築造"], "Social work and welfare": ["22 救育及慈惠"],
        "Education, shrines and religion": ["16 敎育", "17 社寺及敎會"], "Police, public health and disasters": ["19 警察", "21 衞生"],
        "Justice": ["18 裁判及登記", "20 監獄"], "Public finance": ["26 財政"],
        "Elections, officials, military, honours and pensions": ["24 陸軍", "25 海軍", "27 爵位勳章及褒章", "28 議員選擧", "29 官吏公吏及恩給"]}
_b.insert(_b.index("japan-tokei-1911"), "japan-tokei-1910")
for _k, _v in _J29.items():
    _t = SERIES["japan-tokei"]["topics"][_k]
    _o = [x for x in _b if x in _t or x == "japan-tokei-1910"]
    SERIES["japan-tokei"]["topics"][_k] = {x: (_v if x == "japan-tokei-1910" else _t[x]) for x in _o}

# No. 28 (December 1909): 32 chapters of its own order; 30-32 (Hokkaido, Taiwan, Karafuto) have no topic of their own
_J28 = {"Land and climate": ["1 土地", "2 氣象"], "Population": ["3 人口"],
        "Agriculture, forestry and fisheries": ["4 農業", "5 山林及狩獵", "6 漁業及製鹽"], "Mining and industry": ["7 鑛業", "8 工業及賃銀"],
        "Commerce and banking": ["10 內國商業及會社", "11 銀行及金融", "23 貯金及保險"], "Foreign trade": ["9 外國貿易"],
        "Transport and communications": ["12 陸運", "13 水運", "14 郵便及電信電話", "15 築造"], "Social work and welfare": ["22 救育及慈惠"],
        "Education, shrines and religion": ["16 敎育", "17 社寺及敎會"], "Police, public health and disasters": ["19 警察", "21 衞生"],
        "Justice": ["18 裁判及登記", "20 監獄"], "Public finance": ["26 財政"],
        "Elections, officials, military, honours and pensions": ["24 陸軍", "25 海軍", "27 爵位勳章及褒章", "28 議員選擧", "29 官吏公吏及恩給"]}
_b.insert(_b.index("japan-tokei-1910"), "japan-tokei-1909")
for _k, _v in _J28.items():
    _t = SERIES["japan-tokei"]["topics"][_k]
    _o = [x for x in _b if x in _t or x == "japan-tokei-1909"]
    SERIES["japan-tokei"]["topics"][_k] = {x: (_v if x == "japan-tokei-1909" else _t[x]) for x in _o}

# No. 27 (December 1908): 31 chapters of its own order; 30-31 (Hokkaido, Taiwan) have no topic of their own
_J27 = {"Land and climate": ["1 土地"], "Population": ["2 人口"],
        "Agriculture, forestry and fisheries": ["10 農業", "11 山林及狩獵", "12 漁業及製鹽"], "Mining and industry": ["13 鑛山", "14 工業"],
        "Commerce and banking": ["16 內國商業", "17 會社", "24 銀行及金融", "25 貯金及保險"], "Foreign trade": ["15 外國貿易"],
        "Transport and communications": ["18 陸運", "19 水運", "20 郵便及電信電話", "21 築造"], "Social work and welfare": ["23 救育"],
        "Education, shrines and religion": ["3 敎育", "4 社寺及敎會"], "Police, public health and disasters": ["6 警察", "22 衞生"],
        "Justice": ["5 民事及刑事裁判", "7 監獄"], "Public finance": ["26 財政"],
        "Elections, officials, military, honours and pensions": ["8 陸軍", "9 海軍", "27 爵位勳章及褒章", "28 議員選擧", "29 官制及附錄"]}
_b.insert(_b.index("japan-tokei-1909"), "japan-tokei-1908")
for _k, _v in _J27.items():
    _t = SERIES["japan-tokei"]["topics"][_k]
    _o = [x for x in _b if x in _t or x == "japan-tokei-1908"]
    SERIES["japan-tokei"]["topics"][_k] = {x: (_v if x == "japan-tokei-1908" else _t[x]) for x in _o}

# No. 26 (November 1907): 31 chapters of its own order; 30-31 (Hokkaido, Taiwan) have no topic of their own
_J26 = {"Land and climate": ["1 土地"], "Population": ["2 人口"],
        "Agriculture, forestry and fisheries": ["10 農業", "11 山林及狩獵", "12 漁業及製鹽"], "Mining and industry": ["13 鑛山", "14 工業"],
        "Commerce and banking": ["16 內國商業", "17 會社", "24 銀行及金融", "25 貯金及保險"], "Foreign trade": ["15 外國貿易"],
        "Transport and communications": ["18 陸運", "19 水運", "20 郵便及電信電話", "21 築造"], "Social work and welfare": ["23 救育"],
        "Education, shrines and religion": ["3 敎育", "4 社寺及敎會"], "Police, public health and disasters": ["6 警察", "22 衛生"],
        "Justice": ["5 民事及刑事裁判", "7 監獄"], "Public finance": ["26 財政"],
        "Elections, officials, military, honours and pensions": ["8 陸軍", "9 海軍", "27 爵位勳章及褒章", "28 議員選擧", "29 官制及附錄"]}
_b.insert(_b.index("japan-tokei-1908"), "japan-tokei-1907")
for _k, _v in _J26.items():
    _t = SERIES["japan-tokei"]["topics"][_k]
    _o = [x for x in _b if x in _t or x == "japan-tokei-1907"]
    SERIES["japan-tokei"]["topics"][_k] = {x: (_v if x == "japan-tokei-1907" else _t[x]) for x in _o}

# No. 25 (November 1906): 31 chapters of its own order; 30-31 (Hokkaido, Taiwan) have no topic of their own
_J25 = {"Land and climate": ["1 土地"], "Population": ["2 人口"],
        "Agriculture, forestry and fisheries": ["10 農業", "11 山林及狩獵", "12 漁業及製鹽"], "Mining and industry": ["13 鑛山", "14 工業"],
        "Commerce and banking": ["16 內國商業", "17 會社", "18 貯金及保險", "25 銀行及金融"], "Foreign trade": ["15 外國貿易"],
        "Transport and communications": ["19 陸運", "20 水運", "21 郵便及電信電話", "22 築造"], "Social work and welfare": ["24 救育"],
        "Education, shrines and religion": ["3 敎育", "4 社寺及敎會"], "Police, public health and disasters": ["6 警察", "23 衞生"],
        "Justice": ["5 民事及刑事裁判", "7 監獄"], "Public finance": ["26 財政"],
        "Elections, officials, military, honours and pensions": ["8 陸軍", "9 海軍", "27 爵位勳章及褒章", "28 議員選擧", "29 官制及附錄"]}
_b.insert(_b.index("japan-tokei-1907"), "japan-tokei-1906")
for _k, _v in _J25.items():
    _t = SERIES["japan-tokei"]["topics"][_k]
    _o = [x for x in _b if x in _t or x == "japan-tokei-1906"]
    SERIES["japan-tokei"]["topics"][_k] = {x: (_v if x == "japan-tokei-1906" else _t[x]) for x in _o}

# No. 24 (November 1905): 31 chapters of its own order; 30-31 (Hokkaido, Taiwan) have no topic of their own
_J24 = {"Land and climate": ["1 土地"], "Population": ["2 人口"],
        "Agriculture, forestry and fisheries": ["10 農業", "11 山林及狩獵", "12 漁業及製鹽"], "Mining and industry": ["13 鑛山", "14 工業"],
        "Commerce and banking": ["16 內國商業", "17 會社", "18 貯金及保險", "25 銀行及金融"], "Foreign trade": ["15 外國貿易"],
        "Transport and communications": ["19 陸運", "20 水運", "21 郵便及電信電話", "22 築造"], "Social work and welfare": ["24 救育"],
        "Education, shrines and religion": ["3 敎育", "4 社寺及敎會"], "Police, public health and disasters": ["6 警察", "23 衞生"],
        "Justice": ["5 民事及刑事裁判", "7 監獄"], "Public finance": ["26 財政"],
        "Elections, officials, military, honours and pensions": ["8 陸軍", "9 海軍", "27 爵位勳章及褒章", "28 議員選擧", "29 官制及附錄"]}
_b.insert(_b.index("japan-tokei-1906"), "japan-tokei-1905")
for _k, _v in _J24.items():
    _t = SERIES["japan-tokei"]["topics"][_k]
    _o = [x for x in _b if x in _t or x == "japan-tokei-1905"]
    SERIES["japan-tokei"]["topics"][_k] = {x: (_v if x == "japan-tokei-1905" else _t[x]) for x in _o}

# No. 23 (November 1904): 31 chapters of its own order; 30-31 (Hokkaido, Taiwan) have no topic of their own
_J23 = {"Land and climate": ["1 土地"], "Population": ["2 人口"],
        "Agriculture, forestry and fisheries": ["10 農業", "11 山林及狩獵", "12 漁業及製鹽"], "Mining and industry": ["13 鑛山", "14 工業"],
        "Commerce and banking": ["16 內國商業", "17 會社", "18 貯金及保險", "26 銀行及金融"], "Foreign trade": ["15 外國貿易"],
        "Transport and communications": ["19 陸運", "20 水運", "21 郵便及電信電話", "22 築造"], "Social work and welfare": ["24 救育"],
        "Education, shrines and religion": ["3 敎育", "4 社寺及敎會"], "Police, public health and disasters": ["6 警察", "23 衞生"],
        "Justice": ["5 民事及刑事裁判", "7 監獄"], "Public finance": ["25 財政"],
        "Elections, officials, military, honours and pensions": ["8 陸軍", "9 海軍", "27 爵位勳章及褒章", "28 議員選擧", "29 官制及附錄"]}
_b.insert(_b.index("japan-tokei-1905"), "japan-tokei-1904")
for _k, _v in _J23.items():
    _t = SERIES["japan-tokei"]["topics"][_k]
    _o = [x for x in _b if x in _t or x == "japan-tokei-1904"]
    SERIES["japan-tokei"]["topics"][_k] = {x: (_v if x == "japan-tokei-1904" else _t[x]) for x in _o}

# No. 22 (November 1903): 31 chapters of its own order; 30-31 (Hokkaido, Taiwan) have no topic of their own
_J22 = {"Land and climate": ["1 土地"], "Population": ["2 人口"],
        "Agriculture, forestry and fisheries": ["10 農業", "11 山林", "12 漁業及製鹽"], "Mining and industry": ["13 鑛山", "14 工業"],
        "Commerce and banking": ["16 內國商業", "17 會社", "18 貯金及保險", "26 銀行及金融"], "Foreign trade": ["15 外國貿易"],
        "Transport and communications": ["19 陸運", "20 水運", "21 郵便及電信電話", "22 築造"], "Social work and welfare": ["24 救育"],
        "Education, shrines and religion": ["3 敎育", "4 社寺及敎會"], "Police, public health and disasters": ["6 警察", "23 衞生"],
        "Justice": ["5 民事及刑事裁判", "7 監獄"], "Public finance": ["25 財政"],
        "Elections, officials, military, honours and pensions": ["8 陸軍", "9 海軍", "27 爵位勳章及褒章", "28 議員選擧", "29 官制及附錄"]}
_b.insert(_b.index("japan-tokei-1904"), "japan-tokei-1903")
for _k, _v in _J22.items():
    _t = SERIES["japan-tokei"]["topics"][_k]
    _o = [x for x in _b if x in _t or x == "japan-tokei-1903"]
    SERIES["japan-tokei"]["topics"][_k] = {x: (_v if x == "japan-tokei-1903" else _t[x]) for x in _o}

# Nos. 21-19 (November 1902, 1901, 1900): 30 chapters each; 30 (Hokkaido and Taiwan) has no topic of its own; No. 20 has its own order
_J21 = {"Land and climate": ["1 土地"], "Population": ["2 人口"],
        "Agriculture, forestry and fisheries": ["10 農業", "11 山林及鳥獸獵", "12 漁業及製鹽"], "Mining and industry": ["13 鑛山", "14 工業"],
        "Commerce and banking": ["16 內國商業", "17 會社", "18 貯金及保險", "26 銀行及金融"], "Foreign trade": ["15 外國貿易"],
        "Transport and communications": ["19 陸運", "20 水運", "21 郵便及電信電話", "22 築造"], "Social work and welfare": ["24 救育"],
        "Education, shrines and religion": ["3 敎育", "4 社寺及敎會"], "Police, public health and disasters": ["6 警察", "23 衞生"],
        "Justice": ["5 民事及刑事裁判", "7 監獄"], "Public finance": ["25 財政"],
        "Elections, officials, military, honours and pensions": ["8 陸軍", "9 海軍", "27 爵位勳章及褒章", "28 議員選擧", "29 官制及附錄"]}
_J20 = {**_J21, "Education, shrines and religion": ["3 敎育", "4 社寺"], "Commerce and banking": ["16 內國商業", "17 銀行及金融", "18 會社", "19 貯金及保險"],
        "Transport and communications": ["20 陸運", "21 水運", "22 郵便及電信電話", "23 築造"], "Social work and welfare": ["25 救育"],
        "Police, public health and disasters": ["6 警察", "24 衞生"], "Public finance": ["26 財政"]}
_J19 = {**_J21, "Education, shrines and religion": ["3 敎育", "4 社寺"]}
for _n, _next, _m in (("japan-tokei-1902", "japan-tokei-1903", _J21), ("japan-tokei-1901", "japan-tokei-1902", _J20), ("japan-tokei-1900", "japan-tokei-1901", _J19)):
    _b.insert(_b.index(_next), _n)
    for _k, _v in _m.items():
        _t = SERIES["japan-tokei"]["topics"][_k]
        SERIES["japan-tokei"]["topics"][_k] = {x: (_v if x == _n else _t[x]) for x in _b if x in _t or x == _n}

# No. 32 (January 1914): 36 chapters of its own order; 32-36 (Hokkaido, Korea, Taiwan, Karafuto, Kwantung) have no topic of their own
_J32 = {"Land and climate": ["1 土地", "2 氣象"], "Population": ["3 人口"],
        "Agriculture, forestry and fisheries": ["4 農業", "5 家畜及家禽", "6 山林及狩獵", "7 漁業及製鹽"], "Mining and industry": ["8 鑛業", "9 工業及賃金", "12 電氣事業及瓦斯事業"],
        "Commerce and banking": ["11 內國商業及會社", "15 銀行及金融", "16 貯金及保險"], "Foreign trade": ["10 外國貿易"],
        "Transport and communications": ["13 交通", "14 郵便及電信電話"], "Social work and welfare": ["17 官廳使用現業員共濟組合", "18 救育及慈惠"],
        "Education, shrines and religion": ["21 教育", "22 社寺及敎會"], "Police, public health and disasters": ["19 災害", "20 衞生", "24 警察"],
        "Justice": ["23 裁判及登記", "25 監獄"], "Public finance": ["28 財政"],
        "Elections, officials, military, honours and pensions": ["26 陸軍", "27 海軍", "29 爵位勳章及褒章", "30 議員選擧", "31 官吏、公吏及恩給"]}
_b.insert(_b.index("japan-tokei-1914"), "japan-tokei-1914-32")
for _k, _v in _J32.items():
    _t = SERIES["japan-tokei"]["topics"][_k]
    _o = [x for x in _b if x in _t or x == "japan-tokei-1914-32"]
    SERIES["japan-tokei"]["topics"][_k] = {x: (_v if x == "japan-tokei-1914-32" else _t[x]) for x in _o}

# No. 31 (December 1912): 35 chapters of its own order; 31-35 (Hokkaido, Korea, Taiwan, Karafuto, Kwantung) have no topic of their own
_J31 = {"Land and climate": ["1 土地", "2 氣象"], "Population": ["3 人口"],
        "Agriculture, forestry and fisheries": ["4 農業", "5 山林及狩獵", "6 漁業及製鹽"], "Mining and industry": ["7 鑛業", "8 工業及賃金", "12 電燈及瓦斯"],
        "Commerce and banking": ["10 內國商業及會社", "16 銀行及金融", "17 貯金及保險"], "Foreign trade": ["9 外國貿易"],
        "Transport and communications": ["11 土木", "13 陸運", "14 水運", "15 郵便及電信電話"], "Social work and welfare": ["18 救育及慈惠"],
        "Education, shrines and religion": ["20 敎育", "21 社寺及敎會"], "Police, public health and disasters": ["19 衛生", "23 警察"],
        "Justice": ["22 裁判及登記", "24 監獄"], "Public finance": ["27 財政"],
        "Elections, officials, military, honours and pensions": ["25 陸軍", "26 海軍", "28 爵位勳章及褒章", "29 議員選擧", "30 官吏、公吏及恩給"]}
_b.insert(_b.index("japan-tokei-1914-32"), "japan-tokei-1912")
for _k, _v in _J31.items():
    _t = SERIES["japan-tokei"]["topics"][_k]
    _o = [x for x in _b if x in _t or x == "japan-tokei-1912"]
    SERIES["japan-tokei"]["topics"][_k] = {x: (_v if x == "japan-tokei-1912" else _t[x]) for x in _o}
