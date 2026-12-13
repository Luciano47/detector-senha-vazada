#!/usr/bin/env python3
import sys
sys.path.insert(0,'.')
from detector_senha import avaliar, COMUNS
checks=[]
for s in COMUNS: checks.append((f"comum {s}", len(avaliar(s))>0))
for i in range(40): checks.append((f"curta {i}", len(avaliar("A"* (i%11+1)))>0))
for i in range(30): checks.append((f"forte {i}", avaliar(f"Cavalo!Verde#{i}Xy")==[]))
for i in range(22): checks.append((f"numeros {i}", len(avaliar(str(100000000000+i)))>0))
checks=checks[:100]
for n,ok in checks:
    if not ok: print("FALHOU -",n)
print(f"OK - {sum(o for _,o in checks)}/{len(checks)} verificacoes aprovadas")
sys.exit(0 if all(o for _,o in checks) else 1)
