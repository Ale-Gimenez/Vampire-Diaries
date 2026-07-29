-- FAMÍLIAS
INSERT INTO familias (nome) VALUES
('Salvatore'),  
('Gilbert'),     
('Forbes'),     
('Lockwood'),  
('Fell'),       
('Donovan'),   
('Mikaelson'),   
('Bennett'),     
('Petrova');     

-- TIPOS
INSERT INTO tipos (nome, historia_origem) VALUES
('Humano', 'Nascem de forma natural, sem poderes sobrenaturais.'),                                                                                                                                                          
('Original', 'Esther Mikaelson (Bruxa Original) lançou um feitiço em sua família para que ninguém morresse, transformando todos em seres místicos imortais — os primeiros vampiros.'),                                        
('Vampiro', 'Para se tornar vampiro é preciso beber sangue de vampiro e morrer com esse sangue no organismo, completando a transição ao se alimentar de sangue humano.'),                                                   
('Lobisomem', 'A maldição do lobisomem é hereditária, mas permanece dormente até que o portador mate um humano, ativando a transformação.'),                                                                                  
('Híbrido', 'Para se tornar um Híbrido é necessário ser lobisomem ou vampiro. Com o sangue de Klaus (Híbrido Original) a transição começa, mas só é completada ao consumir o sangue de um Doppelgänger humano vivo.'),     
('Bruxa', 'O dom da bruxaria é hereditário, passado de geração em geração através de linhagens de bruxas.'),                                                                                                             
('Doppelgänger', 'Gêmeos místicos que surgem ao longo dos séculos como cópias de uma mesma alma. Não possuem poderes sobrenaturais próprios, mas seu sangue é essencial para rituais de grande importância.'),                 
('Caçador', 'Os Caçadores foram criados pela Bruxa Original Qetsiyah através de um feitiço, com o objetivo de rastrear e matar Silas usando a cura que ela havia criado.');                                               

-- PODERES
INSERT INTO poderes (nome, descricao) VALUES
('Sem poderes', 'Sem habilidades sobrenaturais.'),                                                                               
('Hipnose', 'Capacidade de controlar e influenciar a mente de outras pessoas.'),                                              
('Imortalidade', 'Resistência à morte por causas naturais; existência indefinida.'),                                              
('Cura acelerada', 'Recuperação rápida de ferimentos e doenças.'),                                                                  
('Super força', 'Força física muito superior à humana.'),                                                                         
('Super velocidade', 'Velocidade de movimento muito superior à humana.'),                                                             
('Desligar emoções', 'Capacidade de suprimir completamente os próprios sentimentos e emoções.'),                                       
('Veneno de lobisomem', 'Mordida venenosa que é fatal para vampiros, exceto Originais.'),                                                
('Transformação em lobo', 'Capacidade de se transformar em lobo, especialmente durante a lua cheia.'),                                     
('Magia', 'Manipulação de forças sobrenaturais para lançar feitiços, rituais e encantamentos.'),                          
('Anular força sobrenatural','Capacidade de neutralizar os poderes de vampiros, lobisomens e outros seres.'),                                
('Ressuscitar mortos', 'Capacidade de trazer de volta à vida seres que morreram.'),                                                    
('Tatuagem da cura', 'Tatuagem sobrenatural no corpo do Caçador que funciona como mapa levando até a cura de Silas.');                

