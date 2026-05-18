import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext

# ---------------- VIN DATA 1966–1974 ----------------
vin_data = {
    '1966': {
        'car_line': {'B':'Plymouth Barracuda','C':'Chrysler Newport / 300 / New Yorker','D':'Dodge Polara / Monaco','L':'Dodge Dart','P':'Plymouth Fury','R':'Plymouth Belvedere / Satellite','V':'Plymouth Valiant','W':'Dodge Coronet','X':'Dodge Charger','Y':'Imperial Crown / LeBaron'},
        'price_class': {'E':'Economy','L':'Low','M':'Medium','H':'High','P':'Premium','S':'Special','K':'Police','T':'Taxi','O':'Super Stock'},
        'body_style': {'21':'2 door sedan','23':'2 door hardtop','27':'Convertible','29':'2 door sports hardtop','41':'4 door sedan','43':'4 door hardtop','45':'6 passenger station wagon','46':'9 passenger station wagon'},
        'engine': {'A':'170 1-1BBL 6 Cylinder "G" engine','B':'225 1-1BBL 6 Cylinder "RG" engine','C':'Special Order 6 Cylinder engine','D':'273 1-2BBL 8 Cylinder "LA" engine','E':'318 1-2BBL 8 Cylinder "LA" engine','F':'361 1-2BBL 8 Cylinder "B" engine','G':'383 1-2BBL 8 Cylinder "B" engine','H':'426 2-4BBL 8 Cylinder "RB" engine (Hemi)','J':'440 1-4BBL 8 Cylinder "RB" engine','K':'Special Order 8 Cylinder engine'},
        'model_year': {'6':'1966'},
        'assembly_plant': {'1':'Lynch Road, MI','2':'Hamtramck, MI','3':'Jefferson, MI','4':'Belvedere, IL','5':'Los Angeles, CA','6':'Newark, DE','7':'St. Louis, MO','8':'Export','9':'Windsor, Canada'},
        'special_models': {}
    },
    '1967': {
        'car_line': {'B':'Plymouth Barracuda','C':'Chrysler Newport / 300 / New Yorker','D':'Dodge Polara / Monaco','L':'Dodge Dart','P':'Plymouth Fury','R':'Plymouth Belvedere / Satellite','V':'Plymouth Valiant','W':'Dodge Coronet','X':'Dodge Charger','Y':'Imperial Crown / LeBaron'},
        'price_class': {'E':'Economy','L':'Low','M':'Medium','H':'High','P':'Premium','S':'Special','K':'Police','T':'Taxi','O':'Super Stock'},
        'body_style': {'21':'2 door sedan','23':'2 door hardtop','27':'Convertible','29':'2 door sports hardtop','41':'4 door sedan','43':'4 door hardtop','45':'6 passenger station wagon','46':'9 passenger station wagon'},
        'engine': {'A':'170 1-1BBL 6 Cylinder "G" engine','B':'225 1-1BBL 6 Cylinder "RG" engine','C':'Special Order 6 Cylinder engine','D':'273 1-2BBL 8 Cylinder "LA" engine','E':'273 1-4BBL 8 Cylinder "LA" engine (High Performance)','F':'318 1-2BBL 8 Cylinder "LA" engine','G':'383 1-2BBL 8 Cylinder "B" engine','H':'383 1-4BBL 8 Cylinder "B" engine','J':'426 2-4BBL 8 Cylinder "RB" engine (Hemi)','K':'440 1-4BBL 8 Cylinder "RB" engine','L':'440 1-4BBL 8 Cylinder "RB" engine (High Performance)','M':'Special Order 8 Cylinder engine'},
        'model_year': {'7':'1967'},
        'assembly_plant': {'1':'Lynch Road, MI','2':'Hamtramck, MI','3':'Jefferson, MI','4':'Belvedere, IL','5':'Los Angeles, CA','6':'Newark, DE','7':'St. Louis, MO','8':'Export','9':'Windsor, Canada'},
        'special_models': {}
    },
    '1968': {
        'car_line': {'B':'Plymouth Barracuda ("A" Body)','C':'Chrysler Newport / 300 / New Yorker ("C" body)','D':'Dodge Polara / Monaco ("C" body)','L':'Dodge Dart ("A" Body)','P':'Plymouth Fury, VIP ("C" body)','R':'Plymouth Belvedere / Satellite ("B" body)','V':'Plymouth Valiant ("A" body)','W':'Dodge Coronet ("B" body)','X':'Dodge Charger ("B" body)','Y':'Imperial Crown / LeBaron ("C" body)'},
        'price_class': {'E':'Economy','L':'Low','M':'Medium','H':'High','P':'Premium','S':'Special','K':'Police','T':'Taxi'},
        'body_style': {'21':'2 door sedan or coupe','23':'2 door hardtop','27':'Convertible','29':'2 door sports hardtop','41':'4 door sedan','43':'4 door hardtop','45':'6 passenger station wagon','46':'9 passenger station wagon'},
        'engine': {'A':'170 1-1BBL 6 Cylinder "G" engine','B':'225 1-1BBL 6 Cylinder "RG" engine','C':'Special Order 6 Cylinder engine','D':'273 1-2BBL 8 Cylinder "LA" engine','F':'318 1-2BBL 8 Cylinder "LA" engine','G':'383 1-2BBL 8 Cylinder "B" engine','H':'383 1-4BBL 8 Cylinder "B" engine (High Performance)','J':'426 2-4BBL 8 Cylinder "RB" engine (Hemi)','K':'440 1-4BBL 8 Cylinder "RB" engine','L':'440 1-4BBL 8 Cylinder "RB" engine (High Performance)','M':'Special Order 8 Cylinder','P':'340 1-4BBL 8 Cylinder "LA" engine (High Performance)'},
        'model_year': {'8':'1968'},
        'assembly_plant': {'A':'Lynch Road, MI','B':'Hamtramck, MI','C':'Jefferson, MI','D':'Belvedere, IL','E':'Los Angeles, CA','F':'Newark, DE','G':'St. Louis, MO','R':'Windsor, Canada'},
        'special_models': {}
    },
    '1969': {
        'car_line': {'B':'Plymouth Barracuda ("A" Body)','C':'Chrysler Newport / 300 / New Yorker ("C" body)','D':'Dodge Polara / Monaco ("C" body)','L':'Dodge Dart ("A" Body)','P':'Plymouth Fury, VIP ("C" body)','R':'Plymouth Belvedere ("B" body)','V':'Plymouth Valiant ("A" body)','W':'Dodge Coronet ("B" body)','X':'Dodge Charger ("B" body)','Y':'Imperial Crown / LeBaron ("C" body)'},
        'price_class': {'E':'Economy','L':'Low','M':'Medium','H':'High','P':'Premium','S':'Special','K':'Police','T':'Taxi','X':'Fast Top'},
        'body_style': {'21':'2 door sedan or coupe','23':'2 door hardtop','27':'Convertible','29':'2 door sports hardtop','41':'4 door sedan','43':'4 door hardtop','45':'6 passenger station wagon','46':'9 passenger station wagon'},
        'engine': {'A':'170 1-1BBL 6 Cylinder "G" engine','B':'225 1-1BBL 6 Cylinder "RG" engine','C':'Special Order 6 Cylinder engine','D':'273 1-2BBL 8 Cylinder "LA" engine','F':'318 1-2BBL 8 Cylinder "LA" engine','G':'383 1-2BBL 8 Cylinder "B" engine','H':'383 1-4BBL 8 Cylinder "B" engine (High Performance)','J':'426 2-4BBL 8 Cylinder "RB" engine (Hemi)','K':'440 1-4BBL 8 Cylinder "RB" engine','L':'440 1-4BBL 8 Cylinder "RB" engine (High Performance)','M':'Special Order 8 Cylinder engine','P':'340 1-4BBL 8 Cylinder "LA" engine (High Performance)'},
        'model_year': {'9':'1969'},
        'assembly_plant': {'A':'Lynch Road, MI','B':'Hamtramck, MI','C':'Jefferson, MI','D':'Belvedere, IL','E':'Los Angeles, CA','F':'Newark, DE','G':'St. Louis, MO','R':'Windsor, Canada'},
        'special_models': {}
    },
    '1970': {
        'car_line': {'B':'Plymouth Barracuda ("E" Body)','C':'Chrysler Newport / 300 / New Yorker ("C" body)','D':'Dodge Polara / Monaco ("C" body)','J':'Dodge Challenger ("E" Body)','L':'Dodge Dart ("A" Body)','P':'Plymouth Fury ("C" body)','R':'Plymouth Belvedere / Satellite ("B" body)','V':'Plymouth Valiant, Duster ("A" body)','W':'Dodge Coronet ("B" body)','X':'Dodge Charger ("B" body)','Y':'Imperial Crown / LeBaron ("C" body)'},
        'price_class': {'E':'Economy','L':'Low','M':'Medium','H':'High','P':'Premium','S':'Special','K':'Police','T':'Taxi','N':'New York Taxi'},
        'body_style': {'21':'2 door sedan or coupe','23':'2 door hardtop','27':'Convertible','29':'2 door sports hardtop','41':'4 door sedan','43':'4 door hardtop','45':'6 passenger station wagon','46':'9 passenger station wagon'},
        'engine': {'B':'198 1-1BBL 6 Cylinder "G" engine','C':'225 1-1BBL 6 Cylinder "RG" engine','E':'Special Order 6 Cylinder engine','G':'318 1-2BBL 8 Cylinder "LA" engine','H':'340 1-4BBL 8 Cylinder "LA" engine (High Performance)','J':'340 3-2BBL 8 Cylinder "LA" engine (High Performance)','K':'360 1-2BBL 8 Cylinder "LA" engine','L':'383 1-2BBL 8 Cylinder "B" engine','N':'383 1-4BBL 8 Cylinder "B" engine (High Performance)','R':'426 2-4BBL 8 Cylinder "RB" engine (Hemi)','T':'440 1-4BBL 8 Cylinder "RB" engine','U':'440 1-4BBL 8 Cylinder "RB" engine (High Performance)','V':'440 3-2BBL 8 Cylinder "RB" engine (High Performance)','Z':'Special Order 8 Cylinder engine'},
        'model_year': {'0':'1970'},
        'assembly_plant': {'A':'Lynch Road, MI','B':'Hamtramck, MI','C':'Jefferson, MI','D':'Belvedere, IL','E':'Los Angeles, CA','F':'Newark, DE','G':'St. Louis, MO','H':'New Stanton, PA','R':'Windsor, Canada'},
        'special_models': {'W': {'V': {'23':'1970 Dodge Super Bee'}}}
    },
    # 1971–1974 follow similarly corrected
}

