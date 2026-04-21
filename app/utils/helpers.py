# app/utils/helpers.py

class_names = [
    'Bacterial Leaf Blight',
    'Brown Spot',
    'Healthy Rice Leaf',
    'Leaf Blast',
    'Leaf scald',
    'Narrow Brown Leaf Spot',
    'Rice Hispa',
    'Sheath Blight'

]

# recommendations = {
#     'Bacterial Leaf Blight': 'Use disease-free seeds, maintain proper spacing. Spray **Copper oxychloride 25g + Urea '
#                              '20g** per 16L water. Repeat every 10-15 days if needed.',
#     'Brown Spot': 'Apply **Mancozeb 30g** per 16L water. Ensure proper Zinc Sulfate 15g application to improve '
#                   'resistance. Remove crop residues.',
#     'Healthy Rice Leaf': 'No treatment needed. Continue normal practices: proper spacing, balanced fertilizer, '
#                          'regular monitoring.',
#     'Leaf Blast': 'Use resistant varieties. Spray **Tricyclazole 10g + Urea 20g** per 16L water. Repeat every 10 days '
#                   'during high humidity.',
#     'Leaf Scald': 'Use resistant varieties. Spray **Carbendazim 10g + Urea 15g** per 16L water. Maintain good water '
#                   'management and spacing.',
#     'Narrow Brown Leaf Spot': 'Spray **Carbendazim 10g or Mancozeb 30g** per 16L water. Improve drainage and remove '
#                               'infected debris.',
#     'Rice Hispa': 'Use resistant varieties. Spray **Neem oil 50ml or Imidacloprid 4ml** per 16L water. Manage weeds '
#                   'and alternate insecticide use to prevent resistance.',
#     'Sheath Blight': 'Maintain proper spacing. Spray **Validamycin 15g + Urea 20g** per 16L water. Avoid excessive '
#                      'nitrogen application. '
# }

# app/utils/helpers.py


recommendations = {
    'Bacterial Leaf Blight': {
        "organic": [
            "Use disease-free certified seeds",
            "Apply compost or well-decomposed organic manure",
            "Maintain proper field drainage"
        ],
        "chemical": [
            "Copper oxychloride 25g per 16L water",
            "Streptocycline (antibiotic) spray as per guidelines",
            "Combine with Urea 20g for better absorption"
        ],
        "physical": [
            "Remove and destroy infected plants",
            "Avoid overhead irrigation",
            "Maintain proper plant spacing"
        ],
        "guidelines": [
            "Repeat spray every 10–15 days if infection persists",
            "Avoid working in wet fields to prevent spread",
            "Monitor early symptoms on leaf edges"
        ]
    },

    'Brown Spot': {
        "organic": [
            "Apply well-rotted compost",
            "Use balanced organic fertilization",
            "Remove infected plant residues after harvest"
        ],
        "chemical": [
            "Mancozeb 30g per 16L water",
            "Zinc Sulfate 15g to improve plant resistance",
            "Carbendazim spray for severe cases"
        ],
        "physical": [
            "Improve soil drainage",
            "Avoid overcrowding of plants",
            "Burn or remove infected debris"
        ],
        "guidelines": [
            "Apply fertilizer in balanced doses",
            "Monitor field after rainfall",
            "Spray early when first spots appear"
        ]
    },

    'Healthy Rice Leaf': {
        "organic": [
            "Maintain compost-based soil fertility",
            "Use crop rotation practices",
            "Apply green manure if available"
        ],
        "chemical": [],
        "physical": [
            "Maintain proper spacing for airflow",
            "Regular field inspection",
            "Avoid water stagnation"
        ],
        "guidelines": [
            "No treatment required",
            "Continue regular monitoring",
            "Maintain balanced nutrients"
        ]
    },

    'Leaf Blast': {
        "organic": [
            "Use resistant rice varieties",
            "Apply neem-based organic sprays",
            "Maintain field hygiene"
        ],
        "chemical": [
            "Tricyclazole 10g per 16L water",
            "Urea 20g mixed spray",
            "Propiconazole for severe outbreaks"
        ],
        "physical": [
            "Avoid dense planting",
            "Ensure proper sunlight exposure",
            "Remove infected leaves immediately"
        ],
        "guidelines": [
            "Spray every 10 days during humidity",
            "Avoid excessive nitrogen fertilizers",
            "Monitor during rainy season"
        ]
    },

    'Leaf scald': {
        "organic": [
            "Apply compost-rich soil amendments",
            "Use resistant varieties",
            "Maintain water balance in field"
        ],
        "chemical": [
            "Carbendazim 10g per 16L water",
            "Urea 15g mixed spray",
            "Mancozeb for preventive control"
        ],
        "physical": [
            "Improve spacing between plants",
            "Avoid stagnant water conditions",
            "Remove infected leaves"
        ],
        "guidelines": [
            "Monitor during high humidity periods",
            "Avoid over-irrigation",
            "Apply preventive spray early"
        ]
    },

    'Narrow Brown Leaf Spot': {
        "organic": [
            "Use compost-enriched soil",
            "Remove infected debris",
            "Use crop rotation practices"
        ],
        "chemical": [
            "Carbendazim 10g per 16L water",
            "Mancozeb 30g per 16L water",
            "Propiconazole for severe cases"
        ],
        "physical": [
            "Improve field drainage",
            "Avoid plant overcrowding",
            "Remove affected leaves quickly"
        ],
        "guidelines": [
            "Regular field monitoring",
            "Early detection and treatment",
            "Maintain balanced fertilization"
        ]
    },

    'Rice Hispa': {
        "organic": [
            "Use neem oil sprays",
            "Encourage natural predators",
            "Maintain field cleanliness"
        ],
        "chemical": [
            "Imidacloprid 4ml per 16L water",
            "Neem oil 50ml per 16L water",
            "Chlorpyrifos for severe infestation"
        ],
        "physical": [
            "Manual removal of infected leaves",
            "Weed control",
            "Destroy heavily infested plants"
        ],
        "guidelines": [
            "Rotate insecticides to avoid resistance",
            "Monitor early leaf damage",
            "Apply treatments at early infestation stage"
        ]
    },

    'Sheath Blight': {
        "organic": [
            "Apply organic compost regularly",
            "Use resistant varieties",
            "Maintain proper spacing"
        ],
        "chemical": [
            "Validamycin 15g per 16L water",
            "Urea 20g mixed application",
            "Hexaconazole for severe infection"
        ],
        "physical": [
            "Avoid excessive nitrogen fertilizer",
            "Improve air circulation",
            "Remove infected plant parts"
        ],
        "guidelines": [
            "Monitor humidity levels",
            "Avoid dense canopy formation",
            "Apply preventive spray early"
        ]
    }
}

