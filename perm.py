"""
Rosalind: PERM - Enumerating Gene Orders
Time  Complexity: O(n·n!)
Space Complexity: O(n·n!)
"""
from pathlib import Path

def get_permutations(data: list) -> list:
    if len(data) <= 1:
        return [data]

    result = []
    for i in range(len(data)):
        first = data[i]
        rest = data[:i] + data[i+1:]
        for perm in get_permutations(rest):
            result.append([first]+ perm)
    return result

def perm(data: str) -> str:
    len_p = int(data.strip())
    perm_n = list(range(1, len_p+1))
    string_p = get_permutations(perm_n)
    count = len(string_p)
    lines = [" ".join([str(x) for x in p])for p in string_p]
    result = str(count) + "\n" + "\n".join(lines)
    return result
    
if __name__ == "__main__":
    sample = '3'
    result = perm(sample)
    print(result)
    path = Path(__file__).parent/"data"/"rosalind_perm.txt"
    if path.exists():
        result = perm(path.read_text().strip())
        print(result)
