
n=int(input())
for i in range(n):
    line=str(input())
    if line == "/":
        print(top_lim)
    elif isinstance(line, int):
        print(line)
    while (line % 10) != 0:
        line+=1
    top_lim=line