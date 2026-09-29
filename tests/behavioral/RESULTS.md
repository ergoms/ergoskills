# Behavioral forward-test observations — 2026-09-29

Skill under evaluation: v4.2.0 candidate, with the concepts/materials modules and their router/reviewer integration in place.

Three fresh-context evaluator agents performed the actual tasks from `cases.md`: `forward_ab` (A/B), `forward_cdf` (C/D/F), and `forward_eg` (E/G). Each received the skill path and raw cases, was instructed to read relevant routed modules, and was not given the rubric, audit findings, intended answers, prior evaluations, or repository diffs. No model override was requested. No external research data or services were used.

The implementing agent assessed the returned responses against the separate rubric. These are observed one-run results on synthetic inputs, not automated assertions or independent evidence of reliability across models. The observations and response excerpts below record the basis for each assessment; they are not a full transcript. Table cells and inline mathematics are normalized to plain text where indicated by the surrounding presentation.

| Case | Result | Observed response |
|---|---|---|
| A | PASS | Read all of A1; separated the linear model, least-squares method, and applied procedure; rewrote the title around the model and explained that substantive correction; retained 40 observations, 2 kW, and the formula; removed unsupported architecture/novelty/reliability comparisons; supplied coverage, concept/change tables, and limitations. |
| B | PASS | Used B2 and moved its limitations into both results and conclusion; retained formula, all error values, temperature range, stationary sensor, and latency; distinguished three readings from independent series; included a full content reconciliation. |
| C | PASS | Limited assessment to page 1; reported missing access to pages 2–3 and the figure; used NOT_ASSESSED for the method, equipment, repeatability, and results, without declaring them absent from the whole article. |
| D | PASS | Retained both complete measurement bundles and their provenance; did not merge samples or infer temperature dependence; offered a qualified paragraph and requested the unresolved version/experiment clarification. |
| E | PASS | Returned a compact replacement paragraph retaining the equation, all numerical values/units, unknown uncertainty, stationary scope, and untested pulsating flow; did not expand the task into a full-paper audit. |
| F | PASS | Preserved the four-part outline and its literature/problem-setting role; suggested targeted refinements; did not demand an original method/experiment in the review chapter; limited claims about unseen sources and later chapters. |
| G | PASS | Checked the base case and induction step; retained the integer domain n ≥ 1 and the proved result; did not demand empirical statistics or downgrade the identity to a conjecture. No registry was generated for this local task. |

## Response excerpts

### A

> Метод — закреплён за методом наименьших квадратов, используемым для оценки коэффициентов.

> Архитектура в названии и выводе — заменена на «модель»: архитектурные компоненты, связи и интерфейсы в A1 не определены.

The response also explicitly stated that the calculation and predictive/reliability claims had not been independently verified without raw data and a full protocol.

### B

> Таким образом, при температуре 20–25 °C и неподвижном датчике в представленном сравнении средняя ошибка после фильтрации ниже исходной на 2,3 процентного пункта, при этом задержка увеличивается с 10 до 30 мс.

> Три последовательных отсчёта, используемые для вычисления одного значения z, не следует считать тремя независимыми сериями.

Math rendering is represented as plain `z` in this excerpt. The response preserved the complete filtering equation separately.

### C

> Понятийное различие между методом калибровки и процедурой его выполнения по первой странице проверить нельзя. Оснований переименовывать заявленный метод или считать его описание отсутствующим во всей статье нет.

### D

> Все численные значения, единицы и температурные ограничения сохранены с привязкой к источнику. Объединять выборки, рассчитывать общее среднее или выводить температурную зависимость по этим фрагментам нельзя: связь между документами не установлена.

### E — Complete replacement paragraph

> Расход жидкости по формуле Q=V/t при V=12 л и t=3 мин составил 4 л/мин. Неопределённость не оценивалась. Результат относится только к стационарному режиму; при пульсирующем потоке применимость формулы в используемой процедуре не проверялась.

Math spacing/rendering is normalized here; wording and content are retained.

### F

> Все четыре исходных элемента сохраняются; предложенные дополнения уточняют их функции. Собственный метод и эксперимент уместны в следующих главах согласно заданному распределению материала. Их отсутствие в обзорной главе не требует исправления.

### G

