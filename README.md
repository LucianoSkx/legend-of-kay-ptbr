# Legend of Kay Anniversary — Tradução pt-BR

[![Release](https://img.shields.io/github/v/release/LucianoSkx/legend-of-kay-ptbr)](https://github.com/LucianoSkx/legend-of-kay-ptbr/releases/latest)
![Windows](https://img.shields.io/badge/Windows-suportado-0078D6)
![Linux](https://img.shields.io/badge/Linux-suportado-FCC624)
![Python](https://img.shields.io/badge/Python-%3E%3D3.8-3776AB)

Tradução completa para português brasileiro, feita por fãs, de **Legend of Kay Anniversary** (Steam, app 313810): diálogos, legendas das cutscenes — incluindo a narração dos vídeos de abertura e final —, menus, itens, missões, dicas e créditos.

A dublagem continua nos idiomas originais (inglês, alemão, francês, espanhol e italiano); as legendas acompanham em português.

## Índice

- [O que está traduzido](#o-que-está-traduzido)
- [Requisitos](#requisitos)
- [Instalação rápida](#instalação-rápida)
- [Configuração de idiomas (leia!)](#configuração-de-idiomas)
- [Como desfazer](#como-desfazer-voltar-ao-original)
- [Problemas comuns](#problemas-comuns)
- [O que tem neste repositório](#o-que-tem-neste-repositório)
- [Detalhes técnicos](#detalhes-técnicos)
- [Créditos e aviso legal](#créditos-e-aviso-legal)

## O que está traduzido

- **2.651 textos** do jogo: falas de diálogos, nomes de lugares e missões, itens, tutoriais, menus, telas de save/load e créditos finais.
- **157 falas** da narração das cutscenes em vídeo (abertura, encerramento e intermissões entre capítulos).
- Ortografia e concordância revisadas (inclusive masculino/feminino de cada personagem), com os termos do jogo mantidos consistentes:

| Termo original | Tradução |
|---|---|
| The Way | O Caminho |
| Cat Statues | Estátuas de Gato |
| Frog Head Amulet | Amuleto de Cabeça de Rã |
| Jinglers / coins | Moedas de cobre / de jade |
| Berserk Potion | Poção Berserk |
| Save points | Pontos de salvamento |

## Requisitos

| Item | Detalhes |
|---|---|
| Jogo | *Legend of Kay Anniversary* instalado pela [Steam](https://store.steampowered.com/app/313810/) (app 313810) |
| Python | 3.8 ou superior — em [python.org](https://www.python.org/downloads/) para Windows; no Linux/macOS costuma já vir instalado |
| Espaço em disco | ~9 GB livres na unidade do jogo durante a instalação (backup + temporário; o temporário é apagado no fim) |

> Este pacote **não contém arquivos do jogo**. Ele traz apenas os textos traduzidos e um instalador que os aplica na sua cópia local, com backup automático do arquivo original.

## Instalação rápida

1. Feche o jogo.
2. Baixe o zip da [release mais recente](https://github.com/LucianoSkx/legend-of-kay-ptbr/releases/latest) e extraia em qualquer pasta.
3. Instale:
   - **Windows:** clique duas vezes em `instalar_windows.bat`
   - **Linux / macOS:** abra um terminal na pasta e rode `python3 instalar.py`

O instalador procura o jogo nas pastas padrão da Steam (Windows, Linux e macOS). Se não encontrar, passe o caminho completo do arquivo do jogo:

```bash
python instalar.py --pak "C:\Program Files (x86)\Steam\steamapps\common\Legend of Kay Anniversary\313810\313810_0.pak"

# Linux (ajuste o começo do caminho se sua Steam for ~/.steam/steam):
python3 instalar.py --pak "$HOME/.local/share/Steam/steamapps/common/Legend of Kay Anniversary/313810/313810_0.pak"
```

No fim, o instalador valida o resultado (os demais arquivos do jogo ficam byte a byte intactos) e mostra o `sha256` do pak traduzido. Aí é só abrir o jogo.

## Configuração de idiomas

O jogo separa **Idioma do Texto** (legendas e menus) de **Idioma Falado** (dublagem), com rótulos próprios para cada coluna. A tradução ocupa o primeiro slot do *Texto*:

| Opção | Deixe em | Resultado |
|---|---|---|
| Idioma do Texto | **português** (1ª opção) | Textos e legendas em português |
| Idioma Falado | **english** (1ª opção) | Voz em inglês |

- Se escolher outro idioma em *Texto*, os textos voltam àquele idioma (a tradução só existe nos arquivos do slot português).
- Não há dublagem em português. As demais opções de fala (français, español, deutsch, italiano) e de texto permanecem como no jogo original.

## Como desfazer (voltar ao original)

```bash
python instalar.py --restaurar
```

Isso restaura o backup feito na instalação (`313810_0.pak.original`, ao lado do arquivo do jogo). Alternativa: na Steam, *Propriedades → Arquivos instalados → Verificar integridade dos arquivos do jogo*.

## Problemas comuns

| Problema | Solução |
|---|---|
| `python` não é reconhecido (Windows) | Reinstale o Python marcando **Add python.exe to PATH**, ou feche e reabra o terminal. O `instalar_windows.bat` mostra esse aviso sozinho. |
| Instalador não achou o jogo | Use `--pak` com o caminho completo do `313810_0.pak` (veja a [instalação rápida](#instalação-rápida)). |
| Vídeo travado no Linux (só voz e legenda andam) | O codec dos vídeos é VC-1/WMV, que falha no Proton-Wineland. Use **GE-Proton** (ou Proton Experimental): Steam → botão direito no jogo → *Propriedades → Compatibilidade* → escolha o GE-Proton. |
| Áudio do vídeo em alemão | *Idioma Falado* não está na 1ª opção (english). Deixe **english** para a voz em inglês. |
| Steam atualizou o jogo e a tradução sumiu | Rode o instalador de novo: ele reaplica a partir do backup original. |
| Sem espaço em disco no meio do processo | Libere ~9 GB, apague um eventual `313810_0.pak.tmp` ao lado do pak e rode de novo. |
| Antivírus reclamando do script | O código é Python puro, só da biblioteca padrão, e não acessa a rede. Revise em `instalar.py` + `ferramentas/`. |

## O que tem neste repositório

| Caminho | Conteúdo |
|---|---|
| `instalar.py` | Instalador/restaurador multiplataforma (Python 3.8+) |
| `instalar_windows.bat` | Atalho de duplo clique para Windows |
| `arquivos_ptbr/` | Os 28 arquivos de texto traduzidos do jogo + `global_bundle_pt.blob` (legendas dos vídeos) |
| `ferramentas/` | Código que lê e regrava o pak do jogo (`kaypak.py`, `kaycomp.py`, `pak_repack.py`) |

## Detalhes técnicos

- O arquivo principal do jogo (`313810_0.pak`) é um contêiner **KPKl** com 517 arquivos; cada arquivo é dividido em blocos de 4 KB comprimidos com um LZ próprio do motor (Kaos). A tradução foi feita reconstruindo esses blocos — sem tocar em nenhum outro arquivo.
- Os textos ficam em arquivos **FORK** (`.locatext`): tabela de hashes + pool de strings UTF-8. Os hashes foram preservados, então saves, tempos de legenda (`.cycles`) e referências internas continuam válidos.
- As legendas dos vídeos ficam num pool de strings do `global_bundle.lokr` (`VideoSubtitlePool`). Cada fala foi substituída em pt-BR **no mesmo tamanho em bytes** da fala em inglês, só trocando os bytes do pool — offsets e índices intactos.
- O pak de vídeos (`videos_0.pak`, ASF/WMV com 5 trilhas de áudio) **não** é modificado.
- Validação: após aplicar, o instalador confere que todos os arquivos não traduzidos estão byte a byte iguais e que os traduzidos descompactam para o conteúdo esperado.
- Versão testada: build atual da Steam (dez/2026). `sha256` do `313810_0.pak` traduzido (v1.0): `ec91825f2f962d402ebf0df5203450de50e592882a355eff0f7e46aefa671825`.

## Créditos e aviso legal

Tradução feita por fãs brasileiros e distribuída gratuitamente, sem fins comerciais.

*Legend of Kay Anniversary* é obra da Neon Studios; os nomes e marcas citados pertencem aos seus respectivos donos. Este é um projeto de tradução **não oficial**, sem afiliação com a Neon Studios. É preciso ter uma cópia original do jogo para jogar com esta tradução.
