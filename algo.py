# Banker's Algorithm

n = int(input("Enter number of processes: "))
m = int(input("Enter number of resources: "))

alloc = []
print("Enter Allocation Matrix:")
for i in range(n):
    alloc.append(list(map(int, input().split())))

maxm = []
print("Enter Max Matrix:")
for i in range(n):
    maxm.append(list(map(int, input().split())))

avail = list(map(int, input("Enter Available Resources: ").split()))

# Calculate Need matrix
need = [[0]*m for _ in range(n)]
for i in range(n):
    for j in range(m):
        need[i][j] = maxm[i][j] - alloc[i][j]

finish = [False]*n
safe_seq = []
work = avail.copy()

while len(safe_seq) < n:
    found = False
    for i in range(n):
        if not finish[i]:
            if all(need[i][j] <= work[j] for j in range(m)):
                for j in range(m):
                    work[j] += alloc[i][j]
                safe_seq.append(i)
                finish[i] = True
                found = True

    if not found:
        break

if len(safe_seq) == n:
    print("System is in SAFE state")
    print("Safe sequence:", safe_seq)
else:
    print("System is NOT in safe state (Deadlock possible)")