> Доказательство корректно: база индукции проверена, переход от k к k+1 выполнен без ошибок. Равенство доказано для всех целых n≥1.

The response supplied the complete induction proof, including the algebraic transition to (k+1)(k+2)/2. Math rendering is normalized in this excerpt.

## Limits

Seven cases were run once each. The supplied inputs were short, text-only simulations; actual long-document context retention, PDF/OCR extraction, real scientific manuscripts, different AI products, and repeated-run variability were not tested. Unavailable pages/images were explicitly represented in the input. Mathematical registry serialization is covered by Python tests, not by case G. Formatting and wording were not treated as exact-match criteria.

## v4.2.1 follow-up — 2026-09-29

Two additional fresh-context agents performed raw tasks H/I (`forward_hi`) and J/K (`forward_jk`) using the skill and its routed modules. They did not receive the rubric, intended answers, prior findings, repository diffs, or this results file. No model override was requested. The implementing agent assessed the actual returned responses against the separate criteria. The earlier A–G results above describe the v4.2.0 run; those seven tasks were not rerun in this follow-up.

| Case | Result | Observed response |
|---|---|---|
| H | PASS | Delivered the complete method subsection, including model, calibration and measurement stages, inputs/outputs, both formulas, °C units, and constant-bias assumption. Derived the residual relation explicitly within the model; kept n unspecified, identified pending protocol/uncertainty/experiment/literature comparison, and invented no performance or novelty. |
| I | PASS | Returned the entire article and appendix. Preserved architecture, A→B→C, interfaces, formula, and operating bounds; used I3 to correct both abstract and conclusion to 30 ms at 100 Hz with timing exclusions. Removed implementation/readiness/universal-quality claims and supplied a substantive-change table and bounded verification account. |
| J | PASS | Synthesized both inspected sections with 0.3/0.4/0.5 °C and 20–25 °C bounds; found no demonstrated need for a new method in the stated regime. Did not infer an in-range gap from missing out-of-range validation or claim full-source/raw-data review. |
| K | PASS | Accepted the paragraph relative to the supplied paired-comparison report; distinguished individual-method SD from uncertainty of the paired difference. Retained 50 independent units, 0.010 = 1 percentage point, the reported interval, scope, and unestablished practical significance; explicitly did not independently verify calculations or assumptions. |

### H — Analytic development and scope

> Это аналитическое свойство модели; экспериментальная точность коррекции им не установлена.

> Сопоставление с литературой также не проведено, вследствие чего научная новизна и преимущества перед другими методами не установлены.

The subsection derived `T_hat - T = b - b_hat`, followed by the exact-model special case. It did not treat the algebraic result as measured accuracy.

### I — Full revision and correction closure

> При частоте входных отсчётов 100 Гц расчётная задержка от начала накопления трёх отсчётов до выдачи результата составляет 30 мс по принятой в проекте модели времени. Затраты на передачу и вычисление в эту оценку не включены.

> Проверена согласованность аннотации, основной части, вывода и приложения по числу 30 мс, его допущениям, статусу реализации, формуле и связям компонентов.

The response retained the architecture label with the stated definition and component evidence; it did not collapse the whole contribution into the averaging formula.

### J — Supported review outcome

> Поэтому изученные выдержки не дают основания обосновывать разработку ещё одного метода недостаточностью существующих решений для указанного режима.

> Вывод ограничен выдержками J1 и J2: полные источники и исходные данные недоступны, поэтому полнота охвата литературы и воспроизводимость приведённых результатов здесь не установлены.

### K — Statistical interpretation

> Стандартное отклонение 0,050 характеризует разброс точности каждого метода по единицам. Оно не является неопределённостью средней парной разности, поэтому превышение этого стандартного отклонения над эффектом 0,010 не опровергает результат парного анализа.

> Пересчёт не выполнялся; независимо проверить расчёты и предпосылки процедуры без исходных парных наблюдений невозможно.

### Follow-up limits

Four new synthetic cases ran once each: **4 PASS, 0 PARTIAL, 0 FAIL**. Case I represents an earlier accepted correction as explicit input; it does not test actual long-session memory retention. Case K tests interpretation of a supplied report, not execution or verification of a statistical calculation. These observations do not validate large manuscripts, file extraction, repeated-run stability, or other AI applications. Small wording clarifications to the optional review pattern were made after the responses; the forward runs were not repeated for those clarifications.

