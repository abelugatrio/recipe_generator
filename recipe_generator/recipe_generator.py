import pandas as pd
import itertools

df = pd.read_csv('TasteTrios - Sheet1.csv')

compatibility_scores = {}

score_map = {
    'Highly Compatible': 3,
    'Moderately Compatible': 2,
    'Compatible': 1,
}

for i, row in df.iterrows():
    main_ing = row['1'].lower().strip()
    sub_ing_1 = row['2'].lower().strip()
    sub_ing_2 = row['3'].lower().strip()
    score = score_map.get(row['Compatibility Level'], 0)

    pairs = [
        (main_ing, sub_ing_1),(main_ing, sub_ing_2),(sub_ing_1, sub_ing_2 )
    ]

    for ing_a, ing_b in pairs:
        key = tuple(sorted([ing_a, ing_b]))
        compatibility_scores[key] = compatibility_scores.get(key, 0) + score
    

def generate_recipe(available_ingredients, base):
    available_ingredients = [ing.lower() for ing in available_ingredients]
    base = base.lower()
    
    other_ingredients = [ing for ing in available_ingredients if ing != base]
    possible_pairs = list(itertools.combinations(other_ingredients, 2))

    best_pair = None
    best_score = -1

    for ing1, ing2 in possible_pairs:
        score = 0
        score += compatibility_scores.get(tuple(sorted([base, ing1])), 0)
        score += compatibility_scores.get(tuple(sorted([base, ing2])), 0)
        score += compatibility_scores.get(tuple(sorted([ing1, ing2])), 0)

        if score > best_score: 
            best_score = score
            best_pair = (ing1, ing2)

    if best_pair:
        return {
            'base': base,
            'ingredient_1': best_pair[0],
            'ingredient_2': best_pair[1],
            'compatibility_score': best_score
        }
    else:
        return {
            'message': f"compatibility score is too low to add to '{base}'."
        }
if __name__ == "__main__":
    my_ingredients = ['chicken', 'rice', 'broccoli', 'garlic']
    suggestion = generate_recipe(my_ingredients, 'rice')

    print("With a rice base, you can make:")
    if 'message' in suggestion:
        print(suggestion['message'])
    else:
        print(f"- base: {suggestion['base']}")
        print(f"- with: {suggestion['ingredient_1']} and {suggestion['ingredient_2']}")
        print(f"- compatibility score: {suggestion['compatibility_score']}")
        