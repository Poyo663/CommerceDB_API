# CommerceDB API

## Integrantes

* Jefferson de Azevedo Maciel -> [Poyo663](https://github.com/Poyo663)
* Monalisa Silva Bezerra -> [monalisasilvab](https://github.com/monalisasilvab)

## Descrição

CommerceDB API é uma REST API para comércios que querem expandir seu negócio para o digital, a API fornece endpoints para gerenciar os usuários, produtos e vendas do seu comércio, a única coisa que é necessária é o frontend.

# Como Iniciar o Servidor (FastAPI + uv)


## Pré-requisitos


* **Git**
* **uv**

Caso ainda não tenha o `uv` instalado:

* **Linux / macOS:**
  ```bash
  curl -LsSf https://astral.sh/uv/install.sh | sh
  ```
* **Windows (PowerShell):**
  ```powershell
  powershell -c "irm https://astral.sh/uv/install.ps1 | iex"
  ```

---

## 1. Clonar o Repositório

Clone o projeto e acesse o diretório raiz:

```bash
git clone git@github.com:Poyo663/CommerceDB_API.git
cd CommerceDB_API
```

---

## 2. Instalar as Dependências

Utilize o `uv` para criar automaticamente o ambiente virtual (`.venv`) e instalar todas as dependências listadas no `pyproject.toml` / `uv.lock`:

```bash
uv sync
```

---

## 3. Configurar Variáveis de Ambiente

Essa aplicação necessita de variáveis de ambiente para funcionar, crie o arquivo **.env** e adicione os seguintes campos:

* `PROJECT_ABS_PATH`: O caminho absoluto do diretório desse projeto no seu computador.
* `DB_NAME`: O nome do banco de dados que contêm as tabelas.
* `DB_OPTION`: A opção do banco de dados a ser usado. *Recomendado: sqlite*
* `KEY_PREFIX`: O prefixo das chaves de API que serão geradas pela API. *Recomendado: inv_admin*

---

## 4. Executar o Servidor

### Modo de Desenvolvimento (com recarregamento automático)

  ```bash
  uv run fastapi dev src/main.py
  ```

### Modo de Produção

```bash
uv run fastapi run src/main.py --host localhost --port 8000
```

---

## 5. Verificar se o Servidor Está Ativo

Após iniciar o servidor, acesse no navegador ou via cliente HTTP:

* **API Base:** `http://localhost:8000`
* **Documentação Interativa (Swagger UI):** `http://localhost:8000/docs`
* **Documentação Alternativa (ReDoc):** `http://localhost:8000/redoc`