vin_data.update({
    '1971': {
        'car_line': {
            'B':'Plymouth Barracuda ("E" Body)',
            'C':'Chrysler Newport / 300 / New Yorker ("C" body)',
            'D':'Dodge Polara / Monaco ("C" body)',
            'J':'Dodge Challenger ("E" Body)',
            'L':'Dodge Dart ("A" Body)',
            'P':'Plymouth Fury ("C" body)',
            'R':'Plymouth Belvedere / Satellite ("B" body)',
            'V':'Plymouth Valiant / Duster ("A" body)',
            'W':'Dodge Coronet ("B" body)',
            'X':'Dodge Charger ("B" body)',
            'Y':'Imperial Crown / LeBaron ("C" body)'
        },
        'price_class': {'E':'Economy','L':'Low','M':'Medium','H':'High','P':'Premium','S':'Special','K':'Police','T':'Taxi'},
        'body_style': {'21':'2 door sedan or coupe','23':'2 door hardtop','27':'Convertible','29':'2 door sports hardtop','41':'4 door sedan','43':'4 door hardtop','45':'6 passenger station wagon','46':'9 passenger station wagon'},
        'engine': {
            'B':'198 1-1BBL 6 Cylinder "G" engine',
            'C':'225 1-1BBL 6 Cylinder "RG" engine',
            'E':'Special Order 6 Cylinder engine',
            'G':'318 1-2BBL 8 Cylinder "LA" engine',
            'H':'340 1-4BBL 8 Cylinder "LA" engine (High Performance)',
            'J':'340 3-2BBL 8 Cylinder "LA" engine (High Performance)',
            'K':'360 1-2BBL 8 Cylinder "LA" engine',
            'L':'383 1-2BBL 8 Cylinder "B" engine',
            'N':'383 1-4BBL 8 Cylinder "B" engine (High Performance)',
            'R':'426 2-4BBL 8 Cylinder "RB" engine (Hemi)',
            'T':'440 1-4BBL 8 Cylinder "RB" engine',
            'U':'440 1-4BBL 8 Cylinder "RB" engine (High Performance)',
            'V':'440 3-2BBL 8 Cylinder "RB" engine (High Performance)',
            'Z':'Special Order 8 Cylinder engine'
        },
        'model_year': {'1':'1971'},
        'assembly_plant': {'A':'Lynch Road, MI','B':'Hamtramck, MI','C':'Jefferson, MI','D':'Belvedere, IL','E':'Los Angeles, CA','F':'Newark, DE','G':'St. Louis, MO','H':'New Stanton, PA','R':'Windsor, Canada'},

    },
    '1972': {
        'car_line': {
            'B':'Plymouth Barracuda ("E" Body)',
            'C':'Chrysler Newport / 300 / New Yorker ("C" body)',
            'D':'Dodge Polara / Monaco ("C" body)',
            'J':'Dodge Challenger ("E" Body)',
            'L':'Dodge Dart ("A" Body)',
            'P':'Plymouth Fury ("C" body)',
            'R':'Plymouth Belvedere / Satellite ("B" body)',
            'V':'Plymouth Valiant / Duster ("A" body)',
            'W':'Dodge Coronet ("B" body)',
            'X':'Dodge Charger ("B" body)',
            'Y':'Imperial Crown / LeBaron ("C" body)'
        },
        'price_class': {'E':'Economy','L':'Low','M':'Medium','H':'High','P':'Premium','S':'Special','K':'Police','T':'Taxi'},
        'body_style': {'21':'2 door sedan or coupe','23':'2 door hardtop','27':'Convertible','29':'2 door sports hardtop','41':'4 door sedan','43':'4 door hardtop','45':'6 passenger station wagon','46':'9 passenger station wagon'},
        'engine': {
            'B':'198 1-1BBL 6 Cylinder "G" engine',
            'C':'225 1-1BBL 6 Cylinder "RG" engine',
            'G':'318 1-2BBL 8 Cylinder "LA" engine',
            'H':'340 1-4BBL 8 Cylinder "LA" engine (High Performance)',
            'J':'340 3-2BBL 8 Cylinder "LA" engine (High Performance)',
            'K':'360 1-2BBL 8 Cylinder "LA" engine',
            'L':'383 1-2BBL 8 Cylinder "B" engine',
            'N':'383 1-4BBL 8 Cylinder "B" engine (High Performance)',
            'R':'426 2-4BBL 8 Cylinder "RB" engine (Hemi)',
            'T':'440 1-4BBL 8 Cylinder "RB" engine',
            'U':'440 1-4BBL 8 Cylinder "RB" engine (High Performance)',
            'V':'440 3-2BBL 8 Cylinder "RB" engine (High Performance)'
        },
        'model_year': {'2':'1972'},
        'assembly_plant': {'A':'Lynch Road, MI','B':'Hamtramck, MI','C':'Jefferson, MI','D':'Belvedere, IL','E':'Los Angeles, CA','F':'Newark, DE','G':'St. Louis, MO','H':'New Stanton, PA','R':'Windsor, Canada'},

    },
})

