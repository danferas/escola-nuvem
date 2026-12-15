programa {
  funcao inicio() {
    real venda
    real custo
    real lucro

    escreva("Digite o valor da venda: ")
    leia(venda)

    escreva("Digite o valor do custo: ")
    leia(custo)

    lucro = venda - custo

    se (lucro > 0)
    escreva("Você teve lucro de: ", lucro)

    senao
    escreva("Você teve prejuízo de: ", lucro)
  }
}
