"""
Rosalind: SUBS - Finding a Motif in DNA
Time  Complexity: O(n·m)
Space Complexity: O(n)
"""
from pathlib import Path

def find_motif(data: str) -> str:
    result = []
    s , t = data.splitlines()
    for i in range(len(s)-len(t)+1):
        window = s[i:i+len(t)]
        if window == t:
            result.append(i+1)
    result = " ".join([str(n) for n in result])
    return result

if __name__ == "__main__":
    sample = """GATATATGCATATACTT
ATAT"""
    print(find_motif(sample))

    path = Path(__file__).parent/"data"/"rosalind_subs.txt"
    if path.exists():
        print(find_motif(path.read_text().strip()))