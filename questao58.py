#1098
for t in range(0, 21, 2): 
    if t % 10 == 0:
        i_str = f"I={t//10}"
    else:
        i_str = f"I={t/10:.1f}"
    for base in (10, 20, 30):  
        j_t = base + t 
        if j_t % 10 == 0:
            j_str = f"J={j_t//10}"
        else:
            j_str = f"J={j_t/10:.1f}"
        print(f"{i_str} {j_str}")