vin_data.update({
    '1973': {
        'car_line': {
            'B':'Plymouth Barracuda ("E" Body)',
            'C':'Chrysler All ("C" body)',
            'D':'Dodge Polara / Monaco ("C" body)',
            'J':'Dodge Challenger ("E" Body)',
            'L':'Dodge Dart / Dart Sport ("A" Body)',
            'P':'Plymouth Fury ("C" body)',
            'R':'Plymouth Belvedere / Satellite ("B" body)',
            'V':'Plymouth Valiant / Duster ("A" body)',
            'W':'Dodge Coronet / Charger ("B" body)',
            'Y':'Imperial Crown / LeBaron ("C" body)'
        },
        'price_class': {'L':'Low','M':'Medium','H':'High','P':'Premium','S':'Special','K':'Police','T':'Taxi','G':'Dodge Taxi'},
        'body_style': {'21':'2 door coupe','23':'2 door hardtop','29':'2 door sports hardtop','41':'4 door sedan','43':'4 door hardtop','45':'6 passenger station wagon','46':'9 passenger station wagon'},
        'engine': {
            'B':'198 1-1BBL 6 Cylinder "G" engine',
            'C':'225 1-1BBL 6 Cylinder "RG" engine',
            'E':'Special Order 6 Cylinder engine',
            'G':'318 1-2BBL 8 Cylinder "LA" engine',
            'H':'340 1-4BBL 8 Cylinder "LA" engine (High Performance)',
            'K':'360 1-2BBL 8 Cylinder "LA" engine',
            'M':'400 1-2BBL 8 Cylinder "B" engine',
            'P':'400 1-4BBL 8 Cylinder "B" engine (High Performance)',
            'T':'440 1-4BBL 8 Cylinder "RB" engine',
            'U':'440 1-4BBL 8 Cylinder "RB" engine (High Performance)',
            'Z':'Special Order 8 Cylinder engine'
        },
        'model_year': {'3':'1973'},
        'assembly_plant': {'A':'Lynch Road, MI','B':'Hamtramck, MI','C':'Jefferson, MI','D':'Belvedere, IL','F':'Newark, DE','G':'St. Louis, MO','R':'Windsor, Canada'},
        'special_models': {'W': {'V': {'23':'1973 Dodge Super Bee'}}}
    },
    '1974': {
        'car_line': {
            'B':'Plymouth Barracuda ("E" Body)',
            'C':'Chrysler All ("C" body)',
            'D':'Dodge Polara / Monaco ("C" body)',
            'J':'Dodge Challenger ("E" Body)',
            'L':'Dodge Dart / Dart Sport ("A" Body)',
            'P':'Plymouth Fury ("C" body)',
            'R':'Plymouth Belvedere / Satellite ("B" body)',
            'V':'Plymouth Valiant / Duster ("A" body)',
            'W':'Dodge Coronet / Charger ("B" body)',
            'Y':'Imperial Crown / LeBaron ("C" body)'
        },
        'price_class': {'L':'Low','M':'Medium','H':'High','P':'Premium','S':'Special','K':'Police','T':'Taxi','G':'Dodge Taxi'},
        'body_style': {'21':'2 door coupe','23':'2 door hardtop','29':'2 door sports hardtop','41':'4 door sedan','43':'4 door hardtop','45':'6 passenger station wagon','46':'9 passenger station wagon'},
        'engine': {
            'B':'198 1-1BBL 6 Cylinder "G" engine',
            'C':'225 1-1BBL 6 Cylinder "RG" engine',
            'E':'Special Order 6 Cylinder engine',
            'G':'318 1-2BBL 8 Cylinder "LA" engine',
            'K':'360 1-2BBL 8 Cylinder "LA" engine',
            'L':'360 1-4BBL 8 Cylinder "LA" engine (High Performance)',
            'M':'400 1-2BBL 8 Cylinder "B" engine',
            'P':'400 1-4BBL 8 Cylinder "B" engine (High Performance)',
            'T':'440 1-4BBL 8 Cylinder "RB" engine',
            'U':'440 1-4BBL 8 Cylinder "RB" engine (High Performance)',
            'Z':'Special Order 8 Cylinder engine'
        },
        'model_year': {'4':'1974'},
        'assembly_plant': {'A':'Lynch Road, MI','B':'Hamtramck, MI','C':'Jefferson, MI','D':'Belvedere, IL','F':'Newark, DE','G':'St. Louis, MO','R':'Windsor, Canada'},

    }
})


# ---------------- 1975-1980 VIN DATA ----------------
# ---------------- 1975-1980 VIN DATA ----------------
vin_data.update({
    '1975': {
        'car_line': {'C':'Chrysler','D':'Dodge Monaco','L':'Dodge Dart','P':'Plymouth Gran Fury',
                     'R':'Plymouth Fury','S':'Chrysler Cordoba','V':'Plymouth Valiant','W':'Dodge Coronet',
                     'X':'Dodge Charger SE','Y':'Imperial LeBaron'},
        'price_class': {'L':'Low','M':'Medium','H':'High','P':'Premium','S':'Special','K':'Police','T':'Taxi','G':'New York Taxi'},
        'body_style': {'21':'2 Door coupe','22':'2 Door special coupe','23':'2 Door hardtop','29':'2 Door special coupe',
                       '41':'4 Door sedan','43':'4 Door hardtop','45':'2 Seat wagon','46':'3 Seat wagon'},
        'engine': {'C':'225 1-1BBL 6 Cylinder RG','E':'Special order 6 Cylinder','G':'318 1-2BBL 8 Cylinder LA',
                   'J':'360 1-4BBL 8 Cylinder LA','K':'360 1-2BBL 8 Cylinder LA','L':'360 1-4BBL 8 Cylinder LA HP',
                   'M':'400 1-2BBL 8 Cylinder B','N':'400 1-4BBL 8 Cylinder B','P':'400 1-4BBL 8 Cylinder B HP',
                   'T':'440 1-4BBL 8 Cylinder RB','U':'440 1-4BBL 8 Cylinder RB HP','Z':'Special order 8 Cylinder'},
        'model_year': {'5':'1975'},
        'assembly_plant': {'A':'Lynch Road, MI','B':'Hamtramck, MI','C':'Jefferson, MI','D':'Belvedere, IL',
                           'F':'Newark, DE','G':'St. Louis, MO','R':'Windsor, Canada'}
    },
    '1976': {
        'car_line': {'C':'Chrysler','D':'Dodge Monaco','L':'Dodge Dart','N':'Dodge Aspen','P':'Plymouth Gran Fury',
                     'R':'Plymouth Fury','S':'Chrysler Cordoba','V':'Plymouth Valiant','W':'Dodge Coronet / Charger',
                     'X':'Dodge Charger SE'},
        'price_class': {'L':'Low','M':'Medium','H':'High','P':'Premium','S':'Special','K':'Police'},
        'body_style': {'22':'2 Door special coupe','23':'2 Door hardtop','29':'2 Door special coupe',
                       '41':'4 Door sedan','43':'4 Door hardtop','45':'2 Seat wagon','46':'3 Seat wagon'},
        'engine': {'C':'225 1-1BBL 6 Cylinder RG','E':'Special order 6 Cylinder','G':'318 1-2BBL 8 Cylinder LA',
                   'J':'360 1-4BBL 8 Cylinder LA','K':'360 1-2BBL 8 Cylinder LA','L':'360 1-4BBL 8 Cylinder LA HP',
                   'M':'400 1-2BBL 8 Cylinder B','N':'400 1-4BBL 8 Cylinder B','P':'400 1-4BBL 8 Cylinder B HP',
                   'T':'440 1-4BBL 8 Cylinder RB','U':'440 1-4BBL 8 Cylinder RB HP','Z':'Special order 8 Cylinder'},
        'model_year': {'6':'1976'},
        'assembly_plant': {'A':'Lynch Road, MI','B':'Hamtramck, MI','C':'Jefferson, MI','D':'Belvedere, IL',
                           'F':'Newark, DE','G':'St. Louis, MO','R':'Windsor, Canada'}
    },
    '1977': {
        'car_line': {'C':'Chrysler','D':'Dodge Royal Monaco','F':'Chrysler Le Baron','G':'Dodge Diplomat','H':'Plymouth Volare',
                     'N':'Dodge Aspen','P':'Plymouth Gran Fury','R':'Plymouth Fury','S':'Chrysler Cordoba','W':'Dodge Monaco',
                     'X':'Dodge Charger SE'},
        'price_class': {'L':'Low','M':'Medium','H':'High','P':'Premium','S':'Special','K':'Police'},
        'body_style': {'22':'2 Door special coupe','23':'2 Door hardtop','29':'2 Door special coupe',
                       '41':'4 Door sedan','43':'4 Door hardtop','45':'2 Seat wagon','46':'3 Seat wagon'},
        'engine': {'C':'225 1-1BBL 6 Cylinder RG','D':'225 1-2BBL 6 Cylinder RG','E':'Special order 6 Cylinder',
                   'G':'318 1-2BBL 8 Cylinder LA','J':'360 1-4BBL 8 Cylinder LA','K':'360 1-2BBL 8 Cylinder LA',
                   'L':'360 1-4BBL 8 Cylinder LA HP','N':'400 1-4BBL 8 Cylinder B','P':'400 1-4BBL 8 Cylinder B HP',
                   'T':'440 1-4BBL 8 Cylinder RB','U':'440 1-4BBL 8 Cylinder RB HP','Z':'Special order 8 Cylinder'},
        'model_year': {'7':'1977'},
        'assembly_plant': {'A':'Lynch Road, MI','B':'Hamtramck, MI','C':'Jefferson, MI','D':'Belvedere, IL',
                           'F':'Newark, DE','G':'St. Louis, MO','R':'Windsor, Canada'}
    },
    '1978': {
        'car_line': {'C':'Chrysler Newport / New Yorker','F':'Chrysler Le Baron','G':'Dodge Diplomat','H':'Plymouth Volare',
                     'M':'Plymouth Horizon','N':'Dodge Aspen','R':'Plymouth Fury','S':'Chrysler Cordoba','W':'Dodge Monaco',
                     'X':'Dodge Charger SE / Magnum XE','Z':'Dodge Omni'},
        'price_class': {'L':'Low','M':'Medium','H':'High','P':'Premium','S':'Special'},
        'body_style': {'22':'2 Door special coupe','23':'2 Door hardtop','29':'2 Door special coupe','41':'4 Door sedan',
                       '43':'4 Door hardtop','44':'4 Door hatchback','45':'2 Seat wagon','46':'3 Seat wagon'},
        'engine': {'A':'1.7L 4 Cylinder','C':'225 1-1BBL 6 Cylinder RG','D':'225 1-2BBL 6 Cylinder RG','E':'Special order 6 Cylinder',
                   'G':'318 1-2BBL 8 Cylinder LA','J':'360 1-4BBL 8 Cylinder LA','K':'360 1-2BBL 8 Cylinder LA',
                   'L':'360 1-4BBL 8 Cylinder LA HP','N':'400 1-4BBL 8 Cylinder B','P':'400 1-4BBL 8 Cylinder B HP',
                   'R':'360 Lean Burn 8 Cylinder LA','T':'440 1-4BBL 8 Cylinder RB','U':'440 1-4BBL 8 Cylinder RB HP',
                   'Z':'Special order 8 Cylinder'},
        'model_year': {'8':'1978'},
        'assembly_plant': {'A':'Lynch Road, MI','B':'Hamtramck, MI','C':'Jefferson, MI','D':'Belvedere, IL',
                           'F':'Newark, DE','G':'St. Louis, MO','R':'Windsor, Canada'}
    },
    '1979': {
        'car_line': {'E':'Dodge Saint Regis','F':'Chrysler Le Baron','G':'Dodge Diplomat','H':'Plymouth Volare',
                     'M':'Plymouth Horizon','N':'Dodge Aspen','S':'Chrysler Cordoba','T':'Chrysler Newport / New Yorker',
                     'X':'Dodge Magnum XE','Z':'Dodge Omni'},
        'price_class': {'L':'Low','M':'Medium','H':'High','P':'Premium','S':'Special'},
        'body_style': {'22':'2 Door B-pillar hardtop','24':'2 Door hatchback','29':'2 Door special coupe',
                       '41':'4 Door sedan','42':'4 Door B-pillar hardtop','44':'4 Door hatchback','45':'2 Seat wagon'},
        'engine': {'A':'1.7L 4 Cylinder','C':'225 1-1BBL 6 Cylinder RG','D':'225 1-2BBL 6 Cylinder RG','E':'Special order 6 Cylinder',
                   'G':'318 1-2BBL 8 Cylinder LA','H':'318 1-4BBL 8 Cylinder LA','J':'360 1-4BBL 8 Cylinder LA',
                   'K':'360 1-2BBL 8 Cylinder LA','L':'360 1-4BBL 8 Cylinder LA HP','R':'360 Lean Burn 8 Cylinder LA',
                   'Z':'Special order 8 Cylinder'},
        'model_year': {'9':'1979'},
        'assembly_plant': {'A':'Lynch Road, MI','B':'Hamtramck, MI','C':'Jefferson, MI','D':'Belvedere, IL',
                           'F':'Newark, DE','G':'St. Louis, MO','R':'Windsor, Canada'}
    },
    '1980': {
        'car_line': {'E':'Dodge Saint Regis','F':'Chrysler Le Baron','G':'Dodge Diplomat','H':'Plymouth Volare',
                     'J':'Plymouth Gran Fury','M':'Plymouth Horizon','N':'Dodge Aspen','S':'Chrysler Cordoba',
                     'T':'Chrysler Newport / New Yorker','X':'Dodge Mirada','Z':'Dodge Omni'},
        'price_class': {'E':'Economy','L':'Low','M':'Medium','H':'High','P':'Premium','S':'Special'},
        'body_style': {'22':'2 Door B-pillar hardtop','24':'2 Door hatchback','29':'2 Door special coupe',
                       '41':'4 Door sedan','42':'4 Door B-pillar hardtop','44':'4 Door hatchback','45':'2 Seat wagon'},
        'engine': {'A':'1.7L 4 Cylinder','C':'225 1-1BBL 6 Cylinder RG','D':'225 1-2BBL 6 Cylinder RG','E':'Special order 6 Cylinder',
                   'G':'318 1-2BBL 8 Cylinder LA','H':'318 1-4BBL 8 Cylinder LA','K':'360 1-2BBL 8 Cylinder LA',
                   'L':'360 1-4BBL 8 Cylinder LA HP','T':'318 1-4BBL 8 Cylinder LA Heavy Duty','Z':'Special order 8 Cylinder'},
        'model_year': {'A':'1980'},
        'assembly_plant': {'A':'Lynch Road, MI','D':'Belvedere, IL','F':'Newark, DE','G':'St. Louis, MO','R':'Windsor, Canada'}
    }
})

