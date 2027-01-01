# Fila Única de Precatórios

## Uma fila que ninguém consegue furar em silêncio: registro append-only, compromissos de Merkle e âncoras públicas para a ordem constitucional de pagamento de precatórios

*Proposta técnica e institucional. Não é endosso de nenhum órgão. Valores e normas citados foram verificados nas fontes indicadas em 31 de dezembro de 2026, com atualização verificada em 1º de janeiro de 2027 (EC 143/2026 e Resolução CNJ 716/2026); o que não pôde ser verificado está marcado como não verificado.*

---

## 1. O problema

Quem ganha uma ação contra o Estado brasileiro não recebe como um credor comum. Recebe um **precatório**: uma requisição de pagamento que entra numa fila constitucional. A regra está no art. 100 da Constituição Federal: os pagamentos devidos pelas Fazendas Públicas em virtude de sentença judiciária far-se-ão **"exclusivamente na ordem cronológica de apresentação dos precatórios"**, sendo proibida a designação de casos ou de pessoas nas dotações orçamentárias.

A fila, porém, é longa, opaca e administrada por sistemas internos de cada tribunal. Para o credor, três perguntas simples não têm hoje uma resposta verificável por ele mesmo:

1. **Qual é a minha posição real na fila?** (Ele depende da lista publicada pelo tribunal — um retrato, não uma prova.)
2. **A ordem foi respeitada?** (Se alguém foi pago antes dele indevidamente, a descoberta é tardia e depende de auditoria ou denúncia.)
3. **A lista que vejo hoje é a mesma de ontem?** (Listas em PDF ou em páginas web podem ser republicadas com alterações retroativas sem que ninguém perceba.)

O ordenamento já trata a violação como grave: o art. 100, § 6º, autoriza o **sequestro** da quantia quando há *preterimento do direito de precedência* do credor, e o § 7º prevê crime de responsabilidade do presidente do tribunal que retardar ou tentar frustrar a liquidação regular de precatórios. Mas esses remédios são **posteriores e dependem de alguém perceber** a violação. O problema que esta proposta ataca é anterior: **tornar a preterição tecnicamente evidente, na hora, para qualquer pessoa** — sem depender de confiança no operador da lista.

"Furar a fila" aqui tem três formas concretas:

- **inserção retroativa** — um precatório entra na lista com data/posição como se tivesse sido apresentado antes;
- **reordenação silenciosa** — posições são trocadas sem ato público que as justifique;
- **pagamento preterindo** — paga-se um credor posterior deixando um anterior, legalmente preferente, sem pagamento e sem justificativa registrada.

## 2. A fila não é FIFO: a ordem jurídica que o sistema precisa implementar

Qualquer solução que trate a fila como "primeiro a chegar, primeiro a ser pago" está juridicamente errada. A ordem constitucional é uma **ordenação por classes**, com cronologia dentro de cada classe:

| Classe | Quem | Fundamento |
|---|---|---|
| 0 — Superpreferência | Créditos alimentares cujos titulares (originários ou por sucessão hereditária) tenham 60 anos ou mais, sejam portadores de doença grave ou pessoas com deficiência — **até o triplo** do valor fixado em lei para obrigação de pequeno valor, admitido o fracionamento; o restante volta à ordem cronológica na sua classe | CF, art. 100, § 2º (redação da EC 94/2016) |
| 1 — Alimentares | Débitos de natureza alimentícia (salários, vencimentos, proventos, pensões, benefícios previdenciários, indenizações por morte ou invalidez fundadas em responsabilidade civil etc.), pagos com preferência sobre todos os demais, exceto a classe 0 | CF, art. 100, § 1º |
| 2 — Comuns | Todos os demais precatórios, em ordem cronológica de apresentação | CF, art. 100, *caput* |

Regras laterais que o desenho respeita:

