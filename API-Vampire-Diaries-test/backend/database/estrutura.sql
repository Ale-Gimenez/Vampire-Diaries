CREATE DATABASE tvd;
USE tvd;

CREATE TABLE arquivos (
    id INT AUTO_INCREMENT PRIMARY KEY,
    url_original VARCHAR(1000) NULL,
    caminho_local VARCHAR(500) NULL,
    nome_original VARCHAR(255) NOT NULL,
    mime_type VARCHAR(100) NULL,
    tamanho BIGINT NULL,
    criado_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE familias (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    arquivo_id INT NULL,
    FOREIGN KEY (arquivo_id) REFERENCES arquivos(id)
);

CREATE TABLE personagens (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    familia_id INT NULL,
    descricao TEXT,
    arquivo_id INT NULL,
    FOREIGN KEY (familia_id) REFERENCES familias(id),
    FOREIGN KEY (arquivo_id) REFERENCES arquivos(id)
);

CREATE TABLE tipos (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    historia_origem TEXT,
    arquivo_id INT NULL,
    FOREIGN KEY (arquivo_id) REFERENCES arquivos(id)
);

CREATE TABLE poderes (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    descricao TEXT,
    arquivo_id INT NULL,
    FOREIGN KEY (arquivo_id) REFERENCES arquivos(id)
);

CREATE TABLE vulnerabilidades (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    descricao TEXT,
    arquivo_id INT NULL,
    FOREIGN KEY (arquivo_id) REFERENCES arquivos(id)
);

CREATE TABLE lugares (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    descricao TEXT,
    arquivo_id INT NULL,
    FOREIGN KEY (arquivo_id) REFERENCES arquivos(id)
);

CREATE TABLE personagem_tipos (
    personagem_id INT,
    tipo_id INT,
    PRIMARY KEY (personagem_id, tipo_id),
    FOREIGN KEY (personagem_id) REFERENCES personagens(id),
    FOREIGN KEY (tipo_id) REFERENCES tipos(id)
);

CREATE TABLE tipo_poderes (
    tipo_id INT,
    poder_id INT,
    PRIMARY KEY (tipo_id, poder_id),
    FOREIGN KEY (tipo_id) REFERENCES tipos(id),
    FOREIGN KEY (poder_id) REFERENCES poderes(id)
);

CREATE TABLE tipo_vulnerabilidades (
    tipo_id INT,
    vulnerabilidade_id INT,
    PRIMARY KEY (tipo_id, vulnerabilidade_id),
    FOREIGN KEY (tipo_id) REFERENCES tipos(id),
    FOREIGN KEY (vulnerabilidade_id) REFERENCES vulnerabilidades(id)
);

CREATE TABLE personagem_lugares (
    personagem_id INT,
    lugar_id INT,
    PRIMARY KEY (personagem_id, lugar_id),
    FOREIGN KEY (personagem_id) REFERENCES personagens(id),
    FOREIGN KEY (lugar_id) REFERENCES lugares(id)
);

CREATE TABLE relacionamentos (
    id INT AUTO_INCREMENT PRIMARY KEY,
    personagem1_id INT,
    personagem2_id INT,
    tipo_relacao VARCHAR(50), -- irmão, namorado, inimigo, pai, mãe...
    arquivo_id INT NULL,
    FOREIGN KEY (personagem1_id) REFERENCES personagens(id),
    FOREIGN KEY (personagem2_id) REFERENCES personagens(id),
    FOREIGN KEY (arquivo_id) REFERENCES arquivos(id)
);

CREATE TABLE linhagens_doppelganger (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100),
    arquivo_id INT NULL,
    FOREIGN KEY (arquivo_id) REFERENCES arquivos(id)
);

CREATE TABLE personagem_doppelganger (
    personagem_id INT,
    linhagem_id INT,
    PRIMARY KEY (personagem_id, linhagem_id),
    FOREIGN KEY (personagem_id) REFERENCES personagens(id),
    FOREIGN KEY (linhagem_id) REFERENCES linhagens_doppelganger(id)
);