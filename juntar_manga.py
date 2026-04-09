import img2pdf
import os
from natsort import natsorted

caminho_raiz = r'C:\Users\Ghost\Downloads\mangadex-dl_x64_v3.1.4\mangadex-dl\Neo man Boindan Mariya'

# Pegamos a lista de todas as subpastas e ordenamos
todas_as_pastas = natsorted([os.path.join(caminho_raiz, d) for d in os.listdir(caminho_raiz) if os.path.isdir(os.path.join(caminho_raiz, d))])

# Dividimos a lista de pastas ao meio
meio = len(todas_as_pastas) // 2
partes = {
    "Parte_1.pdf": todas_as_pastas[:meio],
    "Parte_2.pdf": todas_as_pastas[meio:]
}

for nome_pdf, pastas in partes.items():
    lista_paginas = []
    print(f"Criando {nome_pdf}...")
    
    for pasta in pastas:
        for root, dirs, files in os.walk(pasta):
            for nome_arquivo in natsorted(files):
                if nome_arquivo.lower().endswith(('.png', '.jpg', '.jpeg', '.webp')):
                    lista_paginas.append(os.path.join(root, nome_arquivo))
    
    if lista_paginas:
        with open(nome_pdf, "wb") as f:
            f.write(img2pdf.convert(lista_paginas))
        print(f"Concluído: {nome_pdf} ({len(lista_paginas)} páginas)")

print("\n--- Tudo pronto! Suas duas partes foram criadas. ---")