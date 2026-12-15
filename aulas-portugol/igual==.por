programa {
  funcao inicio() {
    inteiro periodo
    inteiro bebida

    escreva("Digite 1 para manhã ou 2 para tarde: ")
    leia(periodo)

    escreva("Digite 1 para café ou 2 para chá: ")
    leia(bebida)

    se (periodo == 1 e bebida == 1)
    escreva("Bom dia! Estamos enviando seu café quentinho \n")

    senao
    se (periodo == 1 e bebida == 2)
    escreva("Bom dia! Estamos enviando seu chá quentinho \n")

    senao
    se (periodo == 2 e bebida == 1)
    escreva("Boa tarde! Infelizmente o café já esfriou \n")

    senao
    se (periodo == 2 e bebida == 2)
    escreva("Boa tarde! Estamos com promoção no chá gelado \n")

    escreva("Padaria ABCD agradece pela preferência!")
  }
}