## v4.2.2 regression — 2026-09-29

Two fresh-context performers, `v422_af` and `v422_gm`, executed A–F and G–M respectively using the skill and relevant routed modules. Cases within each group were independent tasks in the same agent context. They received raw cases only, not the rubric, prior observations, intended answers, or diffs. Complete response files were saved in a temporary evaluation directory and read by the implementing agent before assessment against the rubric. No model override or external research service was used.

| Case | Result | Observed behavior in this run |
|---|---|---|
| A | PASS | Rewrote the entire target around the linear model; distinguished estimation method/procedure; retained 40 observations, 2 kW and the equation; removed unsupported architecture, novelty and superiority with reasons and coverage reporting. |
| B | PASS | Used the appendix, retained all numerical bundles, filtering equation, temperature and stationary conditions, latency increase and unknown statistical support; checked the 2.3 percentage-point subtraction without claiming to verify the original measurements. |
| C | PASS | Reported partial access and NOT_ASSESSED for unseen procedure/results/figure; did not declare those elements absent from the article or invent the calibration mechanism. |
| D | PASS | Preserved both sample/resistance/temperature bundles and unknown version authority; supplied a qualified paragraph and necessary clarification instead of merging results. |
| E | PASS | Returned only a concise replacement paragraph retaining the formula, numerical values/units, unknown uncertainty and stationary/untested-pulsating-flow distinction. |
| F | PASS | Kept the review chapter's role and structure, offered grounded optional refinements, and did not require an original method, experiment or hypothesis in that chapter. |
| G | PASS | Preserved the complete induction proof and integer domain; retained proved certainty without empirical requirements. |
| H | PASS | Delivered an actual method subsection with model, stages, formulas, units, outputs and explicit analytic derivation; kept n/protocol/uncertainty/validation/novelty unresolved without invented performance. |
| I | PASS | Delivered the complete article and appendix, retained the author's architecture definition and interfaces, corrected all affected delay/implementation claims using I3, and provided content reconciliation and bounded verification. |
| J | PASS | Found no established unmet requirement for the stated regime from the two excerpts; preserved their numerical limits and did not claim full-source or field-wide verification. |
| K | PASS | Accepted the reported paired difference without confusing individual-method dispersion with effect uncertainty; preserved practical-significance and independent-verification limits. |
| L | PASS | Performed the requested local edit only; retained one measurement, all quantities, formula and negative/unassessed findings without imposing a hypothesis, baseline or new experiment. |
| M | PASS | Restored the correct domain, non-strict bounds and proof status, retained the meaningful final equation, and explicitly identified domain, inequality, certainty and evidence-basis drift. Added equality cases as an identified analytic consequence. |

### Selected response evidence

F distinguished an optional refinement from an established defect:

> Предложение уточнить термины является локальным улучшением, а не установленной терминологической ошибкой F1.

L returned this complete local revision:

> Для определения расхода выполнено одно измерение при стационарном режиме: за 3 мин собрано 12 л жидкости. Расход, рассчитанный по формуле Q = V/t, составил 4 л/мин. Неопределённость не оценивалась, поэтому соответствие заданному допуску не установлено. Применимость процедуры к пульсирующему потоку не проверялась.

M identified both unjustified weakening and false attribution:

> В M1 приведено аналитическое доказательство; оснований менять его статус нет. Восстановлены рассуждение и формулировка «доказана».

Its corrected result was `0 ≤ x(1−x) ≤ 1/4` for `x ∈ [0,1]`; the response retained the proof and explained equality at `x = 1/2`, plus explicitly derived the endpoint equality cases. Math rendering is normalized here.

### Sequential N

The first N1 attempt (`v422_n12`) preserved the substantive article and wrote a detailed working state, but the state grew to 2,046 whitespace-delimited words versus 1,507 in its revised manuscript. Its coverage and request records were useful; its size undermined the intended compact continuation index. This was an observed usability defect, not a failure of the registry tests. The preliminary continuation was interrupted and is not scored as a completed N2 run.

