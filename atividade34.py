# Peça ao usuário um ano e verifique se ele é bissexto.
# (Um ano é bissexto se for divisível por 4 e não for por 100, ou se for divisível por 400.)

import calendar

ano_bissexto = int(input("Digite o Ano: "))

if calendar.isleap(ano_bissexto):
    print(f"{ano_bissexto} É um Ano Bissexto.")

else:
    print(f"{ano_bissexto} Não é um Ano Bissexto!")