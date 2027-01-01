# Fila Única de Precatórios

## Una fila que nadie puede saltarse en silencio: registro append-only, compromisos de Merkle y anclas públicas para el orden constitucional de pago de los precatórios en Brasil

*Propuesta técnica e institucional. No es un respaldo de ningún órgano. Las normas y los hechos fueron verificados en las fuentes citadas el 31 de diciembre de 2026, con actualización verificada el 1º de enero de 2027 (EC 143/2026 y Resolución CNJ 716/2026); lo que no pudo verificarse está marcado como no verificado.*

---

## 1. El problema

Quien gana un juicio contra el Estado brasileño no cobra como un acreedor común. Recibe un **precatório**: una requisición de pago que entra en una fila constitucional. El art. 100 de la Constitución Federal ordena que los pagos debidos por las Haciendas Públicas en virtud de sentencia judicial se hagan **"exclusivamente en el orden cronológico de presentación de los precatórios"**, y prohíbe designar casos o personas en las partidas presupuestarias.

La fila es larga, opaca y administrada por los sistemas internos de cada tribunal. Tres preguntas simples no tienen hoy una respuesta que el acreedor pueda verificar por sí mismo:

1. **¿Cuál es mi posición real en la fila?** (Depende de la lista publicada por el tribunal: una foto, no una prueba.)
2. **¿Se respetó el orden?** (Si alguien cobró antes indebidamente, el descubrimiento es tardío y depende de auditoría o denuncia.)
3. **¿La lista de hoy es la misma de ayer?** (Listas en PDF o páginas web pueden republicarse con cambios retroactivos sin que nadie lo note.)

El ordenamiento ya trata la violación como grave: el art. 100, §6º, autoriza el **secuestro** del monto cuando se pretere el derecho de precedencia del acreedor, y el §7º prevé crimen de responsabilidad del presidente del tribunal que retarde o frustre la liquidación regular. Pero esos remedios son **posteriores y dependen de que alguien perciba** la violación. Esta propuesta ataca el punto anterior: **hacer que la preterición sea técnicamente evidente, en el acto, para cualquiera** — sin depender de la confianza en el operador de la lista.

"Saltarse la fila" tiene tres formas concretas: **inserción retroactiva** (un precatório aparece como si hubiera sido presentado antes), **reordenación silenciosa** (posiciones intercambiadas sin acto público) y **pago con preterición** (se paga a un acreedor posterior dejando a uno anterior, legalmente preferente, sin pago y sin justificación registrada).

## 2. La fila no es FIFO: el orden jurídico que el sistema debe implementar

| Clase | Quién | Fundamento |
|---|---|---|
| 0 — Superpreferencia | Créditos alimentarios cuyos titulares (originarios o por sucesión hereditaria) tengan 60 años o más, sean portadores de enfermedad grave o personas con discapacidad — **hasta el triple** del valor fijado en ley para obligación de pequeño valor, admitido el fraccionamiento; el resto vuelve al orden cronológico en su clase | CF, art. 100, §2º (EC 94/2016) |
| 1 — Alimentarios | Deudas de naturaleza alimentaria (salarios, sueldos, haberes, pensiones, beneficios previsionales, indemnizaciones por muerte o invalidez fundadas en responsabilidad civil, etc.), pagadas con preferencia sobre todas las demás, excepto la clase 0 | CF, art. 100, §1º |
| 2 — Comunes | Todos los demás precatórios, en orden cronológico de presentación | CF, art. 100, *caput* |

Reglas laterales que el diseño respeta:

- **RPV fuera de la fila.** Las obligaciones de pequeño valor (art. 100, §3º) no pasan por el régimen de precatórios; son una vía separada y no se modelan aquí.
- **Momento de presentación.** Según la Resolución CNJ nº 303/2019 (actualizada por las Resoluciones CNJ 448/2022 y 482/2022), el momento de presentación es la **recepción del oficio precatório ante el tribunal** al que se vincula el juez de la ejecución. Ese instante — no la fecha de la sentencia — ordena dentro de la clase.
- **El pago parcial superpreferencial no mueve al acreedor.** La Resolución CNJ 303/2019 registra que los precatórios liquidados parcialmente por la parcela superpreferencial **mantienen la posición original**.
- **La cesión cambia el titular, no la posición.** El acreedor puede ceder total o parcialmente el crédito, independientemente de la conformidad del deudor (art. 100, §13), y la cesión solo produce efectos tras su comunicación, por petición protocolizada, al tribunal de origen y al ente deudor (§14, redacción de la EC 113/2021). El cesionario no hereda la superpreferencia.
- **Lista única por ente deudor.** La Resolución CNJ 303/2019 (art. 53) atribuye al Tribunal de Justicia la lista de orden cronológico de cada ente — por eso la unidad de fila de este modelo es **(ente deudor, ejercicio)**.

