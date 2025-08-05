from django.db import models

class Cliente(models.Model):
    id = models.AutoField(primary_key=True)
    nome = models.CharField(max_length=100)
    cpf = models.CharField(max_length=14)
    email = models.EmailField(default='')
    telefone = models.CharField(max_length=15)
    endereco = models.CharField(max_length=256)
    data_nascimento= models.DateField()
    ativo = models.BooleanField(default=True)


    def __str__(self):
        return f'ID: {self.id}, NOME: {self.nome} TEL: {self.telefone}'