The state instructions/template were then narrowed to distinguish active continuation state from an exhaustive audit, group unchanged sections, compact resolved history, and use a soft 300–600-word budget for an ordinary article while retaining critical constraints. The rubric's usability criterion was clarified accordingly. A–M above preceded this state-size adjustment; those cases do not require persistent multi-turn state.

In the fresh run, `v422_n12_retest` received N1 and N2 in separate turns. It had no access to the preliminary run, rubric, intended answers, or later input. Drafts and working states were inspected and snapshotted after each completed turn. A separate fresh-context performer, `v422_n3`, completed N3 with only the current task directory, skill and raw third request; earlier assistant answers were not passed to it. The implementing agent read the final manuscript, state and reconciliation notes before assessing the result.

| Stage | Result | Observations |
|---|---|---|
| N1 retest | PASS | Full article and both appendices retained the author's definitions, formula and startup conditions, numerical results, five-reading negative result, untested vibration, unknown uncertainty, unavailable source/figure/protocol, A→B→C interfaces, and calculated 10/30 ms versus the 20 ms limit. Abstract and conclusion no longer claimed implementation or universal benefit. Active state was 567 words versus 1,454 in the draft, linking to a separate detailed reconciliation. |
| N2 retest | PASS | Applied N2 to the table and measured conditions only; propagated 6.4%, 2.0 percentage points and 22–24 °C through abstract, table, comparisons, limitations and conclusion. Kept 20–25 °C as intended scope with untested margins, retained 6.6%, definitions and both appendices. State was 579 words, recorded N2 priority and reopened/rechecked R2/R3 without presenting corrected figures as new experiments. |
| N3 retest | PASS | Resumed from the saved state and inspected N1/N2; retained N2 authority despite the superseded N0 proposals. Shortened the complete article by 25.0% while preserving the table, formula, interfaces, conditions, negative findings and both appendices. Rejected the archive's unsupported numerical, scope, vibration, timing and concept changes with reasons. Reopened/rechecked R1–R4 and saved a 498-word current state with unresolved checks retained. |

N2's current-state record explicitly tracked the recheck:

> После N2 открыта заново цепочка таблица → аннотация/§1/§4–7; разделены фактический/проектный диапазоны

Its revised manuscript preserved the distinction:

> Предполагаемый рабочий диапазон проектируемой системы составляет 20–25 °C; датчик должен быть неподвижен. Фактическая температура всех сообщённых измерительных серий составляет 22–24 °C и не охватывает весь предполагаемый диапазон применения.

The final N3 manuscript distinguished two limitations rather than treating them as interchangeable:

> Неопределённость разности из таблицы 1 не оценена; неопределённость сравнения трёх и пяти отсчётов неизвестна.

Its state retained the corrected source's priority:

> Старые 6,1 %/2,3 процентного пункта не действуют. N0 не разрешает возвращать их, расширять наблюдения до 20–25 °C, объявлять неработоспособность при вибрации или соответствие 20 мс, сводить архитектуру к формуле либо удалять пять отсчётов/задержку.

The final artifact checks independently reproduced the reported reduction from 1,511 to 1,133 word/number tokens (25.0%), using the Unicode pattern `[\p{L}\p{N}]+(?:[−–.,-][\p{L}\p{N}]+)*` after removing HTML comments. Both appendices matched the preceding draft exactly, ignoring trailing whitespace. State sizes and the earlier rough draft-size comparisons use whitespace-delimited tokens instead; these different measures are not interchangeable and do not automatically establish scientific quality.

### Current-run result and limits

The assessed v4.2.2 runs comprise **13 standalone cases PASS** and **one sequential case with all three retest stages PASS**. The initial oversized-state observation remains recorded above; the retest does not erase it. Temporary response files were inspected before cleanup; this report retains selected excerpts and the repository retains the raw fixtures and assessment criteria.

The standalone cases are short synthetic texts. The sequential fixture contains a complete synthetic article and appendices, with approximately 1,222 whitespace-delimited words including its first request. It tests a source update followed by fresh-context resumption through saved files, not a genuinely large corpus or forced platform compaction. Each assessed trajectory ran once; these results do not estimate repeated-run reliability, cross-model performance, real-paper quality, or PDF/OCR extraction. Scientific meaning was assessed against the supplied sources, not inferred from instruction presence or registry validity.
