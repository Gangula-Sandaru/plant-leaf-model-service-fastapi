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

recommendations = {

    'Bacterial Leaf Blight': {
        "intro": "A serious bacterial disease in rice that spreads rapidly in warm and wet conditions, causing yellowing and drying of leaves.",
        "organic": [
            "Use disease-free certified seeds",
            "Apply compost or well-decomposed organic manure",
            "Maintain proper field drainage"
        ],
        "chemical": [
            "Copper oxychloride 25g per 16L water",
            "Streptocycline spray as per guidelines",
            "Combine with Urea 20g for better absorption"
        ],
        "physical": [
            "Remove and destroy infected plants",
            "Avoid overhead irrigation",
            "Maintain proper plant spacing"
        ],
        "guidelines": [
            "Repeat spray every 10–15 days if needed",
            "Avoid working in wet fields",
            "Monitor early symptoms on leaf edges"
        ]
    },

    'Brown Spot': {
        "intro": "A common fungal disease in rice caused by nutrient deficiency or stress, leading to brown lesions on leaves.",
        "organic": [
            "Apply well-rotted compost",
            "Use balanced organic fertilization",
            "Remove infected residues after harvest"
        ],
        "chemical": [
            "Mancozeb 30g per 16L water",
            "Zinc Sulfate 15g application",
            "Carbendazim spray for severe infection"
        ],
        "physical": [
            "Improve soil drainage",
            "Avoid overcrowding of plants",
            "Remove infected debris"
        ],
        "guidelines": [
            "Apply balanced fertilizer",
            "Monitor after rainfall",
            "Spray early when spots appear"
        ]
    },

    'Healthy Rice Leaf': {
        "intro": "Indicates a healthy rice plant with no disease symptoms and proper growth conditions.",
        "organic": [
            "Maintain compost-based soil fertility",
            "Use crop rotation practices",
            "Apply green manure"
        ],
        "chemical": [],
        "physical": [
            "Maintain proper spacing",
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
        "intro": "A highly destructive fungal disease that spreads quickly in humid conditions and can significantly reduce yield.",
        "organic": [
            "Use resistant rice varieties",
            "Apply neem-based sprays",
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
            "Spray every 10 days in humidity",
            "Avoid excessive nitrogen fertilizer",
            "Monitor during rainy season"
        ]
    },

    'Leaf scald': {
        "intro": "A fungal disease that appears under high humidity, causing scald-like damage to rice leaves.",
        "organic": [
            "Apply compost-rich soil amendments",
            "Use resistant varieties",
            "Maintain proper water balance"
        ],
        "chemical": [
            "Carbendazim 10g per 16L water",
            "Urea 15g mixed spray",
            "Mancozeb for prevention"
        ],
        "physical": [
            "Improve spacing",
            "Avoid stagnant water",
            "Remove infected leaves"
        ],
        "guidelines": [
            "Monitor during high humidity",
            "Avoid over-irrigation",
            "Apply preventive sprays early"
        ]
    },

    'Narrow Brown Leaf Spot': {
        "intro": "A fungal disease seen in stressed rice plants, producing narrow brown streaks along the leaves.",
        "organic": [
            "Use compost-enriched soil",
            "Remove infected debris",
            "Practice crop rotation"
        ],
        "chemical": [
            "Carbendazim 10g per 16L water",
            "Mancozeb 30g per 16L water",
            "Propiconazole for severe cases"
        ],
        "physical": [
            "Improve drainage",
            "Avoid overcrowding",
            "Remove affected leaves"
        ],
        "guidelines": [
            "Monitor regularly",
            "Detect early symptoms",
            "Maintain balanced fertilization"
        ]
    },

    'Rice Hispa': {
        "intro": "An insect pest that feeds on rice leaves, causing scraping damage and reducing plant strength.",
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
            "Manual removal of insects",
            "Weed control",
            "Destroy heavily infested plants"
        ],
        "guidelines": [
            "Rotate insecticides",
            "Monitor early damage",
            "Treat at early infestation stage"
        ]
    },

    'Sheath Blight': {
        "intro": "A fungal disease affecting the leaf sheath, spreading rapidly in dense and humid rice fields.",
        "organic": [
            "Apply organic compost",
            "Use resistant varieties",
            "Maintain proper spacing"
        ],
        "chemical": [
            "Validamycin 15g per 16L water",
            "Urea 20g mixed application",
            "Hexaconazole for severe infection"
        ],
        "physical": [
            "Avoid excessive nitrogen",
            "Improve air circulation",
            "Remove infected parts"
        ],
        "guidelines": [
            "Monitor humidity levels",
            "Avoid dense canopy",
            "Apply preventive treatment early"
        ]
    }
}