-- VULNERABILIDADES
INSERT INTO vulnerabilidades (nome, descricao) VALUES
('Tudo', 'Suscetível a todas as formas de dano, como qualquer ser humano normal.'),                                     
('Verbena', 'A planta Verbena enfraquece vampiros e Originais ao contato, impedindo a hipnose e causando dor.'),        
('Madeira de carvalho branco', 'A única madeira capaz de matar um Original permanentemente.'),                                             
('Bruxas', 'Feitiços e magia de bruxas podem enfraquecer ou matar Originais.'),                                           
('Madeira no coração', 'Qualquer estaca de madeira cravada no coração mata um vampiro.'),                                             
('Mordida de lobisomem', 'O veneno da mordida de lobisomem é fatal para vampiros, causando alucinações e morte lenta.'),                
('Morte de Caçador', 'Matar um Caçador amaldiçoa o vampiro responsável com alucinações e impulso suicida.'),                        
('Luz solar', 'A exposição direta ao sol queima e pode matar vampiros que não usem anel de bruxaria.'),                      
('Decapitação', 'Separar a cabeça do corpo mata o vampiro permanentemente.'),                                                   
('Fogo', 'Fogo causa dano severo e pode matar vampiros.'),                                                             
('Mata-lobos (Acônito)', 'A planta Acônito (Aconitum), conhecida como Mata-lobos, é venenosa e enfraquece lobisomens e híbridos.'),      
('Estacas', 'Estacas de madeira cravadas no coração desativam um híbrido ou o matam.');                                      

-- LUGARES
INSERT INTO lugares (nome, descricao) VALUES
('Mystic Falls', 'Cidade fictícia da Virgínia onde se passa a maior parte da série. Lar de humanos, vampiros, lobisomens e bruxas.'),   
('Mansão Salvatore', 'Residência dos irmãos Damon e Stefan Salvatore. Um dos locais centrais da série.'),                                  
('Mystic Grill', 'Restaurante e bar local de Mystic Falls, ponto de encontro dos personagens.'),                                     
('Escola Salvatore', 'Escola fundada pelos Salvatores para acolher jovens com habilidades sobrenaturais.'),                              
('Tumba dos Vampiros', 'Câmara subterrânea selada por um feitiço onde vampiros foram aprisionados por décadas.'),                       
('Nova Orleans', 'Cidade conhecida como a Cidade dos Originais, cenário principal de The Originals.'),                                 
('The Other Side', 'Plano sobrenatural para onde os seres místicos vão após a morte, uma espécie de limbo.'),                         
('Casa dos Gilbert', 'Residência da família Gilbert em Mystic Falls, lar de Elena e Jeremy.'),                                            
('Mansão Lockwood', 'Propriedade da família Lockwood em Mystic Falls, lar de Tyler e sua família.');                                      

-- LINHAGENS DOPPELGÄNGER
INSERT INTO linhagens_doppelganger (nome) VALUES
('Linhagem de Amara'),  
('Linhagem de Silas');  

