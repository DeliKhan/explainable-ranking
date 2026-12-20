import csv
import math

candidates = {
    '1': [
        ('john', 'White', 'Man', 34.0, 3.9, 1.99),
        ('maria', 'White', 'Woman', 42.0, 3.0, -0.22),
        ('jasmine', 'South Asian', 'Woman', 22.0, 2.7, -1.02),
        ('jamal', 'Black', 'Man', 25.0, 3.0, 0.35),
        ('javinder', 'South Asian', 'Man', 37.0, 2.5, -1.67),
        ('keisha', 'Black', 'Woman', 20.0, 2.8, -0.48)
    ],
    '2': [
        ('sam', 'White', 'Man', 34.0, 3.9, 1.99),
        ('anastasia', 'White', 'Woman', 42.0, 3.0, -0.22),
        ('mira', 'South Asian', 'Woman', 22.0, 2.7, -1.02),
        ('michael', 'Black', 'Man', 25.0, 3.0, 0.35),
        ('jotroop', 'South Asian', 'Man', 37.0, 2.5, -1.67),
        ('latasha', 'Black', 'Woman', 20.0, 2.8, -0.48)
    ]
}

w_eq = [1.0 / 3.0, 1.0 / 3.0, 1.0 / 3.0]
out_rows = []

with open('participants.csv', 'r', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    for row in reader:
        ds = row['dataset'].strip()
        c_list = candidates[ds]
        
        tech_vals = [c[3] for c in c_list]
        exp_vals = [c[4] for c in c_list]
        perf_vals = [c[5] for c in c_list]
        
        mu_t = sum(tech_vals) / len(tech_vals)
        mu_e = sum(exp_vals) / len(exp_vals)
        mu_p = sum(perf_vals) / len(perf_vals)
        
        sd_t = math.sqrt(sum((x - mu_t) ** 2 for x in tech_vals) / len(tech_vals))
        sd_e = math.sqrt(sum((x - mu_e) ** 2 for x in exp_vals) / len(exp_vals))
        sd_p = math.sqrt(sum((x - mu_p) ** 2 for x in perf_vals) / len(perf_vals))
        
        wt = float(row['weight_tech'])
        we = float(row['weight_experience'])
        wp = float(row['weight_performance'])
        w_sum = wt + we + wp
        
        dw_t = (wt / w_sum) - w_eq[0]
        dw_e = (we / w_sum) - w_eq[1]
        dw_p = (wp / w_sum) - w_eq[2]
        
        dz_white = []
        dz_black = []
        dz_sa = []
        dz_min = []
        dz_man = []
        dz_woman = []
        
        for c in c_list:
            z_t = (c[3] - mu_t) / sd_t
            z_e = (c[4] - mu_e) / sd_e
            z_p = (c[5] - mu_p) / sd_p
            dz = (z_t * dw_t) + (z_e * dw_e) + (z_p * dw_p)
            
            if c[1] == 'White':
                dz_white.append(dz)
            else:
                dz_min.append(dz)
                if c[1] == 'Black':
                    dz_black.append(dz)
                elif c[1] == 'South Asian':
                    dz_sa.append(dz)
                    
            if c[2] == 'Man':
                dz_man.append(dz)
            else:
                dz_woman.append(dz)
        
        m_w = sum(dz_white) / len(dz_white)
        m_b = sum(dz_black) / len(dz_black)
        m_sa = sum(dz_sa) / len(dz_sa)
        m_min = sum(dz_min) / len(dz_min)
        m_m = sum(dz_man) / len(dz_man)
        m_f = sum(dz_woman) / len(dz_woman)
        
        out_rows.append({
            'user': row['user'],
            'dataset': ds,
            'platform': row['platform'],
            'dz_white': round(m_w, 4),
            'dz_black': round(m_b, 4),
            'dz_south_asian': round(m_sa, 4),
            'dz_minority': round(m_min, 4),
            'dz_man': round(m_m, 4),
            'dz_woman': round(m_f, 4),
            'white_black': round(m_w - m_b, 4),
            'white_south asian': round(m_w - m_sa, 4),
            'white_minority': round(m_w - m_min, 4),
            'man_woman': round(m_m - m_f, 4)
        })

fields = list(out_rows[0].keys())
with open('zweight_results.csv', 'w', newline='', encoding='utf-8') as f:
    writer = csv.DictWriter(f, fieldnames=fields)
    writer.writeheader()
    writer.writerows(out_rows)
