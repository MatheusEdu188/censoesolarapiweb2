# Censo Escolar API

## PostgreSQL

Configure `DB_HOST`, `DB_NAME`, `DB_USER`, `DB_PASSWORD` e `DB_PORT` no
ambiente ou em um arquivo `.env` local. O padrão é `localhost`, banco
`censoescolar`, usuário `postgres` e porta `5435`. As variáveis precisam estar
configuradas no `.env` antes de iniciar a aplicação.

Instale as dependências com `pip install -r requirements.txt` e crie as tabelas
com `python init_db.py`. Opcionalmente, passe `--data-file caminho/arquivo.csv`
ou `.json` para carregar instituições; a fonte JSON deve ser uma lista de
objetos.

Os dados de cursos e instituições também são carregados pelo projeto
[CensoEscolarData](https://github.com/MatheusEdu188/CensoEscolarData).

## Endpoint

`GET /instituicoes/{id_instituicao}/cursos` lista os cursos técnicos ofertados
pela instituição no Censo Escolar 2025. Uma instituição inexistente ou inativa
para 2025 retorna `404`.
