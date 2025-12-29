n1 = float(input('Primeira nota do aluno:'))
n2 = float(input('Segunda nota do aluno:'))
m = (n1+n2)/2
#print(f'A media entre {n1} e {n2} é igual a {m}')
print('A media entre {:.1f} e {:.1f} é igual a {}'.format(n1,n2,m))