input('Formulaire de saisi de revenu')
print('=' * 50)
nom = input('Saisir le Nom :')
prenom = input('Saisir le prenom:')
revenu_total = float(input('Saisir votre revenue total :'))
retrait_source = float(input('Saisir votre retrait source :'))
revenu_reel = revenu_total * 0.85 - retrait_source
if revenu_reel < 10000:
    impot_a_payer = revenu_reel * 0.15
elif revenu_reel < 30000:
    impot_a_payer = revenu_reel * 0.25
elif revenu_reel < 100000:
    impot_a_payer = revenu_reel * 0.35
else:
    impot_a_payer = revenu_reel * 0.55
taux_imposition = impot_a_payer / revenu_reel
print('=' * 50)
print(f'Mr {nom}, {prenom}')
print("Merci d'avoir rempli votre déclaration fiscale.")
print('Voici les montants qui vous concernent')
print('=' * 50)
print(f'Montant déclaré:{revenu_total:7.2f}$')
print(f'Montant retrait à la source déclaré:{retrait_source:7.2f}$')
print('=' * 50)
print(f"Votre taux d'imposition a été de : {taux_imposition:7.2f}")
print(f'Montant à payer:{impot_a_payer:7.2f}$')
print('=' * 50)
print("Merci d'avoir utilisé cette application")
input('Appuyez sur Entrée pour quitter')
input('Thank')
