#!/usr/bin/env python3
"""Detector de senha vazada (defensivo): checa forca e lista local de
senhas comuns/vazadas conhecidas, avisa o usuario e manda trocar.
Nao envia a senha para lugar nenhum."""
import hashlib, sys
COMUNS={"123456","password","123456789","qwerty","111111","abc123","senha123","admin"}
def avaliar(senha):
    alertas=[]
    if senha.lower() in COMUNS: alertas.append("senha comum/vazada conhecida: TROQUE AGORA")
    if len(senha)<12: alertas.append("curta: use 12+ caracteres")
    if senha.isdigit(): alertas.append("so numeros: misture letras e simbolos")
    if senha.lower()==senha or senha.upper()==senha: alertas.append("misture maiusculas e minusculas")
    return alertas
def teste():
    checks=[('comum detectada',len(avaliar("123456"))>0),
            ('forte aprovada',avaliar("Cavalo!Verde#2026x")==[]),
            ('curta alertada',len(avaliar("Ab1!"))>0)]
    for n,ok in checks: print(('ok - ' if ok else 'FALHOU - ')+n)
    print(f"OK - {sum(o for _,o in checks)}/{len(checks)} verificacoes aprovadas")
    return 0 if all(o for _,o in checks) else 1
if __name__=='__main__':
    if '--teste' in sys.argv: sys.exit(teste())
    senha=input("Senha para checar (nao sai daqui): ")
    a=avaliar(senha)
    print("\n".join("⚠️ "+x for x in a) if a else "✅ Senha forte, sem alerta")
