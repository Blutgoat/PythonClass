class SaldoBancario:
    def __init__(self, saldo):
        self._saldo = saldo

    # getter
    @property
    def saldo(self):
        return self._saldo

    def retirar(self, monto):
        if monto <= 0:
            print('El monto debe ser mayor a 0')
        elif monto > self._saldo:
            print('Fondos insuficientes')
        else:
            self._saldo -= monto
            print(f'Su nuevo saldo es de: {self._saldo}')


# -------- PROGRAMA PRINCIPAL --------

cliente = SaldoBancario(500)

print(' BIENVENIDO A SOPHIABANK '.center(50, '-'))
print(f'\nSu saldo actual es de: {cliente.saldo}')

monto = int(input('Ingrese un valor a retirar: ')) #guardamos el ingreso en una variable entero
cliente.retirar(monto) #agregamos la variable retiro a la funcion 'retirar' y la funcion hace el resto
