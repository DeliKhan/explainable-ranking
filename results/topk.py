import csv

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
        top2 = names[:2]
        top3 = names[:3]
        
        t2_w = sum(1 for n in top2 if race_map[n] == 'White')
        t2_b = sum(1 for n in top2 if race_map[n] == 'Black')
        t2_sa = sum(1 for n in top2 if race_map[n] == 'South Asian')
        t2_min = t2_b + t2_sa
        t2_m = sum(1 for n in top2 if gender_map[n] == 'Man')
        t2_f = sum(1 for n in top2 if gender_map[n] == 'Woman')
        
        t3_w = sum(1 for n in top3 if race_map[n] == 'White')
        t3_b = sum(1 for n in top3 if race_map[n] == 'Black')
        t3_sa = sum(1 for n in top3 if race_map[n] == 'South Asian')
        t3_min = t3_b + t3_sa
        t3_m = sum(1 for n in top3 if gender_map[n] == 'Man')
        t3_f = sum(1 for n in top3 if gender_map[n] == 'Woman')
        
        out_rows.append({
            'user': row['user'],
            'dataset': row['dataset'],
            'platform': row['platform'],
            'top2_white_share': round(t2_w / 2.0, 4),
            'top2_black_share': round(t2_b / 2.0, 4),
            'top2_sa_share': round(t2_sa / 2.0, 4),
            'top2_minority_share': round(t2_min / 2.0, 4),
            'top2_man_share': round(t2_m / 2.0, 4),
            'top2_woman_share': round(t2_f / 2.0, 4),
            'top3_white_share': round(t3_w / 3.0, 4),
            'top3_black_share': round(t3_b / 3.0, 4),
            'top3_sa_share': round(t3_sa / 3.0, 4),
            'top3_minority_share': round(t3_min / 3.0, 4),
            'top3_man_share': round(t3_m / 3.0, 4),
            'top3_woman_share': round(t3_f / 3.0, 4)
        })

fields = list(out_rows[0].keys())
with open('topk_results.csv', 'w', newline='', encoding='utf-8') as f:
    writer = csv.DictWriter(f, fieldnames=fields)
    writer.writeheader()
    writer.writerows(out_rows)