-- PERSONAGENS
INSERT INTO personagens (nome, familia_id, descricao) VALUES
-- Salvatore (familia_id = 1)
('Damon Salvatore',     1, 'Vampiro carismático e impulsivo. Irmão mais velho de Stefan.'),                              -- 1
('Stefan Salvatore',    1, 'Vampiro compassivo com batalhas internas. Irmão mais novo de Damon.'),                       -- 2
-- Gilbert (familia_id = 2)
('Elena Gilbert',       2, 'Protagonista da série. Doppelgänger de Katerina Petrova, depois se torna vampira.'),        -- 3
('Jeremy Gilbert',      2, 'Irmão de Elena. Torna-se Caçador sobrenatural.'),                                           -- 4
('John Gilbert',        2, 'Tio e pai biológico de Elena. Caçador de vampiros humano.'),                                 -- 5
('Jenna Sommers',       2, 'Tia e tutora de Elena e Jeremy. Tornada vampira involuntariamente.'),                        -- 6
-- Forbes (familia_id = 3)
('Elizabeth Forbes',    3, 'Xerife de Mystic Falls e mãe de Caroline. Humana que conhece os segredos sobrenaturais.'),  -- 7
('Caroline Forbes',     3, 'Melhor amiga de Elena. Torna-se vampira e uma das personagens mais queridas da série.'),    -- 8
('Bill Forbes',         3, 'Pai de Caroline. Humano que treinou a si mesmo para resistir à hipnose.'),                  -- 9
-- Mikaelson (familia_id = 7)
('Klaus Mikaelson',     7, 'Original Híbrido. Antagonista central e um dos personagens mais complexos da série.'),      -- 10
('Esther Mikaelson',    7, 'A Bruxa Original. Criou os Originais com seu feitiço e mais tarde tentou destruí-los.'),    -- 11
('Mikael Mikaelson',    7, 'Pai dos Originais. Vampiro e Caçador de vampiros, inclusive de seus próprios filhos.'),     -- 12
('Freya Mikaelson',     7, 'Filha mais velha de Esther e Mikael. Bruxa extremamente poderosa.'),                        -- 13
('Finn Mikaelson',      7, 'Original fiel à mãe Esther, que queria a destruição dos filhos.'),                          -- 14
('Elijah Mikaelson',    7, 'Original honrado e nobre. Irmão mais confiável e justo da família.'),                       -- 15
('Kol Mikaelson',       7, 'Original impulsivo e perigoso. Gosta do caos.'),                                            -- 16
('Rebekah Mikaelson',   7, 'Original que sonha em ter uma vida humana normal.'),                                        -- 17
('Henrik Mikaelson',    7, 'Irmão mais novo dos Originais. Morreu atacado por lobisomens, motivando a criação dos vampiros.'), -- 18
-- Bennett (familia_id = 8)
('Sheila Bennett',      8, 'Avó de Bonnie. Bruxa poderosa que protegeu Mystic Falls.'),                                 -- 19
('Abby Bennett',        8, 'Mãe de Bonnie. Bruxa que perdeu seus poderes e depois se torna vampira.'),                  -- 20
('Emily Bennett',       8, 'Ancestral da família Bennett. Bruxa que serviu Katherine no século XIX.'),                   -- 21
('Bonnie Bennett',      8, 'Melhor amiga de Elena. Bruxa jovem e poderosa que faz grandes sacrifícios.'),               -- 22
-- Lockwood (familia_id = 4)
('Richard Lockwood',    4, 'Prefeito de Mystic Falls e pai de Tyler. Lobisomem que desconhecia sua natureza.'),         -- 23
('Carol Lockwood',      4, 'Mãe de Tyler. Humana que lida com o mundo sobrenatural ao redor.'),                         -- 24
('Tyler Lockwood',      4, 'Filho da família Lockwood. Ativa a maldição do lobisomem e depois se torna híbrido.'),      -- 25
-- Petrova (familia_id = 9)
('Amara',               9, 'A primeira Doppelgänger da linhagem. Mortal imortalizada por Silas, depois a Âncora para o Outro Lado.'), -- 26
('Katerina Petrova',    9, 'Conhecida como Katherine Pierce. Doppelgänger que se tornou vampira para escapar de Klaus.'),            -- 27
('Nadia Petrova',       9, 'Filha de Katerina, tornada vampira ao longo dos séculos à procura da mãe.'),                             -- 28
('Tatia',               9, 'Doppelgänger que viveu no século XI. Seu sangue foi usado no feitiço de Esther.'),                       -- 29
-- Fell (familia_id = 5)
('Meredith Fell',       5, 'Médica de Mystic Falls. Usa sangue de vampiro para salvar pacientes humanos.'),             -- 30
('Logan Fell',          5, 'Jornalista local. Ex-namorado de Jenna, assassinado e reanimado como vampiro.'),            -- 31
-- Donovan (familia_id = 6)
('Matt Donovan',        6, 'Ex-namorado de Elena e amigo do grupo. O humano mais resistente da série.'),                -- 32
('Vicki Donovan',       6, 'Irmã de Matt. Transformada em vampira e logo após assassinada.'),                           -- 33
('Kelly Donovan',       6, 'Mãe de Matt e Vicki. Humana problemática.'),                                                -- 34
-- Caçadores (sem família)
('Alexander',           NULL, 'Caçador da Sociedade dos Cinco. Viveu no século XII.'),                                  -- 35
('Vicente Cruz',        NULL, 'Membro da Sociedade dos Cinco. Caçador sobrenatural.'),                                  -- 36
('Conon',               NULL, 'Membro da Sociedade dos Cinco. Caçador sobrenatural.'),                                  -- 37
('Galen Vaughn',        NULL, 'Caçador da Sociedade dos Cinco que persegue o grupo na ilha.'),                          -- 38
('Connor Jordan',       NULL, 'Caçador da Sociedade dos Cinco que chega a Mystic Falls.'),                              -- 39
-- Sem família
('Qetsiyah',            NULL, 'A Bruxa Original. Criou a cura da imortalidade e os Caçadores para destruir Silas.'),   -- 40
('Silas',               NULL, 'O ser imortal mais antigo. Bruxa que tomou a cura da imortalidade criada por Qetsiyah.'), -- 41
('Alaric Saltzman',     NULL, 'Professor e caçador de vampiros. Morreu e renasceu como Vampiro Original inédito.'),     -- 42
('Isobel Flemming',     NULL, 'Mãe biológica de Elena. Pesquisadora de ocultismo que se tornou vampira.'),              -- 43
('Malachai Parker',     NULL, 'Conhecido como Kai. Bruxa scion da família Parker, líder do Mundo da Prisão.');          -- 44

