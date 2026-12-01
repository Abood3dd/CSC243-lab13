try:
    with open('snacks.txt', 'r') as file:
        lines = file.readlines()
except FileNotFoundError:
    print("file not found.")
    lines = []
list=[]
sold ={}
kinds ={}

for i in lines:
    name,snack,times=i.split(',')
    if times.strip().isdigit():
        times=int(times)
        list.append(i)
        if name in sold:
            sold[name]+=times
        else: sold[name]=times
        if snack in kinds:
            kinds[snack].append(name)
        else: kinds[snack]=[name]
print(len(list))
print(f'sold: {sold}')
print(f'kinds: {kinds}')
print(len(kinds.get('chips', [])))


big = open('big.txt','w')
for name,number in sold.items():
    if number>=3:
        big.write(name+'\n')
big.close()