- **RPV fora da fila.** As obrigações de pequeno valor (art. 100, § 3º) não passam pelo regime de precatórios; são uma via separada. O modelo não as mistura à fila.
- **Momento de apresentação.** Pela Resolução CNJ nº 303/2019 (que disciplina a gestão dos precatórios no Judiciário, atualizada pelas Resoluções CNJ 448/2022 e 482/2022), o momento de apresentação é o **recebimento do ofício precatório perante o tribunal** ao qual se vincula o juízo da execução. É esse instante — não a data da sentença — que ordena dentro da classe.
- **Pagamento parcial superpreferencial não move o credor.** A Resolução CNJ 303/2019 registra que precatórios liquidados parcialmente em razão da parcela superpreferencial **mantêm a posição original** na ordem cronológica.
- **Cessão muda o titular, não a posição.** O credor pode ceder total ou parcialmente o crédito, independentemente da concordância do devedor (art. 100, § 13), e a cessão só produz efeitos após comunicação, por petição protocolizada, ao tribunal de origem e ao ente devedor (§ 14, redação da EC 113/2021). O cessionário não herda a superpreferência (§§ 2º e 3º não se aplicam a ele).
- **Lista única por ente devedor.** A Resolução CNJ 303/2019 (art. 53) atribui ao Tribunal de Justiça a lista de ordem cronológica de cada ente, abrangendo requisições das jurisdições estadual, trabalhista, federal e militar — a unidade de fila deste modelo é, portanto, **(ente devedor, exercício)**.

### 2.1. O contexto que muda o ritmo, não a ordem

- **EC 113/2021** — correção das condenações contra a Fazenda pela Selic, uma única vez, até o pagamento; novas regras de cessão e de compensação.
- **EC 114/2021** — criou teto anual para a União (art. 107-A do ADCT) e uma ordem de pagamento para os represados (§ 8º: RPV; superpreferenciais; alimentares até o triplo do RPV; demais alimentares; demais precatórios).
- **STF, ADIs 7047 e 7064 (30 nov. 2023, rel. Min. Luiz Fux)** — o teto da EC 114 foi limitado ao exercício de 2022 e seus desdobramentos declarados inconstitucionais; a Corte autorizou créditos extraordinários para quitar o estoque represado.
- **EC 136/2025 (9 set. 2025, da PEC 66/2023)** — limites anuais de pagamento de **1% a 5% da receita corrente líquida** para estados, DF e municípios, conforme o estoque em mora (art. 100, §§ 23 e seguintes); data de corte antecipada para **1º de fevereiro** (§ 5º); correção por **IPCA + juros simples de 2% ao ano, limitados à Selic**; fim do prazo de 2029 do regime especial. A EC 136 é questionada na **ADI 7873**, pendente de julgamento no STF até a data de coleta deste paper — as regras estão em vigor.
- **EC 143/2026 (11 dez. 2026, em vigor desde a publicação — art. 9º da emenda)** — sem tocar na ordem cronológica, criou filtros de **ritmo** para os precatórios, com foco nos federais: o **incidente de conformidade** perante órgão colegiado específico do CNJ, com participação do Executivo (art. 100, § 5º-A) — instaurado até 31 de dezembro, veda a apresentação do precatório ao Executivo até a conclusão (§ 5º-B); instaurado entre 31 de dezembro e 1º de fevereiro, suspende o pagamento do já apresentado (§ 5º-C); a **câmara de conciliação** prévia para precatórios da União de elevado valor, com condições uniformes e deságio mínimo por faixa (§§ 5º-D e 5º-E); e a **compensação** de precatórios de estados, DF e municípios com dívidas vencidas perante a União, antes da inclusão no orçamento (§ 5º-F). Na transição (art. 3º da emenda), a União tem 30 dias da publicação para promover o incidente sobre precatórios já apresentados, com sobrestamento do pagamento, e o Judiciário reapresenta a lista em 60 dias, sem os que estiverem sob exame. A **Resolução CNJ nº 716, de 18 de dezembro de 2026**, instituiu a Câmara de Conformidade de Precatórios e disciplinou o incidente — e registrou o ponto que interessa a este modelo: o precatório suspenso **permanece na lista de ordem cronológica, mantida a sua posição** (art. 5º, II). É a confirmação institucional da tese deste paper: pode-se travar o ritmo por ato público; a ordem não se move em silêncio.

Lição do histórico: **o ritmo de pagamento é decisão política recorrente** (tetos, prazos, índices mudam por emenda). **A ordem, não**: ela é o núcleo estável desde 1988. É exatamente esse núcleo que dá para selar tecnicamente.

## 3. Alternativas avaliadas

Critérios: (i) imutabilidade verificável da ordem; (ii) auditabilidade por qualquer cidadão, sem permissão; (iii) privacidade/LGPD; (iv) custo e complexidade operacional; (v) governança (quem escreve, quem valida); (vi) compatibilidade com as classes legais, cessões e pagamentos parciais.