### 2.1. El contexto que cambia el ritmo, no el orden

- **EC 113/2021** — corrección de las condenas contra la Hacienda por la Selic, una única vez, hasta el pago; nuevas reglas de cesión y compensación.
- **EC 114/2021** — creó un techo anual para la Unión (art. 107-A del ADCT) y un orden de pago para los represados (§8º: RPV; superpreferenciales; alimentarios hasta el triple del RPV; demás alimentarios; demás precatórios).
- **STF, ADIs 7047 y 7064 (30 nov. 2023, ponente Min. Luiz Fux)** — el techo de la EC 114 quedó limitado al ejercicio de 2022 y sus desdoblamientos fueron declarados inconstitucionales; la Corte autorizó créditos extraordinarios para saldar el stock represado.
- **EC 136/2025 (9 sep. 2025, de la PEC 66/2023)** — límites anuales de pago del **1% al 5% de la receita corriente líquida** para estados, DF y municipios, según el stock en mora (art. 100, §§23 y ss.); fecha de corte anticipada al **1º de febrero** (§5º); corrección por **IPCA + intereses simples del 2% anual, limitados a la Selic**; fin del plazo de 2029 del régimen especial. La EC 136 es cuestionada en la **ADI 7873**, pendiente de juicio en el STF a la fecha de recolección de este paper — las reglas están en vigor.
- **EC 143/2026 (11 dic. 2026, en vigor desde su publicación — art. 9º de la enmienda)** — sin tocar el orden cronológico, creó filtros de **ritmo** para los precatórios, con foco en los federales: el **incidente de conformidad** ante un órgano colegiado específico del CNJ, con participación del Ejecutivo (art. 100, §5º-A) — instaurado hasta el 31 de diciembre, impide la presentación del precatório al Ejecutivo hasta su conclusión (§5º-B); instaurado entre el 31 de diciembre y el 1º de febrero, suspende el pago del ya presentado (§5º-C); la **cámara de conciliación** previa para precatórios de la Unión de elevado valor, con condiciones uniformes y deságio mínimo por franja (§§5º-D y 5º-E); y la **compensación** de precatórios de estados, DF y municipios con deudas vencidas frente a la Unión, antes de la inclusión en el presupuesto (§5º-F). En la transición (art. 3º de la enmienda), la Unión tiene 30 días desde la publicación para promover el incidente sobre precatórios ya presentados, con sobrestamiento del pago, y el Judiciario vuelve a presentar la lista en 60 días, sin los que estén bajo examen. La **Resolución CNJ nº 716, del 18 de diciembre de 2026**, instituyó la Cámara de Conformidad de Precatórios y disciplinó el incidente — y registró el punto que interesa a este modelo: el precatório suspendido **permanece en la lista de orden cronológico, mantenida su posición** (art. 5º, II). Es la confirmación institucional de la tesis de este paper: se puede frenar el ritmo por acto público; el orden no se mueve en silencio.

La lección de la historia: **el ritmo de pago es una decisión política recurrente** (techos, plazos e índices cambian por enmienda). **El orden, no**: es el núcleo estable desde 1988. Es exactamente ese núcleo el que se puede sellar técnicamente.

## 3. Alternativas evaluadas

Criterios: (i) inmutabilidad verificable del orden; (ii) auditabilidad por cualquier ciudadano, sin permiso; (iii) privacidad/LGPD; (iv) costo y complejidad operativa; (v) gobernanza (quién escribe, quién valida); (vi) compatibilidad con las clases legales, cesiones y pagos parciales.