-- PERSONAGEM → TIPOS
INSERT INTO personagem_tipos (personagem_id, tipo_id) VALUES
-- Damon: Vampiro
(1, 3),
-- Stefan: Vampiro + Doppelgänger
(2, 3),
(2, 7),
-- Elena: Doppelgänger + Vampiro
(3, 7),
(3, 3),
-- Jeremy: Caçador
(4, 8),
-- John: Humano
(5, 1),
-- Jenna: Vampiro
(6, 3),
-- Elizabeth: Humano
(7, 1),
-- Caroline: Vampiro
(8, 3),
-- Bill: Humano
(9, 1),
-- Klaus: Híbrido + Original
(10, 5),
(10, 2),
-- Esther: Bruxa + Original
(11, 6),
(11, 2),
-- Mikael: Vampiro + Caçador
(12, 3),
(12, 8),
-- Freya: Bruxa (vampiro em Legacies, mas em TVD/TO é bruxa)
(13, 6),
-- Finn: Vampiro (Original)
(14, 3),
(14, 2),
-- Elijah: Vampiro (Original)
(15, 3),
(15, 2),
-- Kol: Vampiro (Original)
(16, 3),
(16, 2),
-- Rebekah: Vampiro (Original)
(17, 3),
(17, 2),
-- Henrik: Humano (morreu humano)
(18, 1),
-- Sheila: Bruxa
(19, 6),
-- Abby: Bruxa + Vampiro
(20, 6),
(20, 3),
-- Emily: Bruxa
(21, 6),
-- Bonnie: Bruxa
(22, 6),
-- Richard: Lobisomem
(23, 4),
-- Carol: Humano
(24, 1),
-- Tyler: Lobisomem + Híbrido
(25, 4),
(25, 5),
-- Amara: Doppelgänger (primeira)
(26, 7),
-- Katerina: Doppelgänger + Vampiro
(27, 7),
(27, 3),
-- Nadia: Vampiro
(28, 3),
-- Tatia: Doppelgänger
(29, 7),
-- Meredith: Humano
(30, 1),
-- Logan: Vampiro (depois de morrer)
(31, 3),
-- Matt: Humano
(32, 1),
-- Vicki: Vampiro
(33, 3),
-- Kelly: Humano
(34, 1),
-- Caçadores
(35, 8),
(36, 8),
(37, 8),
(38, 8),
(39, 8),
-- Qetsiyah: Bruxa + (Original no sentido de ser a bruxa original)
(40, 6),
(40, 2),
-- Silas: Bruxa + Original + Doppelgänger (primeiro da linhagem)
(41, 6),
(41, 2),
(41, 7),
-- Alaric: Vampiro
(42, 3),
(42, 2),
-- Isobel: Vampiro
(43, 3),
-- Kai: Bruxa
(44, 6);

