from pathlib import Path
import random,csv
root=Path(__file__).resolve().parents[1]
if __name__=='__main__':
    rng=random.Random(17293051);rows=[]
    for i in range(12):
        w=rng.sample(range(1,16),4);missing=rng.randrange(4);start=rng.randrange(4)
        for j in range(2):
            for k in [0,1]:
                rows.append([i+1,*w,'NESW'[missing],'NY'[k],'NESW'[(start+j)%4],j])
    rng.shuffle(rows)
    with (root/'inputs/observer_items.csv').open('w',newline='') as f:
        out=csv.writer(f);out.writerow('item world north east south west excluded saw heading turned'.split())
        print('id | N E S W | excluded | saw? | faces')
        for j,r in enumerate(rows,1):
            out.writerow([j,*r]);print(j,*r[1:-1])