### (a) Blockchain pública sin permiso como registro de la fila
- **A favor:** resistencia a la censura, sello de tiempo público, nadie controla el registro.
- **En contra:** los datos de acreedores no pueden ir a una cadena pública inmutable (LGPD — e incluso hashes mal diseñados filtran por correlación); costo y volatilidad de tarifas; finalidad probabilística; y el punto decisivo: **la autoridad para decir quién entró en la fila es del tribunal** — una cadena pública no resuelve quién escribe la verdad, solo la congela después de escrita. Tokenizar el crédito (lo que el mercado ya hace para la negociación secundaria) es otra cosa: trata de la liquidez del acreedor, no de la integridad de la fila oficial, y la cesión tokenizada sigue dependiendo de la comunicación al tribunal para producir efectos (art. 100, §14).
- **Veredicto:** rechazada como sistema de registro. Retenida solo como **uno de los canales posibles de ancla** (publicar un hash de 32 bytes no contiene ningún dato personal).

### (b) Red permisionada (blockchain consorciada de tribunales y entes)
- **A favor:** escritores identificados, gobernanza formal, mejor privacidad que (a).
- **En contra:** el consenso entre decenas de tribunales y miles de entes es un proyecto político-institucional enorme para obtener una propiedad que un registro firmado ya ofrece: **orden total de los eventos**. Una cadena consorciada resuelve la desconfianza *entre escritores concurrentes*; aquí hay **un escritor natural por fila** (el tribunal gestor de la lista) y los demás son auditores. Añade costo, proveedores y superficie de falla sin añadir garantía al ciudadano — que, al final, confiaría igualmente en la raíz publicada.
- **Veredicto:** rechazada por exceso de máquina para el problema real.

### (c) Registro append-only con compromisos de Merkle y anclas públicas periódicas ✅
- Cada fila (ente, ejercicio) es un **registro de eventos solo-adicionable** (presentación, preferencia reconocida, cesión, pago parcial/total), encadenado por hash y firmado por el tribunal.
- Sobre las parcelas ordenadas por la clave jurídica se construye un **árbol de Merkle**; la raíz, junto con la cabeza del registro, se **publica y ancla fuera del tribunal** en periodicidad corta (p. ej. diaria) — Diario Oficial, repositorio del CNJ, espejos independientes y, opcionalmente, un sello en una blockchain pública.
- Cualquiera que tenga la raíz anclada de ayer detecta hoy cualquier reescritura: insertar, eliminar, reordenar o alterar un valor cambia la raíz; reescribir el registro rompe la cadena de hashes.
- **A favor:** auditabilidad total con tecnología banal (SHA-256), costo casi cero, privacidad preservable (hojas seudónimas), gobernanza simple (el tribunal escribe y firma; todos verifican).
- **En contra:** no impide que el tribunal *publique una fila errada desde el inicio* — impide que la **cambie sin ser percibido** (ver límites, §6).

### (d) Transparencia activa reforzada, sin criptografía de compromiso
- Publicar listas más frecuentes, en formato abierto, con historial de versiones.
- **Contra decisivo:** sin compromiso criptográfico, la "versión anterior" puede ser sustituida en la misma dirección; un historial en el sitio del propio interesado no es prueba contra él. Es el estado actual con mejor maquillaje.
- **Veredicto:** insuficiente sola; absorbida como capa de presentación del modelo (c).

## 4. El modelo elegido: Fila Única Verificable (híbrido c + gobernanza de b, sin la cadena de b)

### 4.1. Unidad y clave de ordenación
- **Unidad de fila:** (ente deudor, ejercicio presupuestario), espejando la lista única de la Resolución CNJ 303/2019.
- **Clave jurídica de ordenación** de cada parcela: `(clase, seq_presentación, parte)`, donde *clase* ∈ {0 superpreferencia, 1 alimentaria, 2 común}, *seq_presentación* es el número secuencial de recepción del oficio en el tribunal (monotónico, sin retrodatación posible en la API de escritura), y *parte* distingue la parcela superpreferencial (limitada al triple del techo de RPV) de la parcela principal, que conserva el `seq` original.
- La ordenación es **función pública y determinística de los datos de la hoja**: cualquier verificador reordena y comprueba, sin confiar en el software del tribunal.

### 4.2. Registro de eventos firmado (append-only)
Eventos: `PRESENTACION`, `PREFERENCIA_RECONOCIDA` (con fundamento), `CESION` (de/para seudónimos, posición inalterada), `PAGO_PARCIAL`, `PAGO`, `RECTIFICACION` (nunca edita el pasado: añade un evento que corrige, con referencia al evento corregido y fundamentación). Cada evento lleva el hash del anterior — reescribir cualquier evento invalida todos los siguientes.

