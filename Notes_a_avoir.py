total = 0

pond_restante = float(input('Pondération restante au final (%): '))
total_pond = pond_restante
while True:
    pond = input('Pondération de l\'évaluation effectuée (%) : ')
    note = input('Note obtenue de l\'évaluation effectuée (%) :')
    print(total_pond)

    note = float(note)
    pond = float(pond)
    
    total += pond*note
    total_pond += pond
    print('Résultat enregistré\n Pointage actuel = {:.1f} / {:.1f}'.format(total/100, total_pond-pond_restante))

    if total_pond >= 100:
        break
rip = False
for i in [50 + 5*k for k in range(0,11)]:
    val = (i*total_pond-total)/pond_restante
    if val > 100:
        rip= True
        break
        
    print(f'Note à avoir pour {i} : {val:.3f}')
    
if rip:
    print("Après calcul, t'es cooked anyway, va work sur Zenith c'est plus worth it")
