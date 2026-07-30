# Vampire-Diaries

API feita com FastAPI para gerenciar personagens, famílias, poderes, vulnerabilidades, tipos de seres, lugares, relacionamentos e linhagens de doppelganger do universo de The Vampire Diaries.

---

## Como rodar o projeto

### Pré-requisitos
- Python 3.11 ou superior
- Um servidor MySQL rodando localmente (ou acessível pela rede)

### 1. Clonar o projeto e entrar na pasta do backend
```
cd backend
```

### 2. Criar e ativar um ambiente virtual
Windows:
```
python -m venv env
env\Scripts\activate
```
Linux/Mac:
```
python3 -m venv env
source env/bin/activate
```

### 3. Instalar as dependências
```
pip install -r requirements.txt
```

### 4. Configurar a conexão com o banco
Por padrão o projeto espera um MySQL local com usuário `root`, senha `root`, na porta `3306`. Se a sua configuração for diferente, ajuste a URL de conexão nos dois lugares abaixo (eles precisam apontar para o mesmo banco):
- `backend/database/database.py` (linhas 5 e 11)
- `backend/alembic.ini` (linha `sqlalchemy.url`)

O banco `tvd` é criado automaticamente na primeira vez que a API roda, não precisa criar manualmente.

### 5. Gerar e aplicar a primeira migração
Como ainda não existe nenhuma migração no projeto, gere a primeira antes de rodar a API pela primeira vez:
```
alembic revision --autogenerate -m "inicial"
alembic upgrade head
```
Depois disso, sempre que você alterar algum model, gere uma nova migração da mesma forma:
```
alembic revision --autogenerate -m "descricao_da_mudanca"
alembic upgrade head
```
A partir da segunda vez em diante, essa etapa de upgrade já roda sozinha, porque `main.py` chama `alembic upgrade head` automaticamente quando a API sobe.

### 6. Rodar a API
```
uvicorn main:app --reload
```
A API sobe em `http://127.0.0.1:8000`. A documentação interativa (Swagger) fica em `http://127.0.0.1:8000/docs`, e todos os endpoints ficam sob o prefixo `/api/v1` (ex: `http://127.0.0.1:8000/api/v1/personagem/`).

### Ordem para cadastrar dados
Como várias entidades dependem de outras já existirem, cadastre nessa ordem:
1. `arquivos` (toda entidade referencia um arquivo pela URL)
2. `familia`
3. `personagem` (depende de uma família e de um arquivo já cadastrados)
4. `tipo`, `lugar`, `poder`, `vulnerabilidade`, `doppelganger` (dependem só de um arquivo)
5. `relacionamento` (depende de dois personagens já cadastrados)

---

## Resumo da História
Pueblo principal: Mystic Falls
- Origen de la rivalidad de los hermanos:
Se enamoraron de Katherine que se quedó jugando con ellos hasta convertirlos en vampiros
pero no tenian mucho tiempo porque el pueblo ya sospechaba de una infestación de vampiros
por lo que sospecharon de Katherine por culpa de los hermanos y la capturaron, pero en el proceso fueron asesinados y Katherin murio quemada junto con otros 27 vampiros en la iglesia del pueblito.
Pero ellos murieron con sangre en su sistema, entonces Stefan se va a despedir de su padre, lo mata y no puede evitar beber de su sangre. Como todo fue culpa de Stefan, Damon le promete hacer de su vida un infierno.

---

## Seres
### Vampiros
- Poderes
    - Fuerza
    - Velocidad
    - Super oído
    - Hipnosis
    - Apagar sus emociones
- Debilidades
    - Sol o fuego
    - No poder entradas a casa ajenas
    - Verbena

### Brujas
- Poderes
    - Poderes completos
    - Magia
- Debilidades
    - 

### Cazadores
- Poderes
    - Sentidos mas aprimorados
- Debilidades
    - 

### Hombres-lobo
- Poderes
    - 
- Debilidades
    - Plata

---

## Proceso de transformacion
### Vampiros
Beber sangre de vampiro y morir aun con su sangre en su sistema y para completar su transformación deben beber sangre humana, todo eso en un perido de 1 dia.

### Hombres-Lobo
Existe una maldición que está dormida, pero para activar eso es necesário matar algo. 
