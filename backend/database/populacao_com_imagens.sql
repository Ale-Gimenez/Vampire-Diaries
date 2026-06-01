-- ============================================================
-- ARQUIVOS (imagens públicas)
-- IDs 1–9    → Famílias
-- IDs 10–17  → Tipos (ícones minimalistas PNG fundo transparente)
-- IDs 18–30  → Poderes (ícones minimalistas PNG fundo transparente)
-- IDs 31–42  → Vulnerabilidades (ícones minimalistas PNG fundo transparente)
-- IDs 43–51  → Lugares
-- IDs 52–53  → Linhagens Doppelgänger
-- IDs 54–63  → Ícones de tipos de relação (relacionamentos)
-- IDs 64–107 → Personagens
-- ============================================================

INSERT INTO arquivos (url_original, caminho_local, nome_original, mime_type, tamanho) VALUES

-- ── FAMÍLIAS ────────────────────────────────────────────────
-- 1 Salvatore
('https://static.wikia.nocookie.net/vampirediaries/images/b/b3/Salvatore_Crest.png', NULL, 'familia_salvatore.png', 'image/png', NULL),
-- 2 Gilbert
('https://static.wikia.nocookie.net/vampirediaries/images/7/7e/GilbertFamily_Crest.png', NULL, 'familia_gilbert.png', 'image/png', NULL),
-- 3 Forbes
('https://static.wikia.nocookie.net/vampirediaries/images/4/43/Forbes_family_crest.png', NULL, 'familia_forbes.png', 'image/png', NULL),
-- 4 Lockwood
('https://static.wikia.nocookie.net/vampirediaries/images/b/b1/Lockwood_crest.png', NULL, 'familia_lockwood.png', 'image/png', NULL),
-- 5 Fell
('https://static.wikia.nocookie.net/vampirediaries/images/f/f5/FellFamily_Crest.png', NULL, 'familia_fell.png', 'image/png', NULL),
-- 6 Donovan
('https://static.wikia.nocookie.net/vampirediaries/images/1/1e/Donovan_family_crest.png', NULL, 'familia_donovan.png', 'image/png', NULL),
-- 7 Mikaelson
('https://static.wikia.nocookie.net/vampirediaries/images/9/91/MikaelsonCrest.png', NULL, 'familia_mikaelson.png', 'image/png', NULL),
-- 8 Bennett
('https://static.wikia.nocookie.net/vampirediaries/images/e/e2/BennettFamily_Crest.png', NULL, 'familia_bennett.png', 'image/png', NULL),
-- 9 Petrova
('https://static.wikia.nocookie.net/vampirediaries/images/5/5b/Petrova_family_crest.png', NULL, 'familia_petrova.png', 'image/png', NULL),

-- ── TIPOS (ícones minimalistas PNG fundo transparente) ──────
-- 10 Humano
('https://cdn-icons-png.flaticon.com/512/1077/1077012.png', NULL, 'tipo_humano.png', 'image/png', NULL),
-- 11 Original
('https://cdn-icons-png.flaticon.com/512/3163/3163398.png', NULL, 'tipo_original.png', 'image/png', NULL),
-- 12 Vampiro
('https://cdn-icons-png.flaticon.com/512/3069/3069172.png', NULL, 'tipo_vampiro.png', 'image/png', NULL),
-- 13 Lobisomem
('https://cdn-icons-png.flaticon.com/512/3163/3163422.png', NULL, 'tipo_lobisomem.png', 'image/png', NULL),
-- 14 Híbrido
('https://cdn-icons-png.flaticon.com/512/2091/2091602.png', NULL, 'tipo_hibrido.png', 'image/png', NULL),
-- 15 Bruxa
('https://cdn-icons-png.flaticon.com/512/3069/3069186.png', NULL, 'tipo_bruxa.png', 'image/png', NULL),
-- 16 Doppelgänger
('https://cdn-icons-png.flaticon.com/512/1534/1534959.png', NULL, 'tipo_doppelganger.png', 'image/png', NULL),
-- 17 Caçador
('https://cdn-icons-png.flaticon.com/512/3176/3176366.png', NULL, 'tipo_cacador.png', 'image/png', NULL),

-- ── PODERES (ícones minimalistas PNG fundo transparente) ────
-- 18 Sem poderes
('https://cdn-icons-png.flaticon.com/512/1077/1077063.png', NULL, 'poder_sem_poderes.png', 'image/png', NULL),
-- 19 Hipnose
('https://cdn-icons-png.flaticon.com/512/2972/2972185.png', NULL, 'poder_hipnose.png', 'image/png', NULL),
-- 20 Imortalidade
('https://cdn-icons-png.flaticon.com/512/2933/2933245.png', NULL, 'poder_imortalidade.png', 'image/png', NULL),
-- 21 Cura acelerada
('https://cdn-icons-png.flaticon.com/512/2966/2966327.png', NULL, 'poder_cura_acelerada.png', 'image/png', NULL),
-- 22 Super força
('https://cdn-icons-png.flaticon.com/512/1864/1864593.png', NULL, 'poder_super_forca.png', 'image/png', NULL),
-- 23 Super velocidade
('https://cdn-icons-png.flaticon.com/512/3163/3163485.png', NULL, 'poder_super_velocidade.png', 'image/png', NULL),
-- 24 Desligar emoções
('https://cdn-icons-png.flaticon.com/512/1791/1791961.png', NULL, 'poder_desligar_emocoes.png', 'image/png', NULL),
-- 25 Veneno de lobisomem
('https://cdn-icons-png.flaticon.com/512/3069/3069177.png', NULL, 'poder_veneno_lobisomem.png', 'image/png', NULL),
-- 26 Transformação em lobo
('https://cdn-icons-png.flaticon.com/512/3163/3163422.png', NULL, 'poder_transformacao_lobo.png', 'image/png', NULL),
-- 27 Magia
('https://cdn-icons-png.flaticon.com/512/3069/3069202.png', NULL, 'poder_magia.png', 'image/png', NULL),
-- 28 Anular força sobrenatural
('https://cdn-icons-png.flaticon.com/512/2972/2972214.png', NULL, 'poder_anular_forca.png', 'image/png', NULL),
-- 29 Ressuscitar mortos
('https://cdn-icons-png.flaticon.com/512/2933/2933253.png', NULL, 'poder_ressuscitar.png', 'image/png', NULL),
-- 30 Tatuagem da cura
('https://cdn-icons-png.flaticon.com/512/3069/3069163.png', NULL, 'poder_tatuagem_cura.png', 'image/png', NULL),