### 4.3. Compromiso y ancla
- En cada cierre (sugerido: diario, y siempre antes de cualquier lote de pagos), el tribunal publica el **snapshot**: raíz de Merkle de las parcelas en el orden jurídico + cabeza del registro + conteos, **firmado** con la clave institucional del tribunal.
- El ancla se replica fuera del alcance del escritor: Diario Oficial, repositorio del CNJ, espejos de terceros (universidades, colegio de abogados, prensa, este proyecto) y, opcionalmente, una transacción con el hash en una blockchain pública — aquí la blockchain entra **como notario de un hash**, no como el sistema.
- En este diseño, un pago solo es válido si referencia un snapshot anclado: **se paga contra una raíz pública**, y el lote de pagos se convierte en evento del registro.

### 4.4. Lo que recibe el acreedor: prueba de posición
Al presentarse, el acreedor recibe un **recibo** (fuera del árbol público) que vincula su identidad al identificador seudónimo de la hoja. Con él, en cualquier momento, puede obtener: su **posición** en el orden jurídico y la de sus parcelas; una **prueba de inclusión de Merkle** verificable en el navegador contra la raíz anclada, sin pedir permiso a nadie; y el historial de eventos de su hoja (preferencias, cesiones, pagos parciales).

### 4.5. Detección de salto de fila (la propiedad central)
Un verificador independiente, solo con snapshots anclados y el registro público, prueba o refuta cada pago:
- **Preterición:** si un pago sale para la parcela *P* existiendo una parcela anterior abierta *A* en el orden jurídico, sin evento público que lo justifique (p. ej. un acuerdo directo formal, que es vía separada y también registrada), el verificador señala la preterición — el mismo hecho que hoy fundamenta el secuestro del art. 100, §6º, pero **detectable por cualquiera, el mismo día**, no meses después por auditoría.
- **Inserción retroactiva / reordenación:** cualquier diferencia entre la fila actual y la fila reconstruida a partir del snapshot anclado anterior + eventos posteriores rompe la verificación.
- **Doble cesión:** la hoja tiene un único titular corriente en el registro; una segunda cesión del mismo crédito aparece como evento conflictivo público, no como hecho oculto hasta el pago.

### 4.6. Privacidad (LGPD)
El árbol público contiene solo: identificador seudónimo de la requisición, ente, ejercicio, clase, secuencia, valor y estado. **Nombre, documento y datos de salud nunca entran en la hoja** — la condición de superpreferencia es atestada por el tribunal en el evento `PREFERENCIA_RECONOCIDA`, sin publicar el motivo médico. El vínculo identidad↔hoja vive en el recibo del acreedor y en los sistemas internos del tribunal, bajo la LGPD.

### 4.7. Gobernanza
- **Escribe:** el tribunal gestor de la lista (quien ya escribe hoy).
- **Firma:** la presidencia/sector de precatórios del tribunal, con clave institucional y política de rotación publicada.
- **Anclan y espejan:** el CNJ y cualquier tercero interesado — anclar es copiar un hash; cuantos más espejos, más inútil reescribir.
- **Verifica:** cualquier persona, con software abierto (el prototipo de este repositorio es la referencia mínima).

## 5. Prototipo (demostración)

`src/fila_unica/` implementa el núcleo en Python puro (solo `hashlib`/`json`): clases legales con fraccionamiento de la superpreferencia en el triple del RPV (incluida la frontera exacta de 3× RPV), cesión sin cambio de posición con rechazo y detección de doble cesión, rectificación append-only que nunca edita eventos pasados, registro encadenado por hash, árbol de Merkle ordenado por la clave jurídica, prueba de posición, detección de salto de fila (incluida la preterición parcial) y de adulteración (inserción retroactiva, reordenación y alteración de valor rompen la verificación contra el snapshot). Suite: `tests/test_queue.py` (27 tests). **Es una demostración** con valores ficticios — no es un sistema oficial, no contiene datos reales y no sustituye los sistemas de los tribunales.

## 6. Límites honestos — lo que esto NO hace

