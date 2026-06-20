class Parcela:
  def aprovechamiento (superf_parcela, edificabilidad):
    return superf_parcela * edificabilidad

parcela_1 = Parcela.aprovechamiento(720, 0.5)
parcela_2 = Parcela.aprovechamiento(850, 0.4)
parcela_3 = Parcela.aprovechamiento(1100, 0.3)
print ('El aprovechamiento de la parcela 1 es', parcela_1, 'm2')
print ('El aprovechamiento de la parcela 2 es', parcela_2, 'm2')
print ('El aprovechamiento de la parcela 3 es', parcela_3, 'm2')