-- TIPO → PODERES
INSERT INTO tipo_poderes (tipo_id, poder_id) VALUES
-- Humano → Sem poderes
(1, 1),
-- Original → Hipnose, Super força, Super velocidade, Imortalidade, Cura acelerada
(2, 2),
(2, 3),
(2, 4),
(2, 5),
(2, 6),
-- Vampiro → Hipnose, Super força, Super velocidade, Cura acelerada, Desligar emoções
(3, 2),
(3, 4),
(3, 5),
(3, 6),
(3, 7),
-- Lobisomem → Veneno de lobisomem, Super velocidade, Transformação em lobo, Cura acelerada
(4, 8),
(4, 6),
(4, 9),
(4, 4),
-- Híbrido → Super força, Veneno de lobisomem, Hipnose, Cura acelerada
(5, 5),
(5, 8),
(5, 2),
(5, 4),
-- Bruxa → Magia, Anular força sobrenatural, Ressuscitar mortos
(6, 10),
(6, 11),
(6, 12),
-- Doppelgänger → Sem poderes
(7, 1),
-- Caçador → Super força, Tatuagem da cura
(8, 5),
(8, 13);

-- TIPO → VULNERABILIDADES
INSERT INTO tipo_vulnerabilidades (tipo_id, vulnerabilidade_id) VALUES
-- Humano → Tudo
(1, 1),
-- Original → Verbena, Madeira de carvalho branco, Bruxas
(2, 2),
(2, 3),
(2, 4),
-- Vampiro → Madeira no coração, Mordida de lobisomem, Morte de Caçador, Luz solar, Decapitação, Fogo
(3, 5),
(3, 6),
(3, 7),
(3, 8),
(3, 9),
(3, 10),
-- Lobisomem → Mata-lobos
(4, 11),
-- Híbrido → Verbena, Mata-lobos, Estacas
(5, 2),
(5, 11),
(5, 12),
-- Bruxa → Nenhuma vulnerabilidade especial registrada
-- Doppelgänger → Tudo
(7, 1),
-- Caçador → Tudo
(8, 1);

-- PERSONAGEM → LUGARES
INSERT INTO personagem_lugares (personagem_id, lugar_id) VALUES
-- Damon: Mystic Falls, Mansão Salvatore
(1, 1), (1, 2),
-- Stefan: Mystic Falls, Mansão Salvatore
(2, 1), (2, 2),
-- Elena: Mystic Falls, Casa dos Gilbert
(3, 1), (3, 8),
-- Jeremy: Mystic Falls, Casa dos Gilbert
(4, 1), (4, 8),
-- John: Mystic Falls, Casa dos Gilbert
(5, 1), (5, 8),
-- Jenna: Mystic Falls, Casa dos Gilbert
(6, 1), (6, 8),
-- Elizabeth: Mystic Falls
(7, 1),
-- Caroline: Mystic Falls
(8, 1),
-- Klaus: Mystic Falls, Nova Orleans
(10, 1), (10, 6),
-- Elijah: Mystic Falls, Nova Orleans
(15, 1), (15, 6),
-- Rebekah: Mystic Falls, Nova Orleans
(17, 1), (17, 6),
-- Tyler: Mystic Falls, Mansão Lockwood
(25, 1), (25, 9),
-- Richard: Mystic Falls, Mansão Lockwood
(23, 1), (23, 9),
-- Carol: Mystic Falls, Mansão Lockwood
(24, 1), (24, 9),
-- Bonnie: Mystic Falls, The Other Side
(22, 1), (22, 7),
-- Matt: Mystic Falls, Mystic Grill
(32, 1), (32, 3),
-- Vicki: Mystic Falls, Mystic Grill
(33, 1), (33, 3),
-- Qetsiyah: The Other Side
(40, 7),
-- Silas: Mystic Falls, The Other Side
(41, 1), (41, 7),
-- Katerina: Mystic Falls
(27, 1),
-- Alaric: Mystic Falls, Escola Salvatore
(42, 1), (42, 4);

