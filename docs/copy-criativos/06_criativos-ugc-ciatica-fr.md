# Criativos UGC de ciática (FR): diretrizes de montagem (20/12/2026)

Como foram feitos os 5 criativos em vídeo da oferta de ciática para a França (público de 60 a 70 anos), do roteiro à montagem. Cada regra abaixo veio de uma correção do Eduardo ou de um defeito achado na produção.

Scripts: `ferramentas/criativos_ugc/` (`prompts.py` gera os prompts; `montar_lote.py` monta os vídeos).

---

## 1. Estrutura do criativo (≈ 37 a 45 s)

1. **Tela dividida (0 a 5–7 s).**
   - Em cima: ela HOJE, já bem, calma e acolhedora, lendo em voz alta a resposta de uma seguidora na caixinha de pergunta.
   - Embaixo: a crise no extremo (o passado dela e o presente de quem comentou).
   - A divisão dura até ela terminar de ler a caixinha. Não é um tempo fixo de 3 s: com corte fixo, a caixinha some no meio da leitura. Com a divisão até o fim da resposta dela, a cena da crise fica tempo demais em meia tela. O corte no fim da leitura funciona como 2º gancho.
2. **A crise continua em tela cheia,** com a fala dela por cima: « Moi aussi… » (eu também…).
3. **O que ela tentou** (dois itens, ditos pelo nome) e **o mecanismo** com nome fixo: « l'exercice des 3 minutes ».
4. **A melhora no mesmo lugar da crise,** tão exagerada quanto ela, só que na alegria.
5. **Convite:** tocar em « En savoir plus » para ver o exercício e fazer amanhã cedo, ainda na cama.

## 2. Copy

- **Taxativa:** toda frase diz quem faz o quê, com objeto. Nada de "três minutos" solto ("três minutos de quê?").
- **Mecanismo único com nome entre aspas,** repetido igual. A fala diz o que ele resolve e quando ela faz, sem ensinar o movimento.
- **Causa explícita:** "o que mudou isso foi « l'exercice des 3 minutes »". Não pode ficar implícito que foi o exercício.
- **A caixinha tem pergunta e resposta coerentes.** A pergunta é sobre a cena, não sobre o corpo ("o que acontece toda noite na sua poltrona?"), porque atributo pessoal é risco na Meta.
- **A resposta da seguidora responde à pergunta.** O "Moi aussi" vai na fala dela, depois.
- **Tentativas:** dois itens bastam para a pessoa se reconhecer.
- **Sem explicar "o erro que ela cometia".** A frase não vendia o clique, entregava uma solução grátis e se desligava do mecanismo.
- **Resultado funcional, não cura:** "hoje eu levanto sozinha", "durmo a noite inteira". Nada de "a única coisa que resolveu", "acabou com", "devolveu as pernas".
- **Sem prazo no antes e depois:** "a mesma poltrona, hoje", e não "depois de 3 semanas".
- **Coesão vem antes da contagem de palavras.** Meta de 75 a 85 palavras, mas pode passar um pouco: não sacrificar conectivos ("porque", "mas", "graças a esse exercício") para caber na cota.
- **CTA vende o ganho e o prazo concreto** ("para fazer amanhã cedo, ainda na cama"), não descreve o botão.

## 3. Imagem (Google Vids, modo Ingredientes)

- **Fotos fixas:** uma foto da personagem (@Imagem1) e uma do lugar (@Imagem2) em todo clipe. Um cenário por criativo, com o mesmo móvel e a mesma janela nos planos.
- **Avatares franceses de 60 a 70 anos;** cenários de interior da França.
- **Câmera de celular:** "Ungraded vertical 9:16 phone video…", selfie na mão, filmado pelo marido ou celular apoiado torto. Luz chapada, tudo em foco, sem acabamento de cinema. Não usar a palavra "smartphone" (gera moldura de celular).
- **Crise genuína e legível de longe:** boca escancarada em grito, cabeça para trás, mão na nádega e na coxa, perna que falha, quase-queda, corpo inteiro no quadro. Ela continua se mexendo e tenta de novo, nunca fica parada como desmaio.
- **O clipe de crise começa com a crise.** Abra o prompt com "From the very first frame to the last, one single continuous shot of a pain crisis; there is no talking to the camera and she never looks into the lens." Sem isso, o Vids gerou 5 s dela falando calma antes da queda (3 de 4 clipes).
- **Melhora exagerada e genuína:** salto, riso alto de boca aberta, braços abertos, dança. Não precisa ser contida, precisa ser verdadeira.
- **Física coerente:** objeto não some nem "teletransporta". A tentativa (remédio, cinta, palmilha, receitas) é pousada à vista e fica lá.
- **Uma ação por clipe,** de até 10 s; a fala cabe no clipe; um segundo de silêncio no começo.
- **Fala depois de dois-pontos, sem aspas,** e "No text on screen, no subtitles, no music." no fim.

## 4. Moldura do mecanismo

- **Só uma vez no criativo,** na frase « Ce qui a changé ça, c'est l'exercice des 3 minutes ».
- **Ela aponta com o indicador** para o espaço acima da cabeça: no prompt, pedir câmera mais baixa com espaço livre acima.
- **Dentro da moldura:** ela mesma em loop, de bruços apoiada nos antebraços, sobre fundo amarelo chapado. Só imagem, sem texto e sem borda branca, com sombra leve. Tamanho cerca de 500 x 350 px num quadro de 1080 x 1920.
- **Mostra só a posição, não o movimento inteiro:** quem quer ver, clica.

## 5. Texto na tela

- **Caixinha de pergunta no estilo do Instagram:** faixa escura com a pergunta e corpo branco com a resposta. Fica no topo, sem tapar o rosto.
- **Legenda bem grande,** no estilo nativo do Instagram: faixa branca arredondada, letra preta, até 2 linhas, perto de 86 px num quadro de 1080. O público tem 60+ e vê sem som.
- **Rótulos:** « AVEC SCIATIQUE » na crise e « SANS SCIATIQUE » na melhora. Legenda da melhora só com fato: « Le même fauteuil, aujourd'hui ».
- **Faixa amarela final** « L'exercice des 3 minutes » no convite.
- **Aspas francesas presas à palavra** (espaço não separável), para « não ficar sozinha no fim da linha.

## 6. Operação do Vids (o que travou e como passou)

- **Download:** o Chrome bloqueia downloads seguidos do mesmo site. O que funcionou foi abrir cada vídeo numa aba nova a partir de um link com o endereço do vídeo: o blob baixa sozinho.
  - Mapear cada arquivo pelo tamanho exato em bytes.
  - Downloads "Não confirmado .crdownload" já completos podem ser copiados.
- **Recursos recentes:** imagem já enviada aparece em "Adicionar". Escolhida por ali, ela entra com o nome do arquivo (ex.: `@ref_quarto`), e o prompt precisa usar esse nome em vez de @Imagem2.
- **Volume:** cerca de 50 clipes e 9 imagens num dia na mesma conta, sem recusa e sem aviso de limite.
- **Ordem do feed:** o mais novo fica no fim, e o índice dos vídeos segue a ordem de geração. Conferir a contagem antes de baixar.

## 7. Montagem (`montar_lote.py`)

- **Transcrição:** faster-whisper com tempos por palavra, para cortar cada clipe no fim da fala e sincronizar a legenda.
- **Tela dividida:** metade de cima recortada do topo (selfie) e de baixo do meio do quadro (corpo inteiro), com linha branca entre as duas.
- **Continuação da crise:** a imagem segue em tela cheia, com a voz do « Moi aussi » tirada do clipe de cima.
- **Moldura:** entra no instante da palavra « Ce » da frase do mecanismo.
- **Áudio:** loudnorm em -15 LUFS e saída H.264 com faststart.
- **Folha de conferência:** 8 quadros por criativo, para conferir antes de entregar.

## Pendências

- O nervo ciático desenhado (amarelo na crise, azul na melhora) ainda não entrou: falta o modelo de pose na G4.
- A Meta pode ler o antes e depois com causa explícita como promessa de saúde. Medir a aprovação quando os anúncios rodarem.
