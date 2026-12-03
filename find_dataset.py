import urllib.request
import re

urls = [
    'https://raw.githubusercontent.com/V-GowriShankar/Heart-Disease-Prediction/main/heart.csv',
    'https://raw.githubusercontent.com/Shreyas-B-S/Heart-Disease-Prediction/main/heart.csv',
    'https://raw.githubusercontent.com/Sarang777/Heart-Disease-Prediction/main/heart.csv',
    'https://raw.githubusercontent.com/Divya-04/Heart-Disease-Prediction/main/heart.csv',
    'https://raw.githubusercontent.com/Anand-G/Heart-Disease-Prediction/main/heart.csv',
    'https://raw.githubusercontent.com/karthik-18/Heart-Disease-Prediction/main/heart.csv',
    'https://raw.githubusercontent.com/Pranav-07/Heart-Disease-Prediction/main/heart.csv',
    'https://raw.githubusercontent.com/harsh-07/Heart-Disease-Prediction/main/heart.csv',
    'https://raw.githubusercontent.com/Deepak-123/Heart-Disease-Prediction/main/heart.csv',
    'https://raw.githubusercontent.com/datasets/heart-disease/master/data/heart.csv',
    'https://raw.githubusercontent.com/Javaria03/Heart-Disease-Prediction/main/heart.csv',
    'https://raw.githubusercontent.com/aditya-27/Heart-Disease-Prediction/main/heart.csv',
    'https://raw.githubusercontent.com/laxmimerit/heart-disease-dataset/master/heart.csv',
    'https://raw.githubusercontent.com/tanishq-18/Heart-Disease-Prediction/main/heart.csv',
    'https://raw.githubusercontent.com/Mr-V-S/Heart-Disease-Prediction/main/heart.csv',
    'https://raw.githubusercontent.com/shreyas2407/Heart-Disease-Prediction/master/heart.csv',
    'https://raw.githubusercontent.com/CodeWithHarry/Heart-Disease-Prediction/main/heart.csv',
    'https://raw.githubusercontent.com/siddhardhan/Heart-Disease-Prediction/main/heart_data.csv',
    'https://raw.githubusercontent.com/siddhardhan/Heart-Disease-Prediction/main/heart.csv',
    'https://raw.githubusercontent.com/vedant-10/Heart-Disease-Prediction/main/heart.csv',
    'https://raw.githubusercontent.com/subhash-12/Heart-Disease-Prediction/main/heart.csv'
]

found = False
for u in urls:
    try:
        req = urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0'})
        res = urllib.request.urlopen(req)
        data = res.read().decode('utf-8')
        lines = [l for l in data.strip().split('\n') if l]
        print(f"{u} -> Rows: {len(lines)-1}")
        if len(lines)-1 == 1025 or len(lines)-1 == 1024:
            with open('heart.csv', 'w', encoding='utf-8') as f:
                f.write(data)
            print("SUCCESS! Saved heart.csv with 1025 rows!")
            found = True
            break
    except Exception as e:
        pass

if not found:
    print("Trying search engine queries...")
    try:
        ddg_url = 'https://html.duckduckgo.com/html/?q=site:github.com+%221025%22+%22heart.csv%22+%22trestbps%22'
        req = urllib.request.Request(ddg_url, headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'})
        html = urllib.request.urlopen(req).read().decode('utf-8')
        matches = re.findall(r'github\.com/([a-zA-Z0-9_-]+)/([a-zA-Z0-9_-]+)', html)
        for user, repo in matches:
            for branch in ['main', 'master']:
                for fn in ['heart.csv', 'heart_disease.csv', 'Heart.csv']:
                    u = f"https://raw.githubusercontent.com/{user}/{repo}/{branch}/{fn}"
                    try:
                        res = urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0'}))
                        data = res.read().decode('utf-8')
                        lines = [l for l in data.strip().split('\n') if l]
                        print(f"Found {u} -> Rows: {len(lines)-1}")
                        if len(lines)-1 in [1025, 1024]:
                            with open('heart.csv', 'w', encoding='utf-8') as f:
                                f.write(data)
                            print("SUCCESS! Saved heart.csv!")
                            found = True
                            break
                    except Exception:
                        pass
                if found: break
            if found: break
    except Exception as e:
        print("Search engine error:", e)
