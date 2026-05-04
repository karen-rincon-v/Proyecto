from excepciones import ClienteInvalidoException

class Cliente:
    def __init__(self, nombre, documento, email):
        self._nombre = None
        self._documento = None
        self._email = None

        self.nombre = nombre
        self.documento = documento
        self.email = email

    @property
    def nombre(self):
        return self._nombre

    @nombre.setter
    def nombre(self, valor):
        if not valor:
            raise ClienteInvalidoException("Nombre vacío")
        self._nombre = valor

    @property
    def documento(self):
        return self._documento

    @documento.setter
    def documento(self, valor):
        if not valor.isdigit():
            raise ClienteInvalidoException("Documento inválido")
        self._documento = valor

    @property
    def email(self):
        return self._email

    @email.setter
    def email(self, valor):
        if "@" not in valor:
            raise ClienteInvalidoException("Email inválido")
        self._email = valor