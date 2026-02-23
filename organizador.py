import os
import shutil

# ===== CONFIGURAÇÃO =====

pasta_origem = r"C:\Users\gabil\Desktop\teste-organizador"

# 🔹 Modo simulação (True = não move de verdade)
MODO_SIMULACAO = False

tipos_arquivos = {
    "Imagens": [".png", ".jpg", ".jpeg", ".gif"],
    "Documentos": [".pdf", ".docx", ".txt"],
    "Planilhas": [".xlsx", ".csv"],
    "Videos": [".mp4", ".mkv"],
    "Musicas": [".mp3", ".wav"]
}

print("\n Iniciando organização...\n")

arquivos_movidos = 0
arquivos_ignorados = 0

for arquivo in os.listdir(pasta_origem):
    caminho_arquivo = os.path.join(pasta_origem, arquivo)

    if os.path.isfile(caminho_arquivo):

        nome, extensao = os.path.splitext(arquivo)
        movido = False

        for pasta_destino, extensoes in tipos_arquivos.items():
            if extensao.lower() in extensoes:

                caminho_pasta_destino = os.path.join(pasta_origem, pasta_destino)
                os.makedirs(caminho_pasta_destino, exist_ok=True)

                novo_caminho = os.path.join(caminho_pasta_destino, arquivo)

                # 🔒 Evita sobrescrever arquivos
                contador = 1
                while os.path.exists(novo_caminho):
                    novo_caminho = os.path.join(
                        caminho_pasta_destino,
                        f"{nome}_{contador}{extensao}"
                    )
                    contador += 1

                if MODO_SIMULACAO:
                    print(f"[SIMULAÇÃO] {arquivo} → {pasta_destino}")
                else:
                    shutil.move(caminho_arquivo, novo_caminho)
                    print(f"[MOVIDO] {arquivo} → {pasta_destino}")

                arquivos_movidos += 1
                movido = True
                break

        if not movido:
            arquivos_ignorados += 1

print("\n Organização finalizada!")
print(f" Arquivos processados: {arquivos_movidos}")
print(f" Ignorados: {arquivos_ignorados}")