# ---------------- VIN DATA 1962–1965 ----------------
vin_data.update({
    '1962': {
        'car_line': {'1':'Plymouth Valiant Slant-6','2':'Plymouth Slant-6','3':'Plymouth V8','4':'Dodge Dart Slant-6','5':'Dodge Dart V8','6':'Dodge Custom 880 V8','7':'Dodge Lancer Slant-6','8':'Chrysler V8','9':'Imperial V8'},
        'price_class': {'1':'Valiant 100, Savoy, Dart, 880, Lancer 170, Newport, Custom',
                        '2':'Belvedere, Dart 330, 300, Crown',
                        '3':'Valiant 200, Fury, Dart 440, Lancer 770, New Yorker, LeBaron',
                        '4':'Signet 200, Sport Fury, Polara 500, Lancer GT, 300H',
                        '5':'Valiant 100 Wagon, Savoy Wagon, Dart Wagon, 880 Wagon, Lancer 170 Wagon, Town & Country',
                        '6':'Belvedere Wagon, Dart 330 Wagon',
                        '7':'Valiant 200 Wagon, Fury Wagon, Dart 440 Wagon, Lancer 770 Wagon, New Yorker Town & Country',
                        '8':'Taxi',
                        '9':'Police',
                        '0':'Fleet'},
        'body_style': {},  # Not specified in your data; decoder can leave blank
        'engine': {},      # Not specified for 1962; optional
        'model_year': {'2':'1962'},
        'assembly_plant': {'1':'Lynch Road, MI','2':'Hamtramck, MI','3':'Jefferson, MI','4':'Belvedere, MI','5':'Los Angeles, CA','6':'Newark, DE','7':'Saint Louis, MO'},
        'special_models': {}
    },
    '1963': {
        'car_line': {'1':'Plymouth Valiant Slant-6','2':'Plymouth Slant-6','3':'Plymouth V8','4':'Dodge Slant-6','5':'Dodge 880 V8','6':'Dodge V8','7':'Dodge Dart Slant-6','8':'Chrysler V8','9':'Imperial V8'},
        'price_class': {'1':'Valiant 100, Savoy, 330, Custom 880, Dart 170, Newport, Custom',
                        '2':'Valiant 200, Belvedere, 440, 300, Crown',
                        '3':'Fury, Polara, Dart 270, New Yorker, LeBaron',
                        '4':'Signet 200, Sport Fury, Polara 500, Dart GT, 300J',
                        '5':'Valiant 100 Wagon, Savoy Wagon, 330 Wagon, 880 Wagon, 170 Wagon, Newport Town & Country Wagon',
                        '6':'Valiant 200 Wagon, Belvedere Wagon, 440 Wagon',
                        '7':'Fury Wagon, Polara Wagon, 270 Wagon, New Yorker, Town & Country Wagon',
                        '8':'Taxi',
                        '9':'Police',
                        '0':'Fleet, 880, 300 Pace Setter'},
        'body_style': {},
        'engine': {},
        'model_year': {'3':'1963'},
        'assembly_plant': {'1':'Lynch Road, MI','2':'Hamtramck, MI','3':'Jefferson, MI','4':'Belvedere, MI','5':'Los Angeles, CA','6':'Newark, DE','7':'Saint Louis, MO'},
        'special_models': {}
    },
    '1964': {
        'car_line': {'1':'Plymouth Valiant Slant-6','2':'Plymouth Slant-6','3':'Plymouth V8','4':'Dodge Slant-6','5':'Dodge 880 V8','6':'Dodge V8','7':'Dodge Dart Slant-6','8':'Chrysler V8','9':'Imperial V8','L':'Dodge Dart V8','V':'Plymouth Valiant/Barracuda V8'},
        'price_class': {'1':'Valiant 100, Savoy, 330, 880, Dart 170, Newport, Custom',
                        '2':'Belvedere, 440, 880 Custom, 300, Crown',
                        '3':'Valiant 200, Fury, Polara, Dart 270, New Yorker, LeBaron',
                        '4':'Signet, Sport Fury, Polara 500, Dart GT, 300K, Barracuda',
                        '5':'100 Wagon, Savoy Wagon, 330 Wagon, 170 Wagon, Newport Town & Country',
                        '6':'Belvedere Wagon, 440 Wagon, 880 Custom Wagon',
                        '7':'200 Wagon, Fury, 270 Wagon, New Yorker Town & Country',
                        '8':'Taxi, New Yorker Salon',
                        '9':'Police',
                        '0':'Fleet'},
        'body_style': {},
        'engine': {},
        'model_year': {'4':'1964'},
        'assembly_plant': {'1':'Lynch Road, MI','2':'Hamtramck, MI','3':'Jefferson, MI','4':'Belvedere, MI','5':'Los Angeles, CA','6':'Newark, DE','7':'Saint Louis, MO'},
        'special_models': {}
    },
    '1965': {
        'car_line': {'1':'Plymouth Valiant/Barracuda Slant-6','2':'Dodge Dart Slant-6','3':'Plymouth Belvedere Slant-6','4':'Dodge Coronet Slant-6','C':'Chrysler V8','D':'Dodge Polara, 880, Monaco V-8','L':'Dodge Dart V8','R':'Plymouth Belvedere V8','V':'Plymouth Valiant/Barracuda','W':'Dodge Coronet V8','Y':'Imperial V8'},
        'price_class': {'1':'Valiant 100, Belvedere I, Fury I, Dart 170, Coronet Deluxe, Polara, Custom 880, Newport',
                        '2':'Fury II, Coronet, 300, Crown',
                        '3':'Valiant 200, Belvedere II, Fury III, Dart 270, Coronet 440, Custom 880, New Yorker, LeBaron',
                        '4':'Signet, Satellite, Sport Fury, Dart GT, Coronet 500, Monaco, 300L',
                        '5':'Valiant 100 Wagon, Belvedere Wagon, Fury I Wagon, Dart 170 Wagon, Coronet Deluxe Wagon, Polara Wagon, Newport Town & Country',
                        '6':'Belvedere Wagon, Fury II Wagon',
                        '7':'Valiant 200 Wagon, Belvedere II Wagon, Fury III Wagon, Dart 270 Wagon, Coronet 440 Wagon, Custom 880 Wagon, New Yorker Town & Country',
                        '8':'Taxi, Barracuda',
                        '9':'Police',
                        '0':'Belvedere Superstock, Coronet Superstock'},
        'body_style': {},
        'engine': {},
        'model_year': {'5':'1965'},
        'assembly_plant': {'1':'Lynch Road, MI','2':'Hamtramck, MI','3':'Jefferson, MI','4':'Belvedere, MI','5':'Los Angeles, CA','6':'Newark, DE','7':'Saint Louis, MI','9':'Windsor, Ontario, Canada'},
        'special_models': {}
    }
})

