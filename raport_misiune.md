# Raport de evaluare - Misiunea X

## Rezumat

Analiza a identificat trei categorii principale de risc:
privilegii Linux periculoase, tentative de autentificare
de tip brute force si procese Windows suspecte.

## Constatari

### Privesc
- 6 programe SUID, dintre care 2 cu risc mare: python3 si awk.
- 2 reguli sudo, dintre care una cu risc mare (NOPASSWD).
- 2 sarcini cron, fara risc mare identificat.

### Aparare
- 13 incercari esuate de autentificare.
- IP-ul 198.51.100.23: 12 incercari, suspect de brute force.
- IP-ul 203.0.113.77: o singura incercare.

### Windows
- 5 procese analizate, dintre care 2 suspecte.
- python.exe ruleaza din Temp.
- winlogon.exe ruleaza din Roaming.
- 6 evenimente analizate, dintre care 4 alarme.
- Evenimentul 1102 indica stergerea jurnalului de audit.

### Forensics
- 4 fisiere analizate si amprentate.
- Suportul pentru formatul GIF a fost adaugat.
- citeste.txt nu are o semnatura cunoscuta.
- Fisierul jurnal.pdf lipseste din materialele primite.

### Recon
- Modulul recon a fost reconstruit conform laboratorului 3.
- Interogarea DNS pentru example.com a functionat.
- Testul automat a trecut cu succes.

## Dovezi

- raport_misiune.json
- arsenal/fisa.json
- Fisierele din arsenal/misiune/
- Rezultatele comenzilor din Lucrarea A

Comenzi de reproducere:

    python -m arsenal.privesc.enum arsenal/misiune
    python -m arsenal.aparare.detector arsenal/misiune/auth.log
    python -m arsenal.windows.inventar arsenal/misiune
    python -m arsenal.forensics.amprente arsenal/misiune/probe
    python -m arsenal.recon example.com --json
    python -m arsenal.orchestrator arsenal/misiune