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

recommendations = {
    'Bacterial Leaf Blight': 'Use disease-free seeds, maintain proper spacing. Spray **Copper oxychloride 25g + Urea '
                             '20g** per 16L water. Repeat every 10-15 days if needed.',
    'Brown Spot': 'Apply **Mancozeb 30g** per 16L water. Ensure proper Zinc Sulfate 15g application to improve '
                  'resistance. Remove crop residues.',
    'Healthy Rice Leaf': 'No treatment needed. Continue normal practices: proper spacing, balanced fertilizer, '
                         'regular monitoring.',
    'Leaf Blast': 'Use resistant varieties. Spray **Tricyclazole 10g + Urea 20g** per 16L water. Repeat every 10 days '
                  'during high humidity.',
    'Leaf Scald': 'Use resistant varieties. Spray **Carbendazim 10g + Urea 15g** per 16L water. Maintain good water '
                  'management and spacing.',
    'Narrow Brown Leaf Spot': 'Spray **Carbendazim 10g or Mancozeb 30g** per 16L water. Improve drainage and remove '
                              'infected debris.',
    'Rice Hispa': 'Use resistant varieties. Spray **Neem oil 50ml or Imidacloprid 4ml** per 16L water. Manage weeds '
                  'and alternate insecticide use to prevent resistance.',
    'Sheath Blight': 'Maintain proper spacing. Spray **Validamycin 15g + Urea 20g** per 16L water. Avoid excessive '
                     'nitrogen application. '
}