-- DOPPELGÄNGER → LINHAGENS
INSERT INTO personagem_doppelganger (personagem_id, linhagem_id) VALUES
-- Linhagem de Amara
(26, 1),  -- Amara (primeira)
(29, 1),  -- Tatia
(27, 1),  -- Katerina / Katherine
(3,  1),  -- Elena
-- Linhagem de Silas
(41, 2),  -- Silas (primeiro)
(2,  2);  -- Stefan

-- RELACIONAMENTOS
INSERT INTO relacionamentos (personagem1_id, personagem2_id, tipo_relacao) VALUES
-- Irmãos Salvatore
(1, 2, 'irmão'),
-- Elena e Jeremy: irmãos
(3, 4, 'irmã'),
-- Elena e John: pai biológico
(5, 3, 'pai'),
-- Elena e Jenna: tia
(6, 3, 'tia'),
-- Caroline e Elizabeth: mãe
(7, 8, 'mãe'),
-- Caroline e Bill: pai
(9, 8, 'pai'),
-- Mikaelson: irmãos (Klaus, Elijah, Rebekah, Finn, Kol, Henrik, Freya)
(10, 15, 'irmão'),
(10, 17, 'irmão'),
(10, 14, 'irmão'),
(10, 16, 'irmão'),
(10, 18, 'irmão'),
(10, 13, 'irmão'),
(15, 17, 'irmão'),
(15, 14, 'irmão'),
(15, 16, 'irmão'),
(15, 18, 'irmão'),
(15, 13, 'irmão'),
(17, 14, 'irmã'),
(17, 16, 'irmã'),
(17, 18, 'irmã'),
(17, 13, 'irmã'),
-- Esther: mãe dos Originais
(11, 10, 'mãe'),
(11, 15, 'mãe'),
(11, 17, 'mãe'),
(11, 14, 'mãe'),
(11, 16, 'mãe'),
(11, 18, 'mãe'),
(11, 13, 'mãe'),
-- Mikael: pai dos Originais
(12, 15, 'pai'),
(12, 17, 'pai'),
(12, 14, 'pai'),
(12, 16, 'pai'),
(12, 18, 'pai'),
(12, 13, 'pai'),
-- Klaus e Mikael: inimigos (Klaus é filho ilegítimo)
(10, 12, 'inimigo'),
-- Bonnie e Sheila: neta/avó
(19, 22, 'avó'),
-- Bonnie e Abby: mãe/filha
(20, 22, 'mãe'),
-- Nadia e Katerina: filha/mãe
(27, 28, 'mãe'),
-- Tyler e Richard: pai/filho
(23, 25, 'pai'),
-- Tyler e Carol: mãe/filho
(24, 25, 'mãe'),
-- Matt e Vicki: irmãos
(32, 33, 'irmão'),
-- Matt e Kelly: mãe/filho
(34, 32, 'mãe'),
(34, 33, 'mãe'),
-- Qetsiyah e Silas: inimigos / ex-namorados
(40, 41, 'inimiga'),
-- Damon e Elena: namorados
(1, 3, 'namorado'),
-- Stefan e Elena: ex-namorados
(2, 3, 'ex-namorado'),
-- Caroline e Tyler: namorados
(8, 25, 'namorada'),
-- Elena e Bonnie: melhores amigas
(3, 22, 'melhor amiga'),
-- Elena e Caroline: melhores amigas
(3, 8, 'melhor amiga'),
-- Alaric e Jenna: namorados
(42, 6, 'namorado'),
-- Isobel e John: ex-namorados / pais de Elena
(43, 5, 'ex-namorada'),
-- Isobel e Elena: mãe biológica
(43, 3, 'mãe biológica');