### (a) Blockchain pública permissionless como registro da fila
- **A favor:** resistência a censura, carimbo de tempo público, ninguém controla o registro.
- **Contra:** dados de credores não podem ir para uma cadeia pública imutável (LGPD — e mesmo hashes mal desenhados vazam por correlação); custo e volatilidade de taxas; finalidade probabilística; e o ponto decisivo: **a autoridade para dizer quem entrou na fila é do tribunal** — uma cadeia pública não resolve quem escreve a verdade, só a congela depois de escrita. Tokenizar o crédito (o que o mercado já faz para negociação secundária) é outra coisa: trata de liquidez do credor, não da integridade da fila oficial, e a cessão tokenizada continua dependendo de comunicação ao tribunal para produzir efeitos (art. 100, § 14).
- **Veredito:** rejeitada como sistema de registro. Retida apenas como **um dos canais possíveis de âncora** (publicar um hash de 32 bytes não contém dado pessoal nenhum).

### (b) Rede permissionada (blockchain consorciada de tribunais e entes)
- **A favor:** escritores identificados, governança formal, privacidade melhor que (a).
- **Contra:** consenso entre dezenas de tribunais e milhares de entes é um projeto político-institucional enorme para obter uma propriedade que um log assinado já dá: **ordem total dos eventos**. Blockchain consorciada resolve desconfiança *entre escritores que escrevem concorrentemente*; aqui há **um escritor natural por fila** (o tribunal gestor da lista), e os demais são auditores. Adiciona custo, fornecedores e superfície de falha sem adicionar garantia ao cidadão — que, no fim, confiaria do mesmo jeito na raiz publicada.
- **Veredito:** rejeitada por excesso de máquina para o problema real.

### (c) Registro append-only com compromissos de Merkle e âncoras públicas periódicas ✅
- Cada fila (ente, exercício) é um **log de eventos apenas-acrescentável** (apresentação, preferência reconhecida, cessão, pagamento parcial/total), encadeado por hash e assinado pelo tribunal.
- Sobre as parcelas ordenadas pela chave jurídica constrói-se uma **árvore de Merkle**; a raiz, junto com a cabeça do log, é **publicada e ancorada fora do tribunal** em periodicidade curta (ex.: diária) — Diário Oficial, portal do CNJ, espelhos independentes e, opcionalmente, um carimbo em blockchain pública.
- Qualquer cidadão, com a raiz ancorada ontem, detecta hoje qualquer reescrita: inserir, remover, reordenar ou alterar valor muda a raiz; reescrever o log quebra a cadeia de hashes.
- **A favor:** auditabilidade total com tecnologia banal (SHA-256), custo quase zero, privacidade preservável (folhas pseudônimas), governança simples (tribunal escreve e assina; todos verificam).
- **Contra:** não impede o tribunal de *publicar uma fila errada desde o início* — impede que ele a **mude sem ser percebido** (ver limites, § 6).

### (d) Transparência ativa reforçada, sem criptografia de compromisso
- Publicar listas mais frequentes, em formato aberto, com histórico de versões.
- **Contra decisivo:** sem compromisso criptográfico, a "versão anterior" pode ser substituída no mesmo endereço; histórico em site do próprio interessado não é prova contra ele. É o estado atual com melhor maquiagem.
- **Veredito:** insuficiente sozinha; absorvida como camada de apresentação do modelo (c).

## 4. O modelo escolhido: Fila Única Verificável (híbrido c + governança de b, sem a cadeia de b)

### 4.1. Unidade e chave de ordenação
- **Unidade de fila:** (ente devedor, exercício orçamentário), espelhando a lista única da Resolução CNJ 303/2019.
- **Chave jurídica de ordenação** de cada parcela: `(classe, seq_apresentação, parte)`, onde *classe* ∈ {0 superpreferência, 1 alimentar, 2 comum}, *seq_apresentação* é o número sequencial de recebimento do ofício no tribunal (monotônico, sem retrodatação possível na API de escrita), e *parte* distingue a parcela superpreferencial (limitada ao triplo do teto de RPV) da parcela principal, que conserva o `seq` original.
- A ordenação é **função pública e determinística dos dados da folha**: qualquer verificador reordena e confere, sem confiar no software do tribunal.

### 4.2. Log de eventos assinado (append-only)
Eventos: `APRESENTACAO`, `PREFERENCIA_RECONHECIDA` (com fundamento e documento), `CESSAO` (de/para pseudônimos, posição inalterada), `PAGAMENTO_PARCIAL`, `PAGAMENTO`, `RETIFICACAO` (nunca edita o passado: acrescenta um evento que corrige, com referência ao evento corrigido e fundamentação). Cada evento carrega o hash do anterior — reescrever qualquer evento invalida todos os seguintes.

### 4.3. Compromisso e âncora
- A cada fechamento (sugerido: diário, e sempre antes de qualquer lote de pagamentos), o tribunal publica o **snapshot**: raiz de Merkle das parcelas na ordem jurídica + cabeça do log + contagens, **assinado** com a chave institucional do tribunal.
- A âncora é replicada para fora do alcance do escritor: Diário Oficial, repositório do CNJ, espelhos de terceiros (universidades, OAB, imprensa, este projeto) e, opcionalmente, transação com o hash em uma blockchain pública — aqui a blockchain entra **como cartório de um hash**, não como o sistema.
- Pagamento só é válido, no desenho, se referenciar um snapshot ancorado: **paga-se contra uma raiz pública**, e o lote de pagamentos vira evento do log.

### 4.4. O que o credor recebe: prova de posição
No ato da apresentação, o credor recebe um **recibo** (fora da árvore pública) ligando sua identidade ao identificador pseudônimo da folha. Com ele, a qualquer momento, ele obtém:
- sua **posição** na ordem jurídica e a das suas parcelas;
- uma **prova de inclusão de Merkle** verificável contra a raiz ancorada — feita no navegador, sem pedir permissão a ninguém;
- a lista dos eventos da sua folha (preferências, cessões, pagamentos parciais).

### 4.5. Detecção de fura-fila (a propriedade central)
Um verificador independente, só com snapshots ancorados e o log público, prova ou refuta cada pagamento:
- **Preterição:** se um pagamento sai para a parcela *P* existindo parcela anterior aberta *A* na ordem jurídica, sem evento público que o justifique (ex.: acordo direto formal, que é via separada e também registrada), o verificador aponta a preterição — o mesmo fato que hoje fundamenta o sequestro do art. 100, § 6º, mas **detectável por qualquer um, no dia**, não meses depois por auditoria.
- **Inserção retroativa / reordenação:** qualquer diferença entre a fila atual e a fila reconstruída a partir do snapshot ancorado anterior + eventos posteriores quebra a verificação.
- **Dupla cessão:** a folha tem um único titular corrente no log; uma segunda cessão do mesmo crédito aparece como evento conflitante público, não como fato oculto até o pagamento.

### 4.6. Privacidade (LGPD)
A árvore pública contém apenas: identificador pseudônimo da requisição, ente, exercício, classe, sequência, valor e estado. **Nome, CPF e dados de saúde nunca entram na folha** — a condição de superpreferência é atestada pelo tribunal no evento `PREFERENCIA_RECONHECIDA`, sem publicar o motivo médico. O vínculo identidade↔folha vive no recibo do credor e nos sistemas internos do tribunal, sob a LGPD.

### 4.7. Governança
- **Escreve:** o tribunal gestor da lista (quem já escreve hoje).
- **Assina:** a presidência/setor de precatórios do tribunal, com chave institucional e política de rotação publicada.
- **Ancoram e espelham:** CNJ e qualquer terceiro interessado — ancorar é copiar um hash; quanto mais espelhos, mais inútil reescrever.
- **Verifica:** qualquer pessoa, com software aberto (o protótipo deste repositório é a referência mínima).

## 5. Protótipo (demonstração)

`src/fila_unica/` implementa o núcleo em Python puro (só `hashlib`/`json`): classes legais com fracionamento da superpreferência no triplo do RPV (incluída a fronteira exata de 3× RPV), cessão sem mudança de posição com rejeição e detecção de dupla cessão, retificação append-only que nunca edita eventos passados, log encadeado por hash, árvore de Merkle ordenada pela chave jurídica, prova de posição, detecção de fura-fila (inclusive preterição parcial) e de adulteração (inserção retroativa, reordenação e alteração de valor quebram a verificação contra o snapshot). Suíte: `tests/test_queue.py` (27 testes). **É uma demonstração** com valores fictícios — não é sistema oficial, não contém dado real e não substitui os sistemas dos tribunais.

## 6. Limites honestos — o que isto NÃO faz

1. **Não cria dinheiro.** Tetos (EC 136/2025), prazos e índices são decisões políticas e legislativas; a fila pode andar devagar legalmente. O modelo protege a **ordem**, não o ritmo.
2. **Não impede calote nem nova emenda.** Um Congresso pode mudar a regra amanhã; o que o modelo garante é que a mudança terá de ser **pública e prospectiva** para passar na verificação — não dá para reescrever o passado em silêncio.
3. **Não prova que a fila nasceu certa.** Se um precatório for omitido **antes** do primeiro snapshot que o conteria, a prova é sobre o registrado. Mitigações: recibo de apresentação com sequência e hash entregue ao credor no protocolo (quem foi omitido tem prova própria para exigir inclusão), e reconciliação com os ofícios dos juízos de execução.
4. **Não substitui o Judiciário.** Preferência, cessão e acordo continuam atos jurídicos decididos por pessoas e juízes; o sistema registra e torna verificável — não decide.
5. **Chave comprometida é risco real.** Assinatura do snapshot exige gestão séria de chaves (HSM, rotação, revogação pública); sem isso, a âncora perde força.

## 7. Roteiro de adoção (proposta)

1. **Piloto por um tribunal e um ente** (uma fila, um exercício): publicar snapshots diários ancorados no Diário Oficial e num espelho externo, em paralelo à lista atual — sem mudar nenhum sistema de registro no primeiro ciclo.
2. **Recibo de apresentação** ao credor com sequência + hash, e página pública de verificação de posição.
3. **Verificador aberto** mantido por terceiro (CNJ/universidades/sociedade civil) reconstruindo a fila a partir das âncoras.
4. **Normatização pelo CNJ** (atualização da Resolução 303/2019): formato do snapshot, periodicidade da âncora, política de chaves.
5. **Expansão ente a ente**, com as listas legadas seladas por um snapshot inicial público e contestável por prazo certo.

## Fontes verificadas (coleta em 31/12/2026; atualização em 01/01/2027)

- Constituição Federal, art. 100, *caput* e §§ 1º, 2º, 3º, 5º, 5º-A a 5º-F, 6º, 7º, 9º, 13, 14 e 23 ss. (texto compilado, incl. EC 62/2009, EC 94/2016, EC 113/2021, EC 136/2025 e EC 143/2026).
- EC 113/2021 (Selic; cessão) e EC 114/2021 (teto — art. 107-A do ADCT; ordem do § 8º).
- STF, ADIs 7047 e 7064, julgamento de 30/11/2023 (teto limitado a 2022; inconstitucionalidades por arrastamento; créditos extraordinários).
- EC 136/2025, promulgada em 09/09/2025 (limites de 1%–5% da RCL; corte em 1º de fevereiro; IPCA + 2% limitados à Selic; fim do prazo de 2029); ADI 7873 pendente.
- EC 143/2026, promulgada em 11/12/2026 e em vigor desde a publicação (texto oficial no Portal da Legislação da Presidência da República, verificado em 01/01/2027): art. 100, §§ 5º-A a 5º-F (incidente de conformidade no CNJ; câmara de conciliação para precatórios federais de elevado valor; compensação) e art. 3º da emenda (transição de 30/60 dias).
- Resolução CNJ nº 716, de 18/12/2026 (texto oficial no portal do CNJ, verificado em 01/01/2027): institui, *ad referendum* do Plenário, a Câmara de Conformidade de Precatórios; art. 5º, II — o precatório suspenso permanece na lista de ordem cronológica, mantida a posição.
- Resolução CNJ nº 303/2019, atualizada pelas Resoluções CNJ 448/2022 e 482/2022 (gestão de precatórios; momento de apresentação; lista de ordem cronológica, art. 53; parcela superpreferencial mantém posição).
- Mercado secundário e tokenização de precatórios já existentes no Brasil (plataformas de negociação de créditos judiciais): verificada a existência da prática e sua natureza (liquidez/cessão), sem endosso de nenhuma empresa; percentuais de deságio divulgados por material comercial **não** são adotados neste paper como dado verificado.

*Fila Única de Precatórios — proposta aberta. Qualquer tribunal, órgão, instituição ou pessoa pode aplicar e implementar, sem autorização.*
