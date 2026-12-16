# Extrator4Iped v1.2 — IPED ▸ Gemini Notebook

Lê um caso processado pelo IPED/IPEDIAR e gera lotes `.txt` **numerados por origem**
(`CHATS_GRUPOS_WHATSAPP_001.txt`, `CHATS_INDIVIDUAIS_INSTAGRAM_001.txt`, `PDF_001.txt`, `IMAGENS_OCR_001.txt`, `LOCALIZACOES_001.txt`...) para carregar
no Gemini Notebook (antigo NotebookLM). Interface no padrão visual do IPEDIAR: **ORIGEM → DESTINO → GERAR LOTES**.

**Download:** baixe o `Extrator4Iped_v<versão>.zip` (Extrator4Iped.exe + LEIA-ME.txt) na [versão mais recente](https://github.com/edlesil/Extrator4Iped/releases/latest).

**Sem o IPED?** Para ler direto os PDFs do laudo e dos anexos de extração de celular (os que o FERA abre), use o [Extrator4Laudo](https://github.com/edlesil/Extrator4Laudo) ([site](https://edlesil.github.io/Extrator4Laudo/)), com a mesma interface.

## Uso
1. Execute `Extrator4Iped.exe`.
2. **ORIGEM**: pasta do caso (a que contém o `IPED-SearchApp.exe`). Uma pasta com vários casos
   abre todos juntos (multicasos).
3. Aguarde a contagem de itens por origem no painel à direita.
4. **DESTINO**: pasta onde será criada a subpasta `GeminiNotebook_<caminho da origem>_<data_hora>`. Desde a v1.1.6 o nome leva o caminho completo do caso, com `\` e `:` trocados por `_` (ex.: `C:\Casos\Celular1\IPED` → `GeminiNotebook_C_Casos_Celular1_IPED_<data_hora>`). Se o caminho da pasta passaria do limite do Windows (260 caracteres), fica só o final do caminho (as últimas pastas).
5. Marque as origens desejadas e clique em **GERAR LOTES**. O mesmo botão cancela a geração.
6. **Interrupção:** se a geração parar (erro ou CANCELAR), as origens já concluídas ficam preservadas. O programa oferece retomar na hora; ou depois, abra o mesmo caso na ORIGEM e use **Iniciar → Retomar extração interrompida** apontando a pasta `GeminiNotebook_...`. A origem que estava em andamento é refeita e o resultado é idêntico ao de uma extração sem interrupção.

## MultiExtração (v1.1.4)
Extrai várias indexações do IPED de uma vez, no mesmo DESTINO.
1. Selecione a primeira indexação em **ORIGEM**, como sempre.
2. Clique no botão pequeno **+ MultiExtração**, logo abaixo de ORIGEM (ou **Iniciar → MultiExtração: adicionar origem...**). Aparece o botão **ORIGEM 2**, já pedindo a pasta da segunda indexação. Repita para ORIGEM 3, 4... (até 50). Com muitas origens, a coluna de botões ganha uma **barra de rolagem** (ou use a roda do mouse sobre ela), ao lado do painel ORIGENS DOS LOTES.
3. O **✕** no canto do botão retira aquela origem (as seguintes são renumeradas). Clicar no botão ORIGEM *n* troca a pasta.
4. **DESTINO** e **GERAR LOTES** como sempre. As origens de lote marcadas no painel valem para todas as indexações.

As indexações são processadas **uma após a outra** (um motor do IPED aberto por vez, para não somar a memória do Java). Cada uma gera a sua pasta `GeminiNotebook_<caminho da indexação>_<data_hora>` no mesmo DESTINO (ex.: `C:\Casos\Celular1\IPED` e `C:\Casos\Celular2\IPED` geram `GeminiNotebook_C_Casos_Celular1_IPED_...` e `GeminiNotebook_C_Casos_Celular2_IPED_...`); se a mesma indexação for incluída duas vezes, `_1`, `_2`. As ORIGENS 2, 3... só são abertas na hora de GERAR LOTES; o painel mostra as contagens da indexação aberta no momento (o cabeçalho indica qual: "itens (ORIGEM 3)").

Uma indexação com erro não interrompe as demais. Uma indexação sem itens nas origens de lote marcadas aparece no resumo como "sem itens" e não cria pasta. **CANCELAR** interrompe a indexação em andamento (fica retomável: selecione-a na ORIGEM e use Iniciar → Retomar extração interrompida) e as seguintes. Ao final, um resumo mostra a situação de cada uma e a pasta gerada.

Menu **Configurações**: palavras por lote (padrão 200.000; de 100.000 a 500.000), mínimo de caracteres por item e de OCR, deduplicação, memória do Java e
pasta do IPED instalado.

## Origens dos lotes
| Arquivo | Conteúdo |
|---|---|
| `CHATS_GRUPOS_<APP>_NNN` | Conversas em grupo (WhatsApp, Telegram, Skype...) linha a linha, com **OCR das imagens** e **transcrição dos áudios** anexados inseridos na conversa |
| `CHATS_INDIVIDUAIS_<APP>_NNN` | Conversas individuais e SMS/MMS, no mesmo formato |
| `CHATS_STATUS_<APP>_NNN` | Status (publicações) do WhatsApp |
| `REDES_SOCIAIS_NNN` | Atividades em redes sociais (publicações, comentários, reações) do relatório Cellebrite/UFED |
| `PDF_NNN` | Texto do PDF + OCR das páginas digitalizadas |
| `IMAGENS_OCR_NNN` | Imagens e documentos digitalizados com texto de OCR (mínimo de 10 caracteres, ajustável; OCR curto com telefone, CPF/CNPJ, placa, valor em R$, e-mail ou chave PIX entra sempre) |
| `AUDIOS_NNN` | Transcrições de áudio e vídeo |
| `DOCUMENTOS`, `PLANILHAS`, `EMAILS` | Texto extraído pelo IPED |
| `LOCALIZACOES_NNN` | Uma linha por registro, em ordem cronológica e agrupada por dia: data, coordenadas, origem, descrição e link do mapa. Inclui os registros de localização do IPED/Cellebrite, o MobileMerger e (v1.1.3) todo item com coordenadas em `common:geo:locations`: fotos com GPS, localizações enviadas em chats e pontos de arquivos GPX/KML/KMZ do dispositivo (ver abaixo). Também gera `controle_da_extracao\LOCALIZACOES.kml` para o Google Earth, com as mesmas coordenadas do `.txt`; no balão de cada ponto, a **categoria do IPED** de onde veio a localização aparece em negrito (v1.1.2) |
| `NOTIFICACOES_NNN` | Notificações (WhatsApp/Biome e outros apps), uma linha por registro em ordem cronológica: data, app, contato/assunto e texto |
| `EVENTOS_NNN` | Eventos e conexões do dispositivo (tela, energia, conectividade, Bluetooth), uma linha por registro em ordem cronológica |
| `CONTATOS`, `CHAMADAS`, `FINANCEIRO` | Propriedades dos registros |
| `NAVEGACAO`, `AGENDA_NOTAS` (agenda e notas) | Desmarcados por padrão |

**Localizações de fotos, chats e arquivos GPX/KML (v1.1.3):** o IPED guarda as coordenadas desses itens em `common:geo:locations`, mas eles ficam em categorias que não são de localização (`Other Images`, `Instant Messages`, `Other Texts`...). Cada um vira também uma linha de `LOCALIZACOES` e um ponto do KML, sem sair da sua origem (a foto continua em `IMAGENS_OCR`, a mensagem dentro da conversa). Linha da foto: `foto com GPS (categoria IPED: Other Images): IMG_0001.HEIC`, com a data original da foto (EXIF); da mensagem: `localizacao enviada em chat (categoria IPED: Instant Messages) | chat: ... | de: ... | para: ...`, com a data da mensagem; do ponto de arquivo: `ponto do arquivo <arquivo.gpx> (categoria IPED: ...): <nome do ponto>`. O `location_data.js` do MobileMerger com sinal `+` explícito nas coordenadas (ex.: `+12.34567`), que antes era recusado como "formato nao reconhecido", passou a ser lido.

Os chats saem **um conjunto de lotes por aplicativo** (`<APP>` = `WHATSAPP`, `INSTAGRAM`, `SIGNAL`, `TELEGRAM`, `SKYPE`, `TIKTOK`, `SMS`, `OUTROS_CHATS`...), por exemplo `CHATS_GRUPOS_WHATSAPP_001.txt` e `CHATS_INDIVIDUAIS_SIGNAL_001.txt`. As conversas do relatório Cellebrite entram no lote do mesmo aplicativo (o cabeçalho de cada conversa indica a origem). No painel continuam três caixas (grupos, individuais, status), que valem para todos os aplicativos.

Cada conversa começa com a linha `CONVERSA: <nome> | Tipo: Grupo/Individual/Status | Aplicativo | Participantes` e as conversas saem em ordem alfabética. Grupo = conversa com GroupID do WhatsApp, ID de grupo do Skype (`19:`) ou mais de dois participantes. Bancos do Skype que o IPED não decodificou (`main.db` clássico ou `s4l-*.db` do Skype 8) são lidos diretamente, uma conversa por item; um banco marcado como Skype sem tabelas de conversa vai para `ITENS_DESCARTADOS.csv` com o motivo. O banco de origem das conversas (`ChatStorage.sqlite`, `msgstore.db`) não entra: seu conteúdo já está nas conversas.

IPED 4.4 e relatórios Cellebrite (UFED): entram as categorias Instagram, Signal, TikTok, Skype, Outros Chats e WhatsApp, inclusive as conversas do relatório Cellebrite (marcadas como "relatório Cellebrite" no aplicativo). Grupo/individual vem de `Conversation:Type`/`ufed:ChatType` e da quantidade de participantes; mensagens apagadas e recuperadas saem com a marca `[apagada, recuperada]`. Quando o IPED reparte a mesma conversa em vários itens (mesmo `chatId` e mesmo banco), eles são reunidos em um só, em ordem cronológica. Conversas vazias (sem mensagens): ver a opção **Descartar chats vazios** abaixo. O OCR é localizado pelo hash do cache (`ocr-results.db`) quando o índice não tem o campo `ocrCharCount` (IPED 4.4).

**Conversas do relatório PDF (v1.1.7):** quando o caso IPED inclui o anexo do laudo em PDF (relatório da extração com sumário, o mesmo que o FERA abre) e a seção `Redes Sociais` desse PDF traz aplicativos que o IPED não decodificou (Snapchat, Threema, TikTok, Facebook, Facebook Messenger, Instagram...), cada conversa dessas subseções vira um chat no lote do aplicativo (`CHATS_INDIVIDUAIS_THREEMA_001.txt`, `CHATS_GRUPOS_FACEBOOK_MESSENGER_001.txt`...), no mesmo formato dos chats do IPED: participantes (o dono marcado `[este aparelho]`), mensagens por dia e anexos. O cabeçalho da conversa indica o PDF, a seção, o item e as páginas, para conferir no FERA ou no PDF. As subseções são localizadas pelos marcadores (sumário) do PDF; nos anexos em vários volumes (`_1`, `_2`...), a seção fica no volume que a contém. Aplicativos cujas conversas o IPED já decodificou (ex.: WhatsApp) não são lidos do PDF, para não repetir. O PDF é lido do disco: o programa usa a pasta da evidência gravada no caso e, se o caso ou a evidência foram movidos, procura a mesma subpasta perto da pasta do caso e da ORIGEM (conferindo nome e tamanho). O `RELATORIO_EXTRACAO.txt` lista os relatórios lidos e as conversas por aplicativo.

**Descartar chats vazios** (v1.1.1): subopção logo abaixo das três caixas de chat no painel, marcada por padrão. Marcada, as conversas sem mensagens ficam fora dos lotes e são listadas em `ITENS_DESCARTADOS.csv` ("conversa vazia (sem mensagens)"), como na v1.1. Desmarcada, cada conversa vazia entra no lote do aplicativo com a linha `CONVERSA: ...`, os participantes e `Mensagens: 0`. Mesmo desmarcada, uma conversa vazia cujas mensagens estão em outro item do mesmo banco continua fora ("parte vazia da mesma conversa"), e conversas vazias idênticas (mesmo nome e participantes) seguem a deduplicação por conteúdo. A coluna "itens" mostra quantas conversas vazias o caso tem; a escolha fica gravada no `RELATORIO_EXTRACAO.txt` e é mantida ao retomar uma extração interrompida.

Não são exportados: mensagens instantâneas avulsas (já aparecem dentro do chat) e textos de sistema/configuração (ruído).

## Arquivos gerados
| Arquivo | Carregar no Gemini Notebook? |
|---|---|
| `<ORIGEM>_NNN.txt` (na pasta `GeminiNotebook_...`) | **Sim** |
| `controle_da_extracao\RELATORIO_EXTRACAO.txt` (operador, estação, filtros, totais por origem) | Não |
| `controle_da_extracao\MANIFESTO_ITENS.csv` (item → lote, caso, ID IPED, hash, origem do texto) | Não |
| `controle_da_extracao\HASHES_SHA256_LOTES.txt` (integridade dos lotes) | Não |
| `controle_da_extracao\ITENS_DESCARTADOS.csv` (item fora dos lotes e o motivo: duplicado, sem texto, banco de dados, código, telemetria, documentação de software...) | Não |

Cada lote tem no máximo o número de palavras escolhido em **Configurações → Palavras por lote** (padrão
200.000; de 100.000 a 500.000; o programa lê esse valor antes de montar os lotes) e 2,5 milhões de
caracteres, abaixo do limite do Gemini Notebook (500.000 palavras ou 200 MB por fonte). O plano Pro aceita
até 300 fontes por notebook.
Desde a v1.2 as palavras são contadas separando também na pontuação (`a|b|c`, `pasta/arquivo.jpg` e
`1.234,56` valem várias) e cada lote tem o teto de caracteres: tabelas densas, sem espaços (listas de
arquivos, endereços de internet, dados de PDF), deixavam o lote dentro do limite pela contagem antiga e o
Gemini Notebook recusava a fonte. Item maior que um lote é dividido em partes (`PARTE 1/2`...), sem perder
texto.

Cada item no lote começa com `##### ITEM nnnnnn | CASO ... | ID IPED ...`, para conferência no caso original.

## Execução local
- O texto vem do **motor do próprio IPED** (`iped\lib\iped-webapi.jar` e `iped\jre` do caso),
  aberto só em `127.0.0.1`, apenas com consultas de leitura, e encerrado ao fechar o programa.
- OCR: `iped\text\ocr-results.db`; transcrições: `iped\text\transcriptions.db` (somente leitura).
- As evidências originais (pasta/E01/UFDR) devem estar no mesmo caminho usado pelo IPED-SearchApp.
- O motor exige `jersey-media-multipart` e `mimepull` na pasta `lib`. Quando o caso não os traz (o motor
  encerrava com `NoClassDefFoundError: ...FormDataContentDisposition`), o programa busca os arquivos em
  outra instalação do IPED e, se não achar, usa as cópias que o acompanham (pasta `jars`, do IPED 4.3.1;
  licenças EPL-2.0 e EDL-1.0). Se outra biblioteca faltar, a mensagem de erro indica qual.

## Linha de comando (testes)
```
python iped2notebook.py --origem <caso> --destino <pasta> [--grupos CHATS,PDF,IMAGENS_OCR]   (CHATS = as três origens de chat)
      [--incluir-chats-vazios]   (padrão: descartar as conversas sem mensagens)
python iped2notebook.py --origem <caso1> --origem <caso2> [--origem ...] --destino <pasta>   (MultiExtração)
```

## Gerar o executável
Execute `build_exe.bat` (requer Python 3.10+). Saída: `Extrator4Iped.exe`, nesta mesma pasta.
O ícone (🕵️ detetive, `icone.ico`) é gerado por `gerar_icone.py` a partir da fonte de emoji do Windows.
O fundo com o nome Extrator4Iped em mosaico (`fundo_extrator.png`) é gerado por `gerar_fundo.py` com as fontes Segoe UI do Windows.
