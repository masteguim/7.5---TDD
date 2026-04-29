from datetime import date

from Model.model import PessoaFisica, ContaPoupanca


def test_rendimento_deve_atualizar_saldo_da_poupanca_em_meio_por_cento():
    # Arrange
    cliente = PessoaFisica(
        cpf="12345678900",
        nome="Lucas",
        data_nascimento=date.today(),
        endereco="Não informado"
    )

    conta = ContaPoupanca(
        cliente=cliente,
        numero=1,
        agencia="0001"
    )

    conta.depositar(1000)

    # Act
    conta.aplicar_rendimento()

    # Assert
    assert conta.saldo == 1005