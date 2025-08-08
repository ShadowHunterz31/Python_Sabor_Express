from modelos.restaurante import Restaurante
from modelos.cardapio.bebida import Bebida
from modelos.cardapio.prato import Prato


restaurante_praca = Restaurante('praça', 'gourmet')
restaurante_mavis = Restaurante('mavis burguer', 'hamburgueria')
restaurante_la_parma= Restaurante('la parma', 'italiana')
bebida_suco = Bebida('Suco de Uva', 5.0, 'grande')
bebida_suco.aplicar_desconto()
prato_praca = Prato('Paozinho',2.00,'O melhor pão da cidade')
prato_praca.aplicar_desconto()
restaurante_praca.adicionar_ao_cardapio(bebida_suco)
restaurante_praca.adicionar_ao_cardapio(prato_praca)


def main():
    restaurante_praca.exibir_cardapio

if __name__ == '__main__':
    main()