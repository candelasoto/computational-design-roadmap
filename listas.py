superficies = [72, 85, 110, 95, 68]
n_superficies = len(superficies)
superficie_total = sum(superficies)
superficie_media = superficie_total / n_superficies
superficies_orden = sorted(superficies)
menor_superficie = superficies_orden[0]
mayor_superficie = superficies_orden[n_superficies - 1]
print('La superficie total es ', superficie_total)
print('La superficie media es ', superficie_media)
print('La menor superficie es ', menor_superficie)
print('La mayor superficie es ', mayor_superficie)