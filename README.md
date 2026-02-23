# Organizador de Arquivos em Python

Projeto de automação desenvolvido em Python que organiza arquivos automaticamente por tipo de extensão.

Ideal para manter pastas como Downloads ou Documentos sempre organizadas.

---

## Funcionalidades

* Organiza arquivos por categoria
* Cria pastas automaticamente
* Evita sobrescrever arquivos existentes
* Possui modo simulação (dry run)
* Código simples e fácil de modificar

---

## Tecnologias utilizadas

* Python 3
* Biblioteca `os`
* Biblioteca `shutil`

---

## Estrutura do projeto

```
organizador-arquivos/
│
├── organizador.py
├── README.md
├── requirements.txt
└── .gitignore
```

---

## Como usar

### 1. Clone o repositório

```bash
git clone https://github.com/devgabrielareis/organizador-arquivos.git
cd organizador-arquivos
```

---

### 2. Configure a pasta de origem

Abra o arquivo `organizador.py` e edite:

```python
pasta_origem = r"SUA_PASTA_AQUI"
```

Exemplo:

```python
pasta_origem = r"C:\Users\Gabriela\Downloads"
```

---

### 3. Execute o script

No terminal:

```bash
python organizador.py
```

---

## Exemplo de funcionamento

**Antes**

```
Downloads/
foto.jpg
arquivo.pdf
musica.mp3
```

**Depois**

```
Downloads/
Imagens/
Documentos/
Musicas/
```

---

## Objetivo do projeto

Este projeto foi criado para praticar:

* Manipulação de arquivos em Python
* Automação de tarefas
* Organização de código
* Uso do Git e GitHub

---

## Melhorias futuras

* [ ] Interface gráfica
* [ ] Suporte a mais extensões
* [ ] Log de arquivos movidos
* [ ] Versão executável (.exe)

---

## Autora

Gabriela Reis
Estudante de Engenharia de Software | Python | Automação |