1. **No crea dinero.** Techos (EC 136/2025), plazos e índices son decisiones políticas y legislativas; la fila puede andar despacio legalmente. El modelo protege el **orden**, no el ritmo.
2. **No impide el impago ni una nueva enmienda.** Un Congreso puede cambiar la regla mañana; lo que el modelo garantiza es que el cambio tendrá que ser **público y prospectivo** para pasar la verificación — no se puede reescribir el pasado en silencio.
3. **No prueba que la fila nació correcta.** Si un precatório es omitido **antes** del primer snapshot que debería contenerlo, la prueba es sobre lo registrado. Mitigaciones: recibo de presentación con secuencia y hash entregado al acreedor en el protocolo (quien fue omitido tiene prueba propia para exigir la inclusión) y reconciliación con los oficios de los jueces de ejecución.
4. **No sustituye al Poder Judicial.** Preferencia, cesión y acuerdo siguen siendo actos jurídicos decididos por personas y jueces; el sistema registra y hace verificable — no decide.
5. **Clave comprometida es riesgo real.** La firma del snapshot exige gestión seria de claves (HSM, rotación, revocación pública); sin eso, el ancla pierde fuerza.

## 7. Hoja de ruta de adopción (propuesta)

1. **Piloto con un tribunal y un ente** (una fila, un ejercicio): publicar snapshots diarios anclados en el Diario Oficial y en un espejo externo, en paralelo a la lista actual — sin cambiar ningún sistema de registro en el primer ciclo.
2. **Recibo de presentación** al acreedor con secuencia + hash, y página pública de verificación de posición.
3. **Verificador abierto** mantenido por un tercero (CNJ/universidades/sociedad civil) reconstruyendo la fila a partir de las anclas.
4. **Normatización por el CNJ** (actualización de la Resolución 303/2019): formato del snapshot, periodicidad del ancla, política de claves.
5. **Expansión ente a ente**, con las listas legadas selladas por un snapshot inicial público e impugnable por plazo cierto.

## Fuentes verificadas (recolección el 31/12/2026; actualización el 01/01/2027)

- Constitución Federal, art. 100, *caput* y §§1º, 2º, 3º, 5º, 5º-A a 5º-F, 6º, 7º, 9º, 13, 14 y 23 ss. (texto compilado, incl. EC 62/2009, EC 94/2016, EC 113/2021, EC 136/2025 y EC 143/2026).
- EC 113/2021 (Selic; cesión) y EC 114/2021 (techo — art. 107-A del ADCT; orden del §8º).
- STF, ADIs 7047 y 7064, juicio del 30/11/2023 (techo limitado a 2022; inconstitucionalidades por arrastre; créditos extraordinarios).
- EC 136/2025, promulgada el 09/09/2025 (límites del 1%–5% de la receita corriente líquida; corte el 1º de febrero; IPCA + 2% limitados a la Selic; fin del plazo de 2029); ADI 7873 pendiente.
- EC 143/2026, promulgada el 11/12/2026 y en vigor desde su publicación (texto oficial en el Portal de Legislación de la Presidencia de la República, verificado el 01/01/2027): art. 100, §§5º-A a 5º-F (incidente de conformidad en el CNJ; cámara de conciliación para precatórios federales de elevado valor; compensación) y art. 3º de la enmienda (transición de 30/60 días).
- Resolución CNJ nº 716, del 18/12/2026 (texto oficial en el portal del CNJ, verificado el 01/01/2027): instituye, *ad referendum* del Plenario, la Cámara de Conformidad de Precatórios; art. 5º, II — el precatório suspendido permanece en la lista de orden cronológico, mantenida su posición.
- Resolución CNJ nº 303/2019, actualizada por las Resoluciones CNJ 448/2022 y 482/2022 (gestión de precatórios; momento de presentación; lista de orden cronológico, art. 53; la parcela superpreferencial mantiene la posición).
- Mercado secundario y tokenización de precatórios ya existentes en Brasil (plataformas de negociación de créditos judiciales): verificada la existencia de la práctica y su naturaleza (liquidez/cesión), sin respaldo de ninguna empresa; los porcentajes de deságio divulgados por material comercial **no** se adoptan en este paper como dato verificado.

*Fila Única de Precatórios — propuesta abierta. Cualquier tribunal, órgano, institución o persona puede aplicarla e implementarla, sin autorización.*