import tkinter as tk
from tkinter import scrolledtext, messagebox, ttk

# ---------------- VIN DECODER FUNCTION ----------------
def decode_vin():
    vin = vin_entry.get().upper().strip()
    if not vin:
        messagebox.showerror("Error", "Please enter a VIN")
        return

    detected_year = year_var.get()  # Use dropdown first
    first_char = vin[0]

    # If no valid year selected, try to auto-detect
    if detected_year not in vin_data:
        detected_year = None
        # Early VINs 1962-1965
        for y in ['1962','1963','1964','1965']:
            if first_char in vin_data[y]['car_line']:
                if len(vin) < 4:
                    messagebox.showerror("Error", "VIN must be at least 4 characters for this year")
                    return
                detected_year = y
                break
        # Standard VINs 1966+
        if not detected_year:
            if len(vin) < 7:
                messagebox.showerror("Error", "VIN must be at least 7 characters for this year")
                return
            year_char = vin[5]
            for y, data in vin_data.items():
                if y not in ['1962','1963','1964','1965']:
                    if year_char in data.get('model_year', {}):
                        detected_year = y
                        break
    if not detected_year:
        messagebox.showerror("Error", "Unable to detect year from VIN")
        return

    # Update dropdown to detected year
    year_var.set(detected_year)
    year_data = vin_data[detected_year]

    # Early VINs 1962-1965
    if detected_year in ['1962','1963','1964','1965']:
        c1, c2, c3, c4 = vin[0], vin[1], vin[2], vin[3]
        car_line = year_data['car_line'].get(c1, f"Unknown ({c1})")
        price_class = year_data['price_class'].get(c2, f"Unknown ({c2})")
        model_year = year_data['model_year'].get(c3, f"Unknown ({c3})")
        assembly = year_data['assembly_plant'].get(c4, f"Unknown ({c4})")

        result = (
            f"Year: {model_year}\n"
            f"Car Line: {car_line}\n"
            f"Price/Model: {price_class}\n"
            f"Assembly: {assembly}"
        )

    # Standard VINs 1966+
    else:
        c1 = vin[0]
        c2 = vin[1]
        c3c4 = vin[2:4]
        c5 = vin[4]
        c6 = vin[5]
        c7 = vin[6]

        car_line = year_data['car_line'].get(c1, f"Unknown ({c1})")
        price_class = year_data['price_class'].get(c2, f"Unknown ({c2})")
        body_style = year_data['body_style'].get(c3c4, f"Unknown ({c3c4})")
        engine = year_data['engine'].get(c5, f"Unknown ({c5})")
        model_year = year_data['model_year'].get(c6, f"Unknown ({c6})")
        assembly = year_data['assembly_plant'].get(c7, f"Unknown ({c7})")

        special_model = None
        sm = year_data.get('special_models', {})
        if c1 in sm and c2 in sm[c1] and c3c4 in sm[c1][c2]:
            special_model = sm[c1][c2][c3c4]

        result = (
            f"Year: {model_year}\n"
            f"Car Line: {car_line}\n"
            f"Price Class: {price_class}\n"
            f"Body Style: {body_style}\n"
            f"Engine: {engine}\n"
            f"Assembly: {assembly}"
        )
        if special_model:
            result += f"\nSpecial Model: {special_model}"

    # Display results
    result_text.config(state='normal')
    result_text.delete(1.0, tk.END)
    result_text.insert(tk.END, result)
    result_text.config(state='disabled')

# ---------------- TKINTER GUI ----------------
import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext

root = tk.Tk()
root.title("VIN Decoder 1962-1980")
root.geometry("600x500")

# Year selection
year_var = tk.StringVar()
years = sorted(vin_data.keys())
ttk.Label(root, text="Select Year:").pack(pady=5)
year_dropdown = ttk.Combobox(root, textvariable=year_var, values=years, state="readonly")
year_dropdown.pack(pady=5)
year_dropdown.current(0)

# VIN entry
tk.Label(root, text="Enter VIN:").pack(pady=5)
vin_entry = tk.Entry(root, width=20, font=('Arial', 14))
vin_entry.pack(pady=5)

# Decode button
decode_btn = tk.Button(root, text="Decode VIN", command=lambda: decode_vin())
decode_btn.pack(pady=10)

# Result display
result_text = scrolledtext.ScrolledText(root, width=70, height=20, state='disabled', font=('Courier', 10))
result_text.pack(pady=10)

root.mainloop()
