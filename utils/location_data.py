"""Offline country, state, district, and village choices for the forecast form."""

LOCATION_HIERARCHY = {
    "India": {
        "Andhra Pradesh": {
            "Anantapuramu": ["Anantapur", "Kalyandurg", "Hindupur", "Puttaparthi"],
            "Annamayya": ["Rajampet", "Rayachoti", "Muddanur", "C.K. Dinne"],
            "Bapatla": ["Bapatla", "Chirala", "Martur", "Parchur"],
            "Chittoor": ["Tirupati", "Chittoor", "Palamaner", "Srikalahasti"],
            "Dr. B.R. Ambedkar Konaseema": ["Amalapuram", "Razole", "Mummidivaram", "Ramachandrapuram"],
            "East Godavari": ["Rajahmundry", "Kakinada", "Tuni", "Samalkot"],
            "Eluru": ["Eluru", "Denduluru", "Pedapadu", "Nuzvid"],
            "Guntur": ["Guntur", "Tenali", "Mangalagiri", "Repalle"],
            "Kadapa": ["Kadapa", "Proddatur", "Jammalamadugu", "Badvel"],
            "Kakinada": ["Kakinada", "Pedapuram", "Pithapuram", "Jaggampeta"],
            "Krishna": ["Vijayawada", "Machilipatnam", "Gudivada", "Nandigama"],
            "Kurnool": ["Kurnool", "Nandyal", "Adoni", "Koilkuntla"],
            "Nellore": ["Nellore", "Gudur", "Sullurpeta", "Venkatagiri"],
            "NTR": ["Vijayawada", "Mogalthur", "Kanchikacherla", "Gannavaram"],
            "Palnadu": ["Narasaraopet", "Sattenapalli", "Bollapalli", "Vinukonda"],
            "Parvathipuram Manyam": ["Parvathipuram", "Salur", "Bobbili", "Palakonda"],
            "Prakasam": ["Ongole", "Markapur", "Kandukur", "Addanki"],
            "Srikakulam": ["Srikakulam", "Amudalavalasa", "Palasa", "Ichchapuram"],
            "Sri Satya Sai": ["Puttaparthi", "Anantapur", "Dharmavaram", "Penukonda"],
            "Tirupati": ["Tirupati", "Renigunta", "Chandragiri", "Srikalahasti"],
            "Visakhapatnam": ["Visakhapatnam", "Gajuwaka", "Anakapalle", "Yelamanchili"],
            "Vizianagaram": ["Vizianagaram", "Cheepurupalli", "Bobbili", "Parvathipuram"],
            "West Godavari": ["Bhimavaram", "Eluru", "Tanuku", "Palakollu"],
            "Y.S.R. Kadapa": ["Kadapa", "Rajampet", "Rayachoti", "Mydukur"],
        },
        "Bihar": {
            "Patna": ["Patna", "Kankarbagh", "Danapur", "Bihar Sharif"],
        },
        "Telangana": {
            "Adilabad": ["Adilabad", "Nirmal", "Mancherial", "Bellampalli"],
            "Bhadradri Kothagudem": ["Kothagudem", "Manuguru", "Chandrugonda", "Bhadrachalam"],
            "Hanumakonda": ["Hanumakonda", "Warangal", "Kazipet", "Mulugu"],
            "Hyderabad": ["Hyderabad", "Secunderabad", "Madhapur", "Gachibowli"],
            "Jagtial": ["Jagtial", "Korutla", "Metpally", "Sircilla"],
            "Jangaon": ["Jangaon", "Nellikuduru", "Bhoopalpally", "Pazhanganoor"],
            "Jayashankar Bhupalpally": ["Bhupalpally", "Mulugu", "Ghanpur", "Marriguda"],
            "Jogulamba Gadwal": ["Gadwal", "Alampur", "Itikyala", "Raichur"],
            "Kamareddy": ["Kamareddy", "Banswada", "Yellareddy", "Medak"],
            "Karimnagar": ["Karimnagar", "Jagtial", "Sircilla", "Vemulawada"],
            "Khammam": ["Khammam", "Madhira", "Sathupalli", "Kallur"],
            "Komaram Bheem Asifabad": ["Asifabad", "Kagaznagar", "Wankdi", "Koutala"],
            "Mahabubabad": ["Mahabubabad", "Narsampet", "Garla", "Murgam"],
            "Mahabubnagar": ["Mahabubnagar", "Jadcherla", "Moinabad", "Nagarkurnool"],
            "Mancherial": ["Mancherial", "Bellampalli", "Naspur", "Jaipur"],
            "Medak": ["Medak", "Sangareddy", "Patancheru", "Dubbak"],
            "Medchal-Malkajgiri": ["Medchal", "Malkajgiri", "Qutubullapur", "Ghatkesar"],
            "Mulugu": ["Mulugu", "Tadvai", "Eturnagaram", "Govindaraopet"],
            "Nagarkurnool": ["Nagarkurnool", "Achampet", "Kalvakurthi", "Kollapur"],
            "Nalgonda": ["Nalgonda", "Suryapet", "Bhongir", "Nakrekal"],
            "Narayanpet": ["Narayanpet", "Makhtal", "Dharoor", "Pangal"],
            "Nirmal": ["Nirmal", "Kuntala", "Mudhole", "Basar"],
            "Nizamabad": ["Nizamabad", "Armoor", "Banswada", "Kamareddy"],
            "Peddapalli": ["Peddapalli", "Ramagundam", "Manthani", "Julurupadu"],
            "Rajanna Sircilla": ["Sircilla", "Vemulawada", "Kamanpur", "Mustabad"],
            "Ranga Reddy": ["Shamshabad", "Ghatkesar", "Moinabad", "Rajendranagar"],
            "Sangareddy": ["Sangareddy", "Patancheru", "Zaheerabad", "Kandi"],
            "Siddipet": ["Siddipet", "Motakondur", "Koheda", "Cherial"],
            "Suryapet": ["Suryapet", "Huzurnagar", "Nuthankal", "Jajireddygudem"],
            "Vikarabad": ["Vikarabad", "Pudur", "Nawabpet", "Manchal"],
            "Wanaparthy": ["Wanaparthy", "Pebbair", "Kothakota", "Gopalpet"],
            "Warangal": ["Warangal", "Kazipet", "Narsampet", "Hasanparthy"],
            "Yadadri Bhuvanagiri": ["Bhuvanagiri", "Choutuppal", "Yadagirigutta", "Bommalaramaram"],
        },
        "Uttar Pradesh": {
            "Sitapur": [
                "Bisarpur", "Bisolgarh", "Chandapur", "Dashrathgarh",
                "Haripur", "Kalanpur", "Kadipur", "Khairpur", "Nagla",
                "Ramgarh", "Sitapur", "Sukhdevpur", "Tandpur",
            ],
        },
        "Rajasthan": {
            "Jaisalmer": ["Dhani", "Bajrangpur", "Bundarpur", "Raipur"],
        },
        "Himachal Pradesh": {
            "Shimla": ["Devli", "Jamunpur", "Panchgaon", "Begumpur"],
        },
    }
}


def countries():
    return list(LOCATION_HIERARCHY)


def states(country):
    return list(LOCATION_HIERARCHY.get(country, {}))


def districts(country, state):
    return list(LOCATION_HIERARCHY.get(country, {}).get(state, {}))


def villages(country, state, district):
    return LOCATION_HIERARCHY.get(country, {}).get(state, {}).get(district, [])
