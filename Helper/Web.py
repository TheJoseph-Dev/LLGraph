import requests
LANGS = ["Arabic", "Chinese_(Mandarin)", "Dutch", "English", "Finnish", "French", "German", "Greek_(modern)", "Hebrew", "Italian", "Japanese", "Korean", "Norwegian(bokmal)", "Polish", "Portuguese", "Russian", "Spanish", "Swedish", "Thai", "Vietnamese"]
MAXN = len(LANGS)

def print_c_mtx(matrix):
    print("{")
    for row in matrix:
        print("  { " + ", ".join(map(str, row)) + " },")
    print("};")

def fetchWeights() -> list[list[int]]:
    weights = [[1000] * MAXN for _ in range(MAXN)]
    for i in range(MAXN):
        for j in range(i+1, MAXN):
            print(LANGS[i], LANGS[j])
            URL = "http://elinguistics.net/Compare_Languages.aspx?Language1=" + LANGS[i] + "&Language2=" + LANGS[j] + "&Order=Calc"
            res = requests.get(URL)
            if res.status_code == 200:
                content = res.content.decode("utf-8")
                idx = content.find("is:")+33
                value = content[idx:idx+4].replace(",", ".")
                value = value[:-1] if value.endswith('<') else value
                w = float(value)*10
                weights[i][j] = weights[j][i] = 1000-int(w) 
                print(int(w))
            else: print("FUDEU")
    return weights

weights = fetchWeights()
print(weights)
print_c_mtx(weights)