-- ── VULNERABILIDADES (ícones minimalistas PNG fundo transparente) ──
-- 31 Tudo
('https://cdn-icons-png.flaticon.com/512/1828/1828843.png', NULL, 'vuln_tudo.png', 'image/png', NULL),
-- 32 Verbena
('https://cdn-icons-png.flaticon.com/512/2917/2917995.png', NULL, 'vuln_verbena.png', 'image/png', NULL),
-- 33 Madeira de carvalho branco
('https://cdn-icons-png.flaticon.com/512/3069/3069159.png', NULL, 'vuln_carvalho_branco.png', 'image/png', NULL),
-- 34 Bruxas
('https://cdn-icons-png.flaticon.com/512/3069/3069186.png', NULL, 'vuln_bruxas.png', 'image/png', NULL),
-- 35 Madeira no coração
('https://cdn-icons-png.flaticon.com/512/3069/3069155.png', NULL, 'vuln_madeira_coracao.png', 'image/png', NULL),
-- 36 Mordida de lobisomem
('https://cdn-icons-png.flaticon.com/512/3163/3163431.png', NULL, 'vuln_mordida_lobisomem.png', 'image/png', NULL),
-- 37 Morte de Caçador
('https://cdn-icons-png.flaticon.com/512/3176/3176366.png', NULL, 'vuln_morte_cacador.png', 'image/png', NULL),
-- 38 Luz solar
('https://cdn-icons-png.flaticon.com/512/869/869869.png', NULL, 'vuln_luz_solar.png', 'image/png', NULL),
-- 39 Decapitação
('https://cdn-icons-png.flaticon.com/512/2913/2913133.png', NULL, 'vuln_decapitacao.png', 'image/png', NULL),
-- 40 Fogo
('https://cdn-icons-png.flaticon.com/512/785/785116.png', NULL, 'vuln_fogo.png', 'image/png', NULL),
-- 41 Mata-lobos (Acônito)
('https://cdn-icons-png.flaticon.com/512/2917/2917960.png', NULL, 'vuln_mata_lobos.png', 'image/png', NULL),
-- 42 Estacas
('https://cdn-icons-png.flaticon.com/512/3069/3069148.png', NULL, 'vuln_estacas.png', 'image/png', NULL),

-- ── LUGARES ─────────────────────────────────────────────────
-- 43 Mystic Falls
('https://static.wikia.nocookie.net/vampirediaries/images/2/20/Mystic-falls-1x01-town-square.jpg', NULL, 'lugar_mystic_falls.jpg', 'image/jpeg', NULL),
-- 44 Mansão Salvatore
('https://static.wikia.nocookie.net/vampirediaries/images/b/b4/SalvatoreBoarding.jpg', NULL, 'lugar_mansao_salvatore.jpg', 'image/jpeg', NULL),
-- 45 Mystic Grill
('https://static.wikia.nocookie.net/vampirediaries/images/3/38/Mystic-grill.jpg', NULL, 'lugar_mystic_grill.jpg', 'image/jpeg', NULL),
-- 46 Escola Salvatore
('https://static.wikia.nocookie.net/vampirediaries/images/c/c9/Salvatore_School.jpg', NULL, 'lugar_escola_salvatore.jpg', 'image/jpeg', NULL),
-- 47 Tumba dos Vampiros
('https://static.wikia.nocookie.net/vampirediaries/images/e/e1/Tomb.jpg', NULL, 'lugar_tumba_vampiros.jpg', 'image/jpeg', NULL),
-- 48 Nova Orleans
('https://upload.wikimedia.org/wikipedia/commons/thumb/8/8e/New_Orleans_-_Jackson_Square.jpg/320px-New_Orleans_-_Jackson_Square.jpg', NULL, 'lugar_nova_orleans.jpg', 'image/jpeg', NULL),
-- 49 The Other Side
('https://static.wikia.nocookie.net/vampirediaries/images/6/6f/The_Other_Side.jpg', NULL, 'lugar_other_side.jpg', 'image/jpeg', NULL),
-- 50 Casa dos Gilbert
('https://static.wikia.nocookie.net/vampirediaries/images/4/4e/Gilbert_House.jpg', NULL, 'lugar_casa_gilbert.jpg', 'image/jpeg', NULL),
-- 51 Mansão Lockwood
('https://static.wikia.nocookie.net/vampirediaries/images/7/7f/Lockwood_Mansion.jpg', NULL, 'lugar_mansao_lockwood.jpg', 'image/jpeg', NULL),

-- ── LINHAGENS DOPPELGÄNGER ───────────────────────────────────
-- 52 Linhagem de Amara
('https://static.wikia.nocookie.net/vampirediaries/images/5/57/Amara_TVD.jpg', NULL, 'linhagem_amara.jpg', 'image/jpeg', NULL),
-- 53 Linhagem de Silas
('https://static.wikia.nocookie.net/vampirediaries/images/c/c3/Silas_TVD.jpg', NULL, 'linhagem_silas.jpg', 'image/jpeg', NULL),

-- ── RELACIONAMENTOS — ícones minimalistas PNG fundo transparente ──
-- 54 irmão / irmã
('https://cdn-icons-png.flaticon.com/512/681/681494.png', NULL, 'relacao_irmao.png', 'image/png', NULL),
-- 55 namorado / namorada
('https://cdn-icons-png.flaticon.com/512/3001/3001793.png', NULL, 'relacao_namorado.png', 'image/png', NULL),
-- 56 ex-namorado / ex-namorada
('https://cdn-icons-png.flaticon.com/512/1791/1791330.png', NULL, 'relacao_ex_namorado.png', 'image/png', NULL),
-- 57 pai
('https://cdn-icons-png.flaticon.com/512/4128/4128176.png', NULL, 'relacao_pai.png', 'image/png', NULL),
-- 58 mãe
('https://cdn-icons-png.flaticon.com/512/4128/4128349.png', NULL, 'relacao_mae.png', 'image/png', NULL),
-- 59 tia
('https://cdn-icons-png.flaticon.com/512/4128/4128267.png', NULL, 'relacao_tia.png', 'image/png', NULL),
-- 60 avó
('https://cdn-icons-png.flaticon.com/512/4128/4128298.png', NULL, 'relacao_avo.png', 'image/png', NULL),
-- 61 inimigo / inimiga
('https://cdn-icons-png.flaticon.com/512/1828/1828665.png', NULL, 'relacao_inimigo.png', 'image/png', NULL),
-- 62 melhor amiga
('https://cdn-icons-png.flaticon.com/512/3135/3135715.png', NULL, 'relacao_melhor_amiga.png', 'image/png', NULL),
-- 63 mãe biológica
('https://cdn-icons-png.flaticon.com/512/4128/4128349.png', NULL, 'relacao_mae_biologica.png', 'image/png', NULL),

-- ── PERSONAGENS ──────────────────────────────────────────────
-- 64 Damon Salvatore
('https://static.wikia.nocookie.net/vampirediaries/images/7/73/Damon-Salvatore-Season-5.jpg', NULL, 'personagem_damon_salvatore.jpg', 'image/jpeg', NULL),
-- 65 Stefan Salvatore
('https://static.wikia.nocookie.net/vampirediaries/images/3/3e/Stefan-Salvatore-Season-5.jpg', NULL, 'personagem_stefan_salvatore.jpg', 'image/jpeg', NULL),
-- 66 Elena Gilbert
('https://static.wikia.nocookie.net/vampirediaries/images/5/52/Elena_Gilbert_Season_4.jpg', NULL, 'personagem_elena_gilbert.jpg', 'image/jpeg', NULL),
-- 67 Jeremy Gilbert
('https://static.wikia.nocookie.net/vampirediaries/images/1/17/Jeremy-Gilbert-Season-4.jpg', NULL, 'personagem_jeremy_gilbert.jpg', 'image/jpeg', NULL),
-- 68 John Gilbert
('https://static.wikia.nocookie.net/vampirediaries/images/b/b8/John_Gilbert_TVD.jpg', NULL, 'personagem_john_gilbert.jpg', 'image/jpeg', NULL),
-- 69 Jenna Sommers
('https://static.wikia.nocookie.net/vampirediaries/images/4/48/Jenna_Sommers_TVD.jpg', NULL, 'personagem_jenna_sommers.jpg', 'image/jpeg', NULL),
-- 70 Elizabeth Forbes
('https://static.wikia.nocookie.net/vampirediaries/images/9/9e/Liz-Forbes-Season-6.jpg', NULL, 'personagem_elizabeth_forbes.jpg', 'image/jpeg', NULL),
-- 71 Caroline Forbes
('https://static.wikia.nocookie.net/vampirediaries/images/4/4f/Caroline_Forbes_Season_8.jpg', NULL, 'personagem_caroline_forbes.jpg', 'image/jpeg', NULL),
-- 72 Bill Forbes
('https://static.wikia.nocookie.net/vampirediaries/images/d/d4/Bill_Forbes_TVD.jpg', NULL, 'personagem_bill_forbes.jpg', 'image/jpeg', NULL),
-- 73 Klaus Mikaelson
('https://static.wikia.nocookie.net/vampirediaries/images/5/52/Klaus_Mikaelson_TO_S5.jpg', NULL, 'personagem_klaus_mikaelson.jpg', 'image/jpeg', NULL),
-- 74 Esther Mikaelson
('https://static.wikia.nocookie.net/vampirediaries/images/8/88/Esther_Mikaelson_TVD.jpg', NULL, 'personagem_esther_mikaelson.jpg', 'image/jpeg', NULL),
-- 75 Mikael Mikaelson
('https://static.wikia.nocookie.net/vampirediaries/images/2/2b/Mikael_TVD.jpg', NULL, 'personagem_mikael_mikaelson.jpg', 'image/jpeg', NULL),
-- 76 Freya Mikaelson
('https://static.wikia.nocookie.net/vampirediaries/images/a/a6/Freya_Mikaelson_TO_S3.jpg', NULL, 'personagem_freya_mikaelson.jpg', 'image/jpeg', NULL),
-- 77 Finn Mikaelson
('https://static.wikia.nocookie.net/vampirediaries/images/a/a2/Finn_Mikaelson_TVD.jpg', NULL, 'personagem_finn_mikaelson.jpg', 'image/jpeg', NULL),
-- 78 Elijah Mikaelson
('https://static.wikia.nocookie.net/vampirediaries/images/9/9e/Elijah_Mikaelson_TO_S5.jpg', NULL, 'personagem_elijah_mikaelson.jpg', 'image/jpeg', NULL),
-- 79 Kol Mikaelson
('https://static.wikia.nocookie.net/vampirediaries/images/b/ba/Kol_Mikaelson_TVD_S4.jpg', NULL, 'personagem_kol_mikaelson.jpg', 'image/jpeg', NULL),
-- 80 Rebekah Mikaelson
('https://static.wikia.nocookie.net/vampirediaries/images/3/3a/Rebekah_Mikaelson_TVD_S4.jpg', NULL, 'personagem_rebekah_mikaelson.jpg', 'image/jpeg', NULL),
-- 81 Henrik Mikaelson
('https://static.wikia.nocookie.net/vampirediaries/images/8/84/Henrik_Mikaelson_TVD.jpg', NULL, 'personagem_henrik_mikaelson.jpg', 'image/jpeg', NULL),
-- 82 Sheila Bennett
('https://static.wikia.nocookie.net/vampirediaries/images/f/f3/Sheila_Bennett_TVD.jpg', NULL, 'personagem_sheila_bennett.jpg', 'image/jpeg', NULL),
-- 83 Abby Bennett
('https://static.wikia.nocookie.net/vampirediaries/images/a/a0/Abby_Bennett_TVD.jpg', NULL, 'personagem_abby_bennett.jpg', 'image/jpeg', NULL),
-- 84 Emily Bennett
('https://static.wikia.nocookie.net/vampirediaries/images/6/6e/Emily_Bennett_TVD.jpg', NULL, 'personagem_emily_bennett.jpg', 'image/jpeg', NULL),
-- 85 Bonnie Bennett
('https://static.wikia.nocookie.net/vampirediaries/images/5/5f/Bonnie_Bennett_Season_8.jpg', NULL, 'personagem_bonnie_bennett.jpg', 'image/jpeg', NULL),
-- 86 Richard Lockwood
('https://static.wikia.nocookie.net/vampirediaries/images/9/92/Richard_Lockwood_TVD.jpg', NULL, 'personagem_richard_lockwood.jpg', 'image/jpeg', NULL),
-- 87 Carol Lockwood
('https://static.wikia.nocookie.net/vampirediaries/images/4/4e/Carol_Lockwood_TVD.jpg', NULL, 'personagem_carol_lockwood.jpg', 'image/jpeg', NULL),
-- 88 Tyler Lockwood
('https://static.wikia.nocookie.net/vampirediaries/images/7/74/Tyler_Lockwood_Season_5.jpg', NULL, 'personagem_tyler_lockwood.jpg', 'image/jpeg', NULL),
-- 89 Amara
('https://static.wikia.nocookie.net/vampirediaries/images/5/57/Amara_TVD.jpg', NULL, 'personagem_amara.jpg', 'image/jpeg', NULL),
-- 90 Katerina Petrova
('https://static.wikia.nocookie.net/vampirediaries/images/2/2b/Katherine_Pierce_Season_5.jpg', NULL, 'personagem_katerina_petrova.jpg', 'image/jpeg', NULL),
-- 91 Nadia Petrova
('https://static.wikia.nocookie.net/vampirediaries/images/d/d7/Nadia_Petrova_TVD.jpg', NULL, 'personagem_nadia_petrova.jpg', 'image/jpeg', NULL),
-- 92 Tatia
('https://static.wikia.nocookie.net/vampirediaries/images/4/43/Tatia_TVD.jpg', NULL, 'personagem_tatia.jpg', 'image/jpeg', NULL),
-- 93 Meredith Fell
('https://static.wikia.nocookie.net/vampirediaries/images/6/6c/Meredith_Fell_TVD.jpg', NULL, 'personagem_meredith_fell.jpg', 'image/jpeg', NULL),
-- 94 Logan Fell
('https://static.wikia.nocookie.net/vampirediaries/images/1/1a/Logan_Fell_TVD.jpg', NULL, 'personagem_logan_fell.jpg', 'image/jpeg', NULL),
-- 95 Matt Donovan
('https://static.wikia.nocookie.net/vampirediaries/images/f/f2/Matt_Donovan_Season_8.jpg', NULL, 'personagem_matt_donovan.jpg', 'image/jpeg', NULL),
-- 96 Vicki Donovan
('https://static.wikia.nocookie.net/vampirediaries/images/f/f7/Vicki_Donovan_TVD.jpg', NULL, 'personagem_vicki_donovan.jpg', 'image/jpeg', NULL),
-- 97 Kelly Donovan
('https://static.wikia.nocookie.net/vampirediaries/images/3/38/Kelly_Donovan_TVD.jpg', NULL, 'personagem_kelly_donovan.jpg', 'image/jpeg', NULL),
-- 98 Alexander
('https://static.wikia.nocookie.net/vampirediaries/images/a/a5/Alexander_Hunter_TVD.jpg', NULL, 'personagem_alexander.jpg', 'image/jpeg', NULL),
-- 99 Vicente Cruz
('https://static.wikia.nocookie.net/vampirediaries/images/8/82/Vicente_Cruz_TVD.jpg', NULL, 'personagem_vicente_cruz.jpg', 'image/jpeg', NULL),
-- 100 Conon
('https://static.wikia.nocookie.net/vampirediaries/images/c/c2/Conon_TVD.jpg', NULL, 'personagem_conon.jpg', 'image/jpeg', NULL),
-- 101 Galen Vaughn
('https://static.wikia.nocookie.net/vampirediaries/images/7/7c/Galen_Vaughn_TVD.jpg', NULL, 'personagem_galen_vaughn.jpg', 'image/jpeg', NULL),
-- 102 Connor Jordan
('https://static.wikia.nocookie.net/vampirediaries/images/5/51/Connor_Jordan_TVD.jpg', NULL, 'personagem_connor_jordan.jpg', 'image/jpeg', NULL),
-- 103 Qetsiyah
('https://static.wikia.nocookie.net/vampirediaries/images/3/38/Qetsiyah_TVD.jpg', NULL, 'personagem_qetsiyah.jpg', 'image/jpeg', NULL),
-- 104 Silas
('https://static.wikia.nocookie.net/vampirediaries/images/c/c3/Silas_TVD.jpg', NULL, 'personagem_silas.jpg', 'image/jpeg', NULL),
-- 105 Alaric Saltzman
('https://static.wikia.nocookie.net/vampirediaries/images/6/6b/Alaric_Saltzman_Season_7.jpg', NULL, 'personagem_alaric_saltzman.jpg', 'image/jpeg', NULL),
-- 106 Isobel Flemming
('https://static.wikia.nocookie.net/vampirediaries/images/7/73/Isobel_Flemming_TVD.jpg', NULL, 'personagem_isobel_flemming.jpg', 'image/jpeg', NULL),
-- 107 Malachai Parker (Kai)
('https://static.wikia.nocookie.net/vampirediaries/images/1/19/Kai_Parker_TVD.jpg', NULL, 'personagem_kai_parker.jpg', 'image/jpeg', NULL);


-- ============================================================
-- FAMÍLIAS
-- ============================================================
INSERT INTO familias (nome, arquivo_id) VALUES
('Salvatore',  1),
('Gilbert',    2),
('Forbes',     3),
('Lockwood',   4),
('Fell',       5),
('Donovan',    6),
('Mikaelson',  7),
('Bennett',    8),
('Petrova',    9);


-- ============================================================
-- TIPOS
-- ============================================================
INSERT INTO tipos (nome, historia_origem, arquivo_id) VALUES
('Humano',       'Nascem de forma natural, sem poderes sobrenaturais.',                                                                                                                                                                 10),
('Original',     'Esther Mikaelson (Bruxa Original) lançou um feitiço em sua família para que ninguém morresse, transformando todos em seres místicos imortais — os primeiros vampiros.',                                               11),
('Vampiro',      'Para se tornar vampiro é preciso beber sangue de vampiro e morrer com esse sangue no organismo, completando a transição ao se alimentar de sangue humano.',                                                           12),
('Lobisomem',    'A maldição do lobisomem é hereditária, mas permanece dormente até que o portador mate um humano, ativando a transformação.',                                                                                          13),
('Híbrido',      'Para se tornar um Híbrido é necessário ser lobisomem ou vampiro. Com o sangue de Klaus (Híbrido Original) a transição começa, mas só é completada ao consumir o sangue de um Doppelgänger humano vivo.',             14),
('Bruxa',        'O dom da bruxaria é hereditário, passado de geração em geração através de linhagens de bruxas.',                                                                                                                     15),
('Doppelgänger', 'Gêmeos místicos que surgem ao longo dos séculos como cópias de uma mesma alma. Não possuem poderes sobrenaturais próprios, mas seu sangue é essencial para rituais de grande importância.',                          16),
('Caçador',      'Os Caçadores foram criados pela Bruxa Original Qetsiyah através de um feitiço, com o objetivo de rastrear e matar Silas usando a cura que ela havia criado.',                                                        17);


-- ============================================================
-- PODERES
-- ============================================================
INSERT INTO poderes (nome, descricao, arquivo_id) VALUES
('Sem poderes',               'Sem habilidades sobrenaturais.',                                                                18),
('Hipnose',                   'Capacidade de controlar e influenciar a mente de outras pessoas.',                              19),
('Imortalidade',              'Resistência à morte por causas naturais; existência indefinida.',                               20),
('Cura acelerada',            'Recuperação rápida de ferimentos e doenças.',                                                   21),
('Super força',               'Força física muito superior à humana.',                                                         22),
('Super velocidade',          'Velocidade de movimento muito superior à humana.',                                              23),
('Desligar emoções',          'Capacidade de suprimir completamente os próprios sentimentos e emoções.',                       24),
('Veneno de lobisomem',       'Mordida venenosa que é fatal para vampiros, exceto Originais.',                                 25),
('Transformação em lobo',     'Capacidade de se transformar em lobo, especialmente durante a lua cheia.',                      26),
('Magia',                     'Manipulação de forças sobrenaturais para lançar feitiços, rituais e encantamentos.',            27),
('Anular força sobrenatural', 'Capacidade de neutralizar os poderes de vampiros, lobisomens e outros seres.',                  28),
('Ressuscitar mortos',        'Capacidade de trazer de volta à vida seres que morreram.',                                      29),
('Tatuagem da cura',          'Tatuagem sobrenatural no corpo do Caçador que funciona como mapa levando até a cura de Silas.', 30);


-- ============================================================
-- VULNERABILIDADES
-- ============================================================
INSERT INTO vulnerabilidades (nome, descricao, arquivo_id) VALUES
('Tudo',                       'Suscetível a todas as formas de dano, como qualquer ser humano normal.',                           31),
('Verbena',                    'A planta Verbena enfraquece vampiros e Originais ao contato, impedindo a hipnose e causando dor.', 32),
('Madeira de carvalho branco', 'A única madeira capaz de matar um Original permanentemente.',                                      33),
('Bruxas',                     'Feitiços e magia de bruxas podem enfraquecer ou matar Originais.',                                 34),
('Madeira no coração',         'Qualquer estaca de madeira cravada no coração mata um vampiro.',                                   35),
('Mordida de lobisomem',       'O veneno da mordida de lobisomem é fatal para vampiros, causando alucinações e morte lenta.',      36),
('Morte de Caçador',           'Matar um Caçador amaldiçoa o vampiro responsável com alucinações e impulso suicida.',              37),
('Luz solar',                  'A exposição direta ao sol queima e pode matar vampiros que não usem anel de bruxaria.',            38),
('Decapitação',                'Separar a cabeça do corpo mata o vampiro permanentemente.',                                        39),
('Fogo',                       'Fogo causa dano severo e pode matar vampiros.',                                                    40),
('Mata-lobos (Acônito)',       'A planta Acônito (Aconitum), conhecida como Mata-lobos, é venenosa e enfraquece lobisomens e híbridos.', 41),
('Estacas',                    'Estacas de madeira cravadas no coração desativam um híbrido ou o matam.',                         42);


-- ============================================================
-- LUGARES
-- ============================================================
INSERT INTO lugares (nome, descricao, arquivo_id) VALUES
('Mystic Falls',       'Cidade fictícia da Virgínia onde se passa a maior parte da série. Lar de humanos, vampiros, lobisomens e bruxas.',  43),
('Mansão Salvatore',   'Residência dos irmãos Damon e Stefan Salvatore. Um dos locais centrais da série.',                                  44),
('Mystic Grill',       'Restaurante e bar local de Mystic Falls, ponto de encontro dos personagens.',                                       45),
('Escola Salvatore',   'Escola fundada pelos Salvatores para acolher jovens com habilidades sobrenaturais.',                                46),
('Tumba dos Vampiros', 'Câmara subterrânea selada por um feitiço onde vampiros foram aprisionados por décadas.',                            47),
('Nova Orleans',       'Cidade conhecida como a Cidade dos Originais, cenário principal de The Originals.',                                 48),
('The Other Side',     'Plano sobrenatural para onde os seres místicos vão após a morte, uma espécie de limbo.',                            49),
('Casa dos Gilbert',   'Residência da família Gilbert em Mystic Falls, lar de Elena e Jeremy.',                                             50),
('Mansão Lockwood',    'Propriedade da família Lockwood em Mystic Falls, lar de Tyler e sua família.',                                      51);


-- ============================================================
-- LINHAGENS DOPPELGÄNGER
-- ============================================================
INSERT INTO linhagens_doppelganger (nome, arquivo_id) VALUES
('Linhagem de Amara', 52),
('Linhagem de Silas', 53);


-- ============================================================
-- PERSONAGENS
-- ============================================================
INSERT INTO personagens (nome, familia_id, descricao, arquivo_id) VALUES
-- Salvatore (familia_id = 1)
('Damon Salvatore',     1, 'Vampiro carismático e impulsivo. Irmão mais velho de Stefan.',                                               64),  -- 1
('Stefan Salvatore',    1, 'Vampiro compassivo com batalhas internas. Irmão mais novo de Damon.',                                        65),  -- 2
-- Gilbert (familia_id = 2)
('Elena Gilbert',       2, 'Protagonista da série. Doppelgänger de Katerina Petrova, depois se torna vampira.',                         66),  -- 3
('Jeremy Gilbert',      2, 'Irmão de Elena. Torna-se Caçador sobrenatural.',                                                            67),  -- 4
('John Gilbert',        2, 'Tio e pai biológico de Elena. Caçador de vampiros humano.',                                                  68),  -- 5
('Jenna Sommers',       2, 'Tia e tutora de Elena e Jeremy. Tornada vampira involuntariamente.',                                         69),  -- 6
-- Forbes (familia_id = 3)
('Elizabeth Forbes',    3, 'Xerife de Mystic Falls e mãe de Caroline. Humana que conhece os segredos sobrenaturais.',                    70),  -- 7
('Caroline Forbes',     3, 'Melhor amiga de Elena. Torna-se vampira e uma das personagens mais queridas da série.',                      71),  -- 8
('Bill Forbes',         3, 'Pai de Caroline. Humano que treinou a si mesmo para resistir à hipnose.',                                    72),  -- 9
-- Mikaelson (familia_id = 7)
('Klaus Mikaelson',     7, 'Original Híbrido. Antagonista central e um dos personagens mais complexos da série.',                        73),  -- 10
('Esther Mikaelson',    7, 'A Bruxa Original. Criou os Originais com seu feitiço e mais tarde tentou destruí-los.',                      74),  -- 11
('Mikael Mikaelson',    7, 'Pai dos Originais. Vampiro e Caçador de vampiros, inclusive de seus próprios filhos.',                       75),  -- 12
('Freya Mikaelson',     7, 'Filha mais velha de Esther e Mikael. Bruxa extremamente poderosa.',                                          76),  -- 13
('Finn Mikaelson',      7, 'Original fiel à mãe Esther, que queria a destruição dos filhos.',                                            77),  -- 14
('Elijah Mikaelson',    7, 'Original honrado e nobre. Irmão mais confiável e justo da família.',                                         78),  -- 15
('Kol Mikaelson',       7, 'Original impulsivo e perigoso. Gosta do caos.',                                                              79),  -- 16
('Rebekah Mikaelson',   7, 'Original que sonha em ter uma vida humana normal.',                                                          80),  -- 17
('Henrik Mikaelson',    7, 'Irmão mais novo dos Originais. Morreu atacado por lobisomens, motivando a criação dos vampiros.',            81),  -- 18
-- Bennett (familia_id = 8)
('Sheila Bennett',      8, 'Avó de Bonnie. Bruxa poderosa que protegeu Mystic Falls.',                                                   82),  -- 19
('Abby Bennett',        8, 'Mãe de Bonnie. Bruxa que perdeu seus poderes e depois se torna vampira.',                                    83),  -- 20
('Emily Bennett',       8, 'Ancestral da família Bennett. Bruxa que serviu Katherine no século XIX.',                                     84),  -- 21
('Bonnie Bennett',      8, 'Melhor amiga de Elena. Bruxa jovem e poderosa que faz grandes sacrifícios.',                                  85),  -- 22
-- Lockwood (familia_id = 4)
('Richard Lockwood',    4, 'Prefeito de Mystic Falls e pai de Tyler. Lobisomem que desconhecia sua natureza.',                           86),  -- 23
('Carol Lockwood',      4, 'Mãe de Tyler. Humana que lida com o mundo sobrenatural ao redor.',                                           87),  -- 24
('Tyler Lockwood',      4, 'Filho da família Lockwood. Ativa a maldição do lobisomem e depois se torna híbrido.',                        88),  -- 25
-- Petrova (familia_id = 9)
('Amara',               9, 'A primeira Doppelgänger da linhagem. Mortal imortalizada por Silas, depois a Âncora para o Outro Lado.',     89),  -- 26
('Katerina Petrova',    9, 'Conhecida como Katherine Pierce. Doppelgänger que se tornou vampira para escapar de Klaus.',                  90),  -- 27
('Nadia Petrova',       9, 'Filha de Katerina, tornada vampira ao longo dos séculos à procura da mãe.',                                  91),  -- 28
('Tatia',               9, 'Doppelgänger que viveu no século XI. Seu sangue foi usado no feitiço de Esther.',                            92),  -- 29
-- Fell (familia_id = 5)
('Meredith Fell',       5, 'Médica de Mystic Falls. Usa sangue de vampiro para salvar pacientes humanos.',                               93),  -- 30
('Logan Fell',          5, 'Jornalista local. Ex-namorado de Jenna, assassinado e reanimado como vampiro.',                              94),  -- 31
-- Donovan (familia_id = 6)
('Matt Donovan',        6, 'Ex-namorado de Elena e amigo do grupo. O humano mais resistente da série.',                                  95),  -- 32
('Vicki Donovan',       6, 'Irmã de Matt. Transformada em vampira e logo após assassinada.',                                             96),  -- 33
('Kelly Donovan',       6, 'Mãe de Matt e Vicki. Humana problemática.',                                                                  97),  -- 34
-- Caçadores (sem família)
('Alexander',           NULL, 'Caçador da Sociedade dos Cinco. Viveu no século XII.',                                                    98),  -- 35
('Vicente Cruz',        NULL, 'Membro da Sociedade dos Cinco. Caçador sobrenatural.',                                                    99),  -- 36
('Conon',               NULL, 'Membro da Sociedade dos Cinco. Caçador sobrenatural.',                                                   100),  -- 37
('Galen Vaughn',        NULL, 'Caçador da Sociedade dos Cinco que persegue o grupo na ilha.',                                           101),  -- 38
('Connor Jordan',       NULL, 'Caçador da Sociedade dos Cinco que chega a Mystic Falls.',                                               102),  -- 39
-- Sem família
('Qetsiyah',            NULL, 'A Bruxa Original. Criou a cura da imortalidade e os Caçadores para destruir Silas.',                     103),  -- 40
('Silas',               NULL, 'O ser imortal mais antigo. Bruxa que tomou a cura da imortalidade criada por Qetsiyah.',                 104),  -- 41
('Alaric Saltzman',     NULL, 'Professor e caçador de vampiros. Morreu e renasceu como Vampiro Original inédito.',                      105),  -- 42
('Isobel Flemming',     NULL, 'Mãe biológica de Elena. Pesquisadora de ocultismo que se tornou vampira.',                               106),  -- 43
('Malachai Parker',     NULL, 'Conhecido como Kai. Bruxa scion da família Parker, líder do Mundo da Prisão.',                           107);  -- 44


-- ============================================================
-- PERSONAGEM → TIPOS  (sem alteração)
-- ============================================================
INSERT INTO personagem_tipos (personagem_id, tipo_id) VALUES
(1, 3),
(2, 3), (2, 7),
(3, 7), (3, 3),
(4, 8),
(5, 1),
(6, 3),
(7, 1),
(8, 3),
(9, 1),
(10, 5), (10, 2),
(11, 6), (11, 2),
(12, 3), (12, 8),
(13, 6),
(14, 3), (14, 2),
(15, 3), (15, 2),
(16, 3), (16, 2),
(17, 3), (17, 2),
(18, 1),
(19, 6),
(20, 6), (20, 3),
(21, 6),
(22, 6),
(23, 4),
(24, 1),
(25, 4), (25, 5),
(26, 7),
(27, 7), (27, 3),
(28, 3),
(29, 7),
(30, 1),
(31, 3),
(32, 1),
(33, 3),
(34, 1),
(35, 8), (36, 8), (37, 8), (38, 8), (39, 8),
(40, 6), (40, 2),
(41, 6), (41, 2), (41, 7),
(42, 3), (42, 2),
(43, 3),
(44, 6);


-- ============================================================
-- TIPO → PODERES  (sem alteração)
-- ============================================================
INSERT INTO tipo_poderes (tipo_id, poder_id) VALUES
(1, 1),
(2, 2), (2, 3), (2, 4), (2, 5), (2, 6),
(3, 2), (3, 4), (3, 5), (3, 6), (3, 7),
(4, 8), (4, 6), (4, 9), (4, 4),
(5, 5), (5, 8), (5, 2), (5, 4),
(6, 10), (6, 11), (6, 12),
(7, 1),
(8, 5), (8, 13);


-- ============================================================
-- TIPO → VULNERABILIDADES  (sem alteração)
-- ============================================================
INSERT INTO tipo_vulnerabilidades (tipo_id, vulnerabilidade_id) VALUES
(1, 1),
(2, 2), (2, 3), (2, 4),
(3, 5), (3, 6), (3, 7), (3, 8), (3, 9), (3, 10),
(4, 11),
(5, 2), (5, 11), (5, 12),
(7, 1),
(8, 1);


-- ============================================================
-- PERSONAGEM → LUGARES  (sem alteração)
-- ============================================================
INSERT INTO personagem_lugares (personagem_id, lugar_id) VALUES
(1, 1), (1, 2),
(2, 1), (2, 2),
(3, 1), (3, 8),
(4, 1), (4, 8),
(5, 1), (5, 8),
(6, 1), (6, 8),
(7, 1),
(8, 1),
(10, 1), (10, 6),
(15, 1), (15, 6),
(17, 1), (17, 6),
(25, 1), (25, 9),
(23, 1), (23, 9),
(24, 1), (24, 9),
(22, 1), (22, 7),
(32, 1), (32, 3),
(33, 1), (33, 3),
(40, 7),
(41, 1), (41, 7),
(27, 1),
(42, 1), (42, 4);


-- ============================================================
-- DOPPELGÄNGER → LINHAGENS  (sem alteração)
-- ============================================================
INSERT INTO personagem_doppelganger (personagem_id, linhagem_id) VALUES
(26, 1),
(29, 1),
(27, 1),
(3,  1),
(41, 2),
(2,  2);


-- ============================================================
-- RELACIONAMENTOS — com arquivo_id por tipo de relação
-- ============================================================
-- Mapeamento de tipo_relacao → arquivo_id:
--   irmão / irmã              → 54
--   namorado / namorada       → 55
--   ex-namorado / ex-namorada → 56
--   pai                       → 57
--   mãe                       → 58
--   tia                       → 59
--   avó                       → 60
--   inimigo / inimiga         → 61
--   melhor amiga              → 62
--   mãe biológica             → 63
INSERT INTO relacionamentos (personagem1_id, personagem2_id, tipo_relacao, arquivo_id) VALUES
-- Irmãos Salvatore
(1,  2,  'irmão',          54),
-- Elena e Jeremy: irmãos
(3,  4,  'irmã',           54),
-- Elena e John: pai biológico
(5,  3,  'pai',            57),
-- Elena e Jenna: tia
(6,  3,  'tia',            59),
-- Caroline e Elizabeth: mãe
(7,  8,  'mãe',            58),
-- Caroline e Bill: pai
(9,  8,  'pai',            57),
-- Mikaelson: irmãos
(10, 15, 'irmão',          54),
(10, 17, 'irmão',          54),
(10, 14, 'irmão',          54),
(10, 16, 'irmão',          54),
(10, 18, 'irmão',          54),
(10, 13, 'irmão',          54),
(15, 17, 'irmão',          54),
(15, 14, 'irmão',          54),
(15, 16, 'irmão',          54),
(15, 18, 'irmão',          54),
(15, 13, 'irmão',          54),
(17, 14, 'irmã',           54),
(17, 16, 'irmã',           54),
(17, 18, 'irmã',           54),
(17, 13, 'irmã',           54),
-- Esther: mãe dos Originais
(11, 10, 'mãe',            58),
(11, 15, 'mãe',            58),
(11, 17, 'mãe',            58),
(11, 14, 'mãe',            58),
(11, 16, 'mãe',            58),
(11, 18, 'mãe',            58),
(11, 13, 'mãe',            58),
-- Mikael: pai dos Originais
(12, 15, 'pai',            57),
(12, 17, 'pai',            57),
(12, 14, 'pai',            57),
(12, 16, 'pai',            57),
(12, 18, 'pai',            57),
(12, 13, 'pai',            57),
-- Klaus e Mikael: inimigos
(10, 12, 'inimigo',        61),
-- Bonnie e Sheila: neta/avó
(19, 22, 'avó',            60),
-- Bonnie e Abby: mãe/filha
(20, 22, 'mãe',            58),
-- Nadia e Katerina: mãe/filha
(27, 28, 'mãe',            58),
-- Tyler e Richard: pai/filho
(23, 25, 'pai',            57),
-- Tyler e Carol: mãe/filho
(24, 25, 'mãe',            58),
-- Matt e Vicki: irmãos
(32, 33, 'irmão',          54),
-- Matt e Kelly: mãe/filho
(34, 32, 'mãe',            58),
(34, 33, 'mãe',            58),
-- Qetsiyah e Silas: inimigos / ex-namorados
(40, 41, 'inimiga',        61),
-- Damon e Elena: namorados
(1,  3,  'namorado',       55),
-- Stefan e Elena: ex-namorados
(2,  3,  'ex-namorado',    56),
-- Caroline e Tyler: namorados
(8,  25, 'namorada',       55),
-- Elena e Bonnie: melhores amigas
(3,  22, 'melhor amiga',   62),
-- Elena e Caroline: melhores amigas
(3,  8,  'melhor amiga',   62),
-- Alaric e Jenna: namorados
(42, 6,  'namorado',       55),
-- Isobel e John: ex-namorados / pais de Elena
(43, 5,  'ex-namorada',    56),
-- Isobel e Elena: mãe biológica
(43, 3,  'mãe biológica',  63);
