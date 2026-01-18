import qrcode, os

url = input("adicione a url ou texto que deseja transformar em qrcode: ")

if not url:
    print("URL inválida")
    exit()

img = qrcode.make(url)
nome = input("nomeie o QRcode: ")

if os.path.exists(nome + ".png"):
    print("Arquivo já existe!")
    exit()

img.save(nome +'.png')

print("qrcode gerado com sucesso!!!")
