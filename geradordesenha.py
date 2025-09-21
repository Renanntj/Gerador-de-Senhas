import random
import string
#letras_minusculas = list(string.ascii_lowercase) 
#letras_maiusculas = list(string.ascii_uppercase) 
#numero = list(string.digits)
#simbolos = list(string.punctuation)

caracter = list(string.digits + string.punctuation + string.ascii_uppercase + string.ascii_lowercase)

def gerador(tamanho):
  senha = []
  while tamanho > len(senha):
    letra = random.choice(caracter)
    senha.append(letra)
  senha_f = "".join(senha)
  print("Sua senha: ", senha_f)
  return senha_f
  
def salvar_senha(senha_f):
  print("Você deseja salver a senha em algum arquivo?")
  cliente = input("").lower()
  if cliente in ["sim", "s"]:
    arquivo = open("senha_gerada.txt", "w")
    arquivo.write(senha_f) 
    arquivo.close()
    print("Senha Salva!")
  elif cliente in ["não", "nao", "n"]:
    print("Senha não salva! Muito obrigado!")
  else:
    print("Digite sim ou não.")

def tamanho():
  print("""
   6 caracteres\n
   8 caracteres\n
   12 caracteres\n
  """)
  while True:
    pergunta = int(input("Qual o tamanho da senha?: "))
    if pergunta in [6,8,12]:
      tamanho = pergunta
      break
    else:
      print("Por favor, escolha a opcão.")
  return tamanho
senha_f = gerador(tamanho())
salvar_senha(senha_f)
# criado por Renan