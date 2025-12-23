# goit-algo-fp

Language: [UA](#ua-section) | [EN](#en-section)

<a id="ua-section"></a>
## Огляд (UA)
- Структура: `task_#/task_#.py` — основна логіка та демо; `task_#/test_task_#.py` — юніт-тести; `task_#/__init__.py` — пакети.
- Тести: `python -m unittest discover`.
- Залежності: ядро — стандартна бібліотека; для візуалізацій (tasks 4-5) потрібні `networkx` і `matplotlib` (логіка й тести працюють без них).
- Python: рекомендовано 3.11+.

### Запуск (UA)
1) Для візуалізацій за потреби: `pip install matplotlib networkx`
2) Демо завдання: `python task_#/task_#.py` (підставити номер).
3) Усі тести: `python -m unittest discover`.

### Завдання та детальні висновки (UA)
- Task 1 — Однозв’язний список
  Зроблено: реверс, merge-sort, злиття двох відсортованих списків; демо показує стани. Висновок: операції стабільні, інваріанти зв’язності збережені; тести покривають порядок елементів і базові мутації.
- Task 2 — Рекурсія: дерево Піфагора
  Зроблено: генерація відрізків із параметром глибини; відмальовка через `turtle`. Висновок: глибина лінійно впливає на кількість сегментів, геометрія масштабується коректно; тести контролюють довжини й точки розгалужень. Візуалізація показує готове дерево без анімації.
- Task 3 — Дейкстра з бінарною купою
  Зроблено: граф `dict-of-dicts`, `heapq` як пріоритетна черга, побудова PNG через `networkx`/`matplotlib` із підписами ребер. Висновок: найкоротші шляхи коректні для невід’ємних ваг; демо друкує ребра й дистанції, створює зображення `task_3/source/graph.png`.
- Task 4 — Візуалізація бінарної купи
  Зроблено: побудова дерева `Node` з масиву купи, рендер через `networkx`/`matplotlib`. Висновок: індексація купи збережена у структурі дерева; тести перевіряють зв’язність навіть із `None` у масиві.
- Task 5 — Візуалізація обходів дерева
  Зроблено: ітеративні BFS/DFS (черга/стек), градієнт кольорів від темного до світлого за порядком відвідування; кроки обходу зберігаються покроково у PNG і GIF у `task_5/output/`. Висновок: порядок обходу детермінований, покрокова візуалізація показує прогрес від кореня до листя.
- Task 6 — Жадібний і динамічний підхід (їжа/бюджет)
  Зроблено: жадібний вибір за калорії/вартість, DP-таблиця для максимуму калорій у бюджеті. Висновок: DP знаходить глобальний максимум калорій, greedy дає швидку евристику; обидва не перевищують бюджет. Демо показує різницю виборів.
- Task 7 — Монте-Карло для двох кубиків
  Зроблено: симуляція кидків, підрахунок емпіричних ймовірностей, таблиця у відсотках; аналітичні ймовірності для порівняння; збереження PNG, GIF та CSV у `task_7/output/`. Висновок: похибка ~O(1/√n); за 10 000 кидків типова різниця ~0.3–0.6%. Для точнішої відповідності збільшуйте `trials` (наприклад, 100 000) або задайте фіксований seed; артефакти допомагають верифікувати збіжність.

### Примітки (UA)
- Візуалізації (tasks 4-5) не потрібні для тестів, але корисні для ручної перевірки структури й порядку.
- Демо показують приклади вхідних/вихідних даних; візуальні демо відкривають вікно побудови або зберігають PNG.

---

<a id="en-section"></a>
## Overview (EN)
- Layout: `task_#/task_#.py` — main logic and demo; `task_#/test_task_#.py` — unit tests; `task_#/__init__.py` — packages.
- Tests: `python -m unittest discover`.
- Dependencies: core uses only the standard library; visuals (tasks 4-5) need `networkx` and `matplotlib` (logic and tests run without them).
- Python: 3.11+ recommended.

### Run (EN)
1) For visuals if needed: `pip install matplotlib networkx`
2) Task demo: `python task_#/task_#.py` (replace #).
3) All tests: `python -m unittest discover`.

### Tasks and detailed takeaways (EN)
- Task 1 — Singly linked list
  Done: in-place reverse, merge sort, merge two sorted lists; demo shows states. Takeaway: operations are stable, linkage invariants hold; tests cover ordering and basic mutations.
- Task 2 — Recursion: Pythagoras tree
  Done: segment generator with depth parameter; `turtle` rendering. Takeaway: depth linearly drives segment count; geometry scales correctly; tests check lengths/branch points. Visualization renders the full tree without animation.
- Task 3 — Dijkstra with binary heap
  Done: dict-of-dicts graph, `heapq` priority queue, PNG via `networkx`/`matplotlib` with edge labels. Takeaway: shortest paths are correct for non-negative weights; demo prints edges/distances and saves `task_3/source/graph.png`.
- Task 4 — Binary heap visualization
  Done: build `Node` tree from heap array, render via `networkx`/`matplotlib`. Takeaway: heap indexing is preserved in the tree; tests ensure structure even with `None` gaps.
- Task 5 — Tree traversal visualization
  Done: iterative BFS/DFS (queue/stack), dark-to-light gradient for visit order; step-by-step PNGs and GIFs in `task_5/output/` show traversal progress. Takeaway: traversal order is deterministic and visibly encoded per visit.
- Task 6 — Greedy vs dynamic programming (food/budget)
  Done: greedy by calories per cost, DP for max calories within budget. Takeaway: DP finds the global optimum, greedy is a fast heuristic; both respect the budget. Demo contrasts the selections.
- Task 7 — Monte Carlo for two dice
  Done: simulate rolls, compute empirical probabilities, percent table; analytic probabilities for comparison; save PNG, GIF, and CSV in `task_7/output/`. Takeaway: error ~O(1/√n); with 10k rolls expect ~0.3–0.6% absolute deviations. Increase `trials` (e.g., 100k) or set a fixed seed for tighter, reproducible alignment; saved artifacts document convergence.

### Notes (EN)
- Visuals (tasks 4-5) are optional for tests but useful for manual inspection of structure/order.
- Demos show sample inputs/outputs; visual demos open a render window or save PNGs.
