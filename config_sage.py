"""
Configuration pour le générateur de bulletins de paie Sage
"""

CONFIG = {
    'entreprise_nom': "LA KAZA A SERVICES 976",
    'entreprise_adresse': "RUE DE LA MAIRie Annexe Mangajou\nSADA\n97640    SADA",
    'entreprise_siret': "903332674 00014",
    'entreprise_ape': "8810A",
    'entreprise_conv_coll': "SERVICE",
    'cotisations': {
        'maladie_maternite': {'sal': 0.75, 'pat': 5.10},
        'vieillesse': {'sal': 5.43, 'pat': 9.90},
        'maladie_maternite_contribution': {'sal': 4.12, 'pat': 0.00},
        'allocations_familiales': {'sal': 0.00, 'pat': 5.40},
        'accident_travail': {'sal': 0.00, 'pat': 2.05},
        'versement_mobilite_cadema': {'sal': 0.00, 'pat': 1.50},
        'versement_mobilite_hors_cadema': {'sal': 0.00, 'pat': 0.60},
        'contribution_patronale_dso': {'sal': 0.00, 'pat': 0.016},
        'chomage': {'sal': 0.00, 'pat': 2.80},
        'ags': {'sal': 0.00, 'pat': 0.25},
        'fnal': {'sal': 0.00, 'pat': 0.10},
        'formation_pro': {'sal': 0.00, 'pat': 1.00},
        'taxe_apprentissage_principale': {'sal': 0.00, 'pat': 0.59},
        'taxe_apprentissage_solde': {'sal': 0.00, 'pat': 0.09},
    }
}
