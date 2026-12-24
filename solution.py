def solution(hauteurs):
    
    if len(hauteurs) == 0:
        return 0
    
    cube_eau = 0
    haut = hauteurs[0]
    indice = 0
    for i in range(1, len(hauteurs)):
        if hauteurs[i] >= haut:
            cube_eau+=haut * (i - indice - 1) - sum(hauteurs[j] for j in range(indice+1, i))
            haut = hauteurs[i]
            indice = i
            
    if haut != hauteurs[-1]:
        haut = hauteurs[-1]
        indice_droite = len(hauteurs) - 1
        
        for i in range(len(hauteurs) - 2, indice - 1, -1):
            
                if hauteurs[i] >= haut:
                    cube_eau+=haut * (indice_droite - i - 1) - sum(hauteurs[j] for j in range(i + 1, indice_droite))
                    haut = hauteurs[i]
                    indice_droite = i
    return cube_eau 


         

            