#questao35
N = int(input())
for _ in range(N):
    X = int(input())
    if X == 0:
        print("NULL")
    else: 
        parity = "EVEN" if X % 2 == 0 else "ODD"
        sign = "POSITIVE" if X > 0 else "NEGATIVE"
        print(f"{parity} {sign}")