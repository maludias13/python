#Declaração
nome_completo="Malu Dias"

nome_completo_aspas="""" Gabriel 
Casemiro"""

numero_completo_quebra = "Gabriel \
Casemiro"
nome = "Gabriel"
sobrenome = "Casemiro"

#Formatação

print("Nome completo (1a forma):", nome_completo)
print("Nome completo (2a forma):" + nome_completo)
print("Nome completo (3a forma):" + "Gabriel" + "Casemiro")
print("Nome completo (4a forma):"+ "Gabriel", "Casemiro")
print("Nome completo (5a forma):", nome_completo_aspas)
print("Nome completo (6a forma):", numero_completo_quebra)
print("Nome completo (7a forma) :%s"  % nome_completo)
print("Nome completo (8a forma): %s %s" % (nome, sobrenome)) #transforma string na formatação
print(f"Nome completo (9a forma): {nome} {sobrenome}")#consegue ver melhor a variavel que está sendo utilizada
print("Nome completo (10a forma): {} {}".format(sobrenome,nome))
