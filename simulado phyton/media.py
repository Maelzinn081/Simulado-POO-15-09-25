class Nota:
    def __init__(self):
     self.media = 0
     self.nota1 = 0
     self.nota2 = 0
     self.nota3 = 0
     self.situacao = ""    
    
    def obter_media(self, nota1, nota2, nota3):
        self.nota1 = nota1
        self.nota2 = nota2
        self.nota3 = nota3
        self.media = (self.nota1 + self.nota2 + self.nota3) /3
        
    def exibir_media(self):
        print(f'A sua média é: {self.media}') 
        
    def exibir_situacao(self):
        if self.media >= 7:
            self.situacao = "TÁS APROVADO!"
        else:
            self.situacao = "SE LASCOU KKK, REPROVOU!"
        print(f'O aluno está: {self.situacao}')
        
    def exibir_nota(self):
        nota1= float(input('Digite a nota do 1º Bimestre: '))
        nota2= float(input('Digite a nota do 2º Bimestre: '))
        nota3= float(input('Digite a nota do 3º Bimestre: '))
        self.obter_media(nota1, nota2, nota3)


notas = Nota()

notas.exibir_nota()
notas.exibir_media()
notas.exibir_situacao()
    

    

    

    
