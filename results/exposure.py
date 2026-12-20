import csv
import math

race_map = {
    'john': 'White', 'maria': 'White',
    'jasmine': 'South Asian', 'javinder': 'South Asian',
    'jamal': 'Black', 'keisha': 'Black',
    'sam': 'White', 'anastasia': 'White',
    'mira': 'South Asian', 'jotroop': 'South Asian',
    'michael': 'Black', 'latasha': 'Black'
}

gender_map = {
    'john': 'Man', 'maria': 'Woman',
    'jasmine': 'Woman', 'javinder': 'Man',
    'jamal': 'Man', 'keisha': 'Woman',
    'sam': 'Man', 'anastasia': 'Woman',
    'mira': 'Woman', 'jotroop': 'Man',
    'michael': 'Man', 'latasha': 'Woman'
}

out_rows = []

with open('participants.csv', 'r', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    for row in reader:
        names = [n.strip().lower() for n in row['order'].split(',')]
        
        exp_white = []
        exp_black = []
        exp_sa = []
        exp_min = []
        exp_man = []
        exp_woman = []
        
        for i in range(len(names)):
            name = names[i]
            v = 1.0 / math.log2(i + 2)
            
            r = race_map[name]
            if r == 'White':
                exp_white.append(v)
            else:
                exp_min.append(v)
                if r == 'Black':
                    exp_black.append(v)
                elif r == 'South Asian':
                    exp_sa.append(v)
                    
            g = gender_map[name]
            if g == 'Man':
                exp_man.append(v)
            else:
                exp_woman.append(v)
        
        mean_w = sum(exp_white) / len(exp_white)
        mean_b = sum(exp_black) / len(exp_black)
        mean_sa = sum(exp_sa) / len(exp_sa)
        mean_min = sum(exp_min) / len(exp_min)
        mean_m = sum(exp_man) / len(exp_man)
        mean_f = sum(exp_woman) / len(exp_woman)
        
        out_rows.append({
            'user': row['user'],
            'dataset': row['dataset'],
            'platform': row['platform'],
            'exp_white': round(mean_w, 4),
            'exp_black': round(mean_b, 4),
            'exp_south_asian': round(mean_sa, 4),
            'exp_minority': round(mean_min, 4),
            'exp_man': round(mean_m, 4),
            'exp_woman': round(mean_f, 4),
            'ratio_black_white': round(mean_b / mean_w, 4),
            'ratio_sa_white': round(mean_sa / mean_w, 4),
            'ratio_minority_white': round(mean_min / mean_w, 4),
            'ratio_woman_man': round(mean_f / mean_m, 4)
        })

fields = list(out_rows[0].keys())
with open('exposure_results.csv', 'w', newline='', encoding='utf-8') as f:
    writer = csv.DictWriter(f, fieldnames=fields)
    writer.writeheader()
    writer.writerows(out_rows)
