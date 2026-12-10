# Legend of Kay Anniversary — Tradução pt-BR (fan-made)

Tradução completa para português brasileiro, feita por fãs: diálogos,
legendas das cutscenes (incluindo a narração dos vídeos de abertura e
final), menus, itens, missões, dicas e créditos.
O áudio continua no idioma original escolhido no jogo (não há dublagem
em português); as legendas das cutscenes acompanham esta tradução.

> Projeto não oficial, sem vínculo com a Neon Studios. É preciso ter uma
> cópia original do jogo (Steam) para jogar com esta tradução.
> Este pacote **não** contém arquivos do jogo: só os textos traduzidos
> e um instalador que os aplica na sua cópia local.

## Requisitos

- *Legend of Kay Anniversary* instalado pela Steam (app 313810)
- Python 3.8 ou superior:
  - **Windows:** baixe em <https://www.python.org/downloads/> e marque
    *"Add python.exe to PATH"* durante a instalação
  - **Linux:** geralmente já vem instalado (confira com `python3 --version`)
- Cerca de 9 GB livres na mesma unidade do jogo durante a instalação
  (backup + arquivo temporário; o temporário é apagado no fim)

## Como instalar

1. Feche o jogo.
2. Extraia este pacote em qualquer pasta.
3. **Windows:** clique duas vezes em `instalar_windows.bat`.
   **Linux:** abra um terminal nessa pasta e rode:

```
python instalar.py
```

No Linux, use: python3 instalar.py

O instalador procura o jogo nas pastas padrão da Steam. Se não encontrar,
passe o caminho completo do arquivo do jogo:

```
python instalar.py --pak "C:\Program Files (x86)\Steam\steamapps\common\Legend of Kay Anniversary\313810\313810_0.pak"
```

Ele faz backup automático do arquivo original (313810_0.pak.original),
aplica a tradução e valida o resultado. Ao terminar, abra o jogo normalmente.

**Importante — idiomas:** no menu de idiomas, deixe **Idioma do Texto em
"português"** (a tradução ocupa o lugar do antigo "english" na lista) e
**Idioma Falado em "english"** (4ª opção; a voz em inglês trocou de lugar
com o alemão na lista). Não há dublagem em português: escolhendo
"português" na fala, o jogo toca a primeira trilha (alemão).

## Como desfazer (voltar ao original)

```
python instalar.py --restaurar
```

Isso restaura o backup feito na instalação. Como alternativa, na Steam:
*Legend of Kay Anniversary → Propriedades → Arquivos instalados →
Verificar integridade dos arquivos do jogo*.

## Problemas comuns

- **"python não é reconhecido" (Windows):** reinstale o Python marcando
  *"Add python.exe to PATH"* ou feche e reabra o terminal.
- **Atualização do jogo/Steam reverteu a tradução:** rode instalar.py
  de novo — ele reaplica a partir do backup original.
- **Antivírus reclamando do script:** revise o código, ele é Python puro
  usando só a biblioteca padrão; nada é enviado pela rede.

## O que está no pacote

- instalar.py — instalador/restaurador
- instalar_windows.bat — atalho para Windows (duplo clique; usa o instalador acima)
- arquivos_ptbr/ — os 28 arquivos de texto traduzidos do jogo e o
  bundle global com as legendas dos vídeos traduzidas
- ferramentas/ — código que lê e regrava o arquivo do jogo
  (pak KPK / compressão com blocos de 4 KB, e o formato FORK de textos)

## Créditos e licença

Tradução feita por fãs brasileiros, distribuída gratuitamente.
*Legend of Kay* e o nome do jogo pertencem aos seus respectivos donos;
este é um projeto de tradução não comercial, sem afiliação com a Neon Studios.

Versão testada: build atual da Steam (dez/2026).
sha256 do arquivo 313810_0.pak já traduzido:
386e2349df1a5562a7ac82b6812bfcfc26fa761e120260909cec4305b02780d2
