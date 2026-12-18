# Упражнение 11

## Темата включва

- [Graph (Граф)](#graph-граф)
- [Graph representation (Представяне на граф)](#graph-representation-представяне-на-граф)
- [Breadth First Search (Обхождане в ширина)](#breadth-first-search-обхождане-в-ширина)
- [Depth First Search (Обхождане в дълбочина)](#depth-first-search-обхождане-в-дълбочина)
- [Topological sort (Топологично сортиране)](#topological-sort-топологично-сортиране)
- [Съвети за задачи](#съвети-за-задачи)
- [Задачи](#задачи)

**Драсканици от семинара (Python):** [graphs_bfs_dfs_toposort_python.excalidraw](drawings/graphs_bfs_dfs_toposort_python.excalidraw) · [всички drawings](drawings/)

Това е Python-only версия на [основния README](README.md) - само с Python код.

**Визуализации:**

- [VisuAlgo - Graph DS](https://visualgo.net/en/graphds)
- [VisuAlgo - Graph Traversal](https://visualgo.net/en/dfsbfs)
- [CS Academy - Graph Editor](https://csacademy.com/app/graph_editor/)

## Graph (Граф)

Графът е нелинейна структура от данни, която представлява връзките между отделните елементи на дадено множество. Всеки член на това множество се нарича връх ($V$), а връзката между два върха се нарича ребро ($E$).

<table>
<tr>
<td width="50%" valign="top">

### Directed graph (Ориентиран граф)

- Всяко ребро има посока.
- Ако съществува ребро от връх А до връх Б, то позволява преминаването само от А към Б.

Пример:

<img width="290" alt="Directed graph" src="media/directed_graph.svg">

Съществува път от 0 до 4, но не и от 4 до 0.

</td>
<td width="50%" valign="top">

### Undirected graph (Неориентиран граф)

- Ребрата нямат посока.
- Ако съществува ребро между връх А и връх Б, то позволява преминаването от А към Б и от Б към А.

Пример:

<img width="290" alt="Undirected graph" src="media/undirected_graph.svg">

Съществува път както от 0 до 4, така и от 4 до 0.

</td>
</tr>
</table>

### Weighted graph (Претеглен граф)

Граф, чиито ребра имат стойности. Стойностите се интерпретират като тегло, цена, разстояние и т.н. за преместването от един връх до друг по съответното ребро.

<img width="411" alt="Weighted graph" src="media/weighted_graph.svg">

### Още термини и свойства

- **Цикъл** - в един граф има цикъл, когато имаме път, който има дължина поне 2 и започва и свършва с един и същ връх.
- **Примка (self-loop)** - ребро от връх към самия него, напр. `2 → 2`.
- **Ацикличен граф** - граф без цикли.
- **Степен (Degree)** - брой ребра входящи/изходящи за даден връх.
  - **indegree** - брой входящи ребра
  - **outdegree** - брой изходящи ребра
- **Sparse граф** - граф с ниска средна стойност на степен на върховете ($E$ е от порядъка на $V$).
- **Dense граф** - граф с висока средна стойност на степен на върховете ($E$ клони към $V^2$).
- **Свързаност**
  - **свързан граф** - между всеки два върха в графа имаме път.
  - **несвързан граф** - има поне два върха, между които няма път.
    - т.е. имаме няколко компоненти на свързаност в графа.
  - **При ориентиран граф:**
    - **силно свързан граф** - има ориентиран път от всеки връх до всеки друг.
    - **слабо свързан граф** - графът е свързан, ако игнорираме посоката на ребрата.
- **DAG** - directed acyclic graph

<img width="212" alt="DAG example" src="media/dag_example.svg">

### Разлики с дърво

- В граф може да има цикли.
- Един граф не е задължително да е свързан (т.е. между всеки два върха да има път).
- Дърветата имат йерархична подредба.

## Graph representation (Представяне на граф)

### Adjacency matrix (Матрица на съседство)

- Връзките между върховете се представят чрез булева матрица ($A$).
- Ако съществува ребро от връх $V_i$ до $V_j$, клетката $A_{ij} = 1$.
- Матрицата е симетрична при ненасочен граф.
- Изисква $\mathcal{O}(V^2)$ допълнителна памет.
- Позволява константна проверка дали има ребро между два върха.
- Подходящо представяне за [_dense_](https://en.wikipedia.org/wiki/Dense_graph) графи.

Пример:

<img width="315" alt="Graph example" src="media/graph_example.svg">

```python
graph = [
    [0, 1, 1, 1],
    [1, 0, 1, 0],
    [1, 1, 0, 0],
    [1, 0, 0, 0]
]
```


### Adjacency list (Списък на съседство)

- Всеки връх съдържа списък с върховете, до които има непосредствени ребра (съседите).
- Ако съществува ребро от връх $V_i$ до $V_j$, списъкът на съседство на $V_i$ ще съдържа връх $V_j$.
- Изисква $\mathcal{O}(V + E)$ допълнителна памет.
- Не предоставя константна проверка дали има ребро между два върха (\*имплементацията със списък от сетове позволява).
- Подходящо представяне за _sparse_ графи.
- При _dense_ графи, когато $E$ клони към $V^2$, по-подходящо ще е представяне чрез матрица на съседство.

```python
graph = {
    0: set([1, 2, 3]),
    1: set([0, 2]),
    2: set([0, 1]),
    3: set([0])
}
```


### Edge list (Списък на ребрата)

- Представяме графа като списък от наредени двойки.
- Често се използва като input за построяване на графа.
- Не е полезен в повечето задачи.

```python
graph = [
    (0, 1),
    (0, 2),
    (0, 3),
    (1, 2),
]
```


### Сравнение

|                               |    Списък с ребра    |  Матрица на съседство  |          Списък на съседите          |
| ----------------------------- | :------------------: | :--------------------: | :----------------------------------: |
| Памет                         | $\mathcal{O}(E)$     | $\mathcal{O}(V^2)$     | $\mathcal{O}(E + V)$                 |
| Добавяне на ребро             | $\mathcal{O}(1)$     | $\mathcal{O}(1)$       | $\mathcal{O}(1)$                     |
| Ребро м/у два върха?          | $\mathcal{O}(E)$     | $\mathcal{O}(1)$       | $\mathcal{O}(\text{degree}(v))$      |
| Итерация на съседните върхове | $\mathcal{O}(E)$     | $\mathcal{O}(V)$       | $\mathcal{O}(\text{degree}(v))$      |

## Graph traversals (Обхождания на граф)

**Note:** BFS и DFS на граф надграждат съответните имплементации за дървета, разгледани в [упражнение 6](../../Week_06/Seminar/README.md).

### Breadth First Search (Обхождане в ширина)

Алгоритъм:

1. Разделя възлите на посетени и непосетени.
2. Започва да обхожда от подаден начален връх.
3. Добавя всички съседи, които не са посетени, към края на опашка от върхове за следващо обхождане.
4. Взима първия елемент от опашката и повтаря стъпка 3, докато има елементи в опашката.

Свойства:

- Намира най-къс път от даден възел до всички останали в непретеглен граф (всички ребра са с еднаква дължина/тежест).
- Стои в основата на по-сложни алгоритми като алгоритъма на Дейкстра.
- $\mathcal{O}(V + E)$ сложност по време и $\mathcal{O}(V)$ памет заради visited.

```python
from collections import deque

def bfs(starting_vertex, graph):
    q = deque([starting_vertex])
    visited = set([starting_vertex])

    distance = 0

    while q:
        print(f"At distance {distance}:")

        for _ in range(len(q)):
            current = q.popleft()
            print(current)

            for neighbor in graph[current]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    q.append(neighbor)

        distance += 1

bfs(0, graph)
```


Пример за следния граф с начален връх 0:

<img width="450" alt="BFS animation" src="media/bfs_animation.svg">

### Depth First Search (Обхождане в дълбочина)

Алгоритъм:

1. Разделя възлите на посетени и непосетени.
2. Започва да обхожда от подаден начален връх.
3. Добавя всички съседи, които не са посетени, към края на стек\* от върхове за следващо обхождане.
4. Взима елемента от върха на стека и повтаря стъпка 3, докато има елементи в стека.

Свойства:

- Удобен за намиране на компоненти на свързаност, проверка за цикъл в граф и топологично сортиране. (\*Забележка: Възможно е и използването на BFS за решаване на горните проблеми.)
- $\mathcal{O}(V + E)$ сложност по време и $\mathcal{O}(V)$ памет заради visited и стека.

```python
def dfs(current, visited, graph):
    print(current, end=" ")  # 0 1 2 4 5 3 6
    visited.add(current)

    for neighbor in graph[current]:
        if neighbor not in visited:
            dfs(neighbor, visited, graph)

dfs(0, set(), graph)
```

```python
def dfs_iterative(start, graph):
    visited = set()
    stack = [start]

    while stack:
        current = stack.pop()

        if current not in visited:
            print(current, end=" ")
            visited.add(current)

            for neighbor in graph[current]:
                if neighbor not in visited:
                    stack.append(neighbor)
```

Забележка: стекът е LIFO, затова итеративната версия обхожда съседите в обратен ред спрямо рекурсивната.

Анимиран пример с друг граф за DFS:

<img width="484" alt="DFS animation" src="media/dfs_animation.svg">

#### DFS/BFS в несвързан граф

Важно е да се отбележи, че горният код работи за 1 компонента на свързаност. Тъй като графът може да не е свързан, трябва да направим "wrapper" функция, която да стартира BFS/DFS/броене на компоненти/намиране на цикъл/топологично сортиране от всеки връх. Ако върхът вече е бил обходен, не се извиква функцията.

```python
def count_areas(graph):
    count = 0
    visited = set()

    for vertex in graph:
        if vertex in visited:
            continue

        dfs(vertex, visited, graph)
        count += 1

    return count
```


### Сравнение на обхожданията

|                                 | DFS                                                            | BFS                                |
| ------------------------------- | -------------------------------------------------------------- | ---------------------------------- |
| **Тип**                         | Рекурсивен/Итеративен                                          | Итеративен                         |
| **Структура от данни**          | стек                                                           | опашка                             |
| **Най-кратък път**              | не                                                             | да                                 |
| **Подходящ за намиране на път** | Ако върхът е далече                                            | Ако върхът е близо                 |
| **Сложност (време)**            | $\mathcal{O}(V + E)$                                           | $\mathcal{O}(V + E)$               |
| **Памет**                       | Максимално ниво на „дълбочина“                                 | Максимално ниво на „ширина“        |

## Topological sort (Топологично сортиране)

- Подрежда върховете, така че всеки възел се намира преди наследниците си, към които има ребра.
- Работи за [DAG](https://en.wikipedia.org/wiki/Directed_acyclic_graph) (Directed Acyclic Graph).
- Задачата може да се реши чрез DFS или BFS.

За интуиция може да представим връх 2 като _Взимане на СДА_, за което са нужни връх 1 - взимане на _УП_ и връх 4 - взимане на _ООП_. Връх 3 може да е _Бързи Алгоритми_, за които са нужни 1, 2 и 4, а 5 и 6 не зависят от _СДА_ и _БА_ - например _Джава_ и _Джава за Напреднали_, но стъпват на основите на _УП_ и _ООП_.

[Пример:](https://leetcode.com/discuss/general-discussion/1078072/introduction-to-topological-sort)

<img width="726" alt="Topological sort example" src="media/topological_sort_example.svg">

```python
def topological_dfs(current, stack, visited, graph):
    visited.add(current)

    for neighbor in graph[current]:
        if neighbor not in visited:
            topological_dfs(neighbor, stack, visited, graph)

    stack.append(current)

def topological_sort(graph):
    stack = []
    visited = set()

    for vertex in graph:
        if vertex not in visited:
            topological_dfs(vertex, stack, visited, graph)

    stack.reverse()
    return stack

topological_sort(graph_topological) # един от верните отговори, напр. [1, 4, 2, 3, 5, 6]
```


Друго възможно решение е: [1, 4, 5, 6, 2, 3]. Връщайки се на интуитивния пример, _Джава_ и _Джава за Напреднали_ нямат връзка със _СДА_ и _БА_, така че могат да бъдат разместени като групи.

Трети вариант е: [1, 4, 5, 2, 6, 3].

Тъй като не правим предварителна проверка кой от възлите е с _indegree = 0_, за да тръгнем от него, напълно възможно е алгоритъмът да започне от връх номер 2. Това по никакъв начин няма да повлияе на правилното завършване на алгоритъма и извеждането на коректно топологично сортиране, именно заради втората "wrapper" функция, която пуска _topological_dfs_ за всеки неизследван връх. Също така е напълно възможно да имаме несвързан граф, където топологичните сортирания на всяка компонента трябва да се съставят, но редът им в крайната наредба може да е произволен.

Написаният алгоритъм в snippet-а работи само ако сме сигурни, че графът е DAG. В противен случай трябва да използваме някой от следните алгоритми:

- Алгоритъм на Кан
- DFS с маркиране

Може да ги видите като псевдокод [тук](https://en.wikipedia.org/wiki/Topological_sorting).

#### Алгоритъм на Кан (BFS по indegree)

```python
from collections import deque

def kahn(graph):
    in_degree = {v: 0 for v in graph}
    for vertex in graph:
        for neighbor in graph[vertex]:
            in_degree[neighbor] += 1

    q = deque(v for v in graph if in_degree[v] == 0)

    order = []
    while q:
        current = q.popleft()
        order.append(current)

        for neighbor in graph[current]:
            in_degree[neighbor] -= 1
            if in_degree[neighbor] == 0:
                q.append(neighbor)

    if len(order) != len(graph):
        return []  # има цикъл
    return order
```

#### DFS с маркиране (откриване на цикъл)

Три състояния: `u` - неотворен, `o` - отворен (в стека), `c` - затворен. Ребро към отворен връх означава цикъл.

```python
def dfs(v, graph, state, result):
    if state[v] == 'c': return True      # готов
    if state[v] == 'o': return False     # цикъл!

    state[v] = 'o'
    for neighbor in graph[v]:
        if not dfs(neighbor, graph, state, result):
            return False
    state[v] = 'c'
    result.append(v)
    return True

def topological_sort_with_cycle_check(graph):
    state = {v: 'u' for v in graph}
    result = []

    for v in graph:
        if state[v] == 'u' and not dfs(v, graph, state, result):
            return []  # има цикъл

    result.reverse()
    return result
```

## Съвети за задачи

Имплементация на топологично сортиране с BFS, итеративно DFS и разглеждане на основни проблеми за графи в [playground-а](playground_11.ipynb).

Често срещана грешка е да не се изчиства глобалната структура, която представлява графа, при наличие на много заявки - един тест с множество графи, за всеки от които трябва да се изведе резултат.

### Recursion depth limit

При решаване на задачи с големи графи съществува възможност за увеличаване на ограничението за максимална дълбочина на рекурсията в Python чрез следния код:

```python
import sys
sys.setrecursionlimit(100_000)
```

### defaultdict за представянето на граф

Невнимателното представяне на граф чрез _defaultdict_ може да доведе до липса на самостоятелните върхове, които не са свързани с нито едно ребро.

- Така граф, който не е свързан поради наличието на единични самостоятелни върхове, ще изглежда свързан.
- Итерирането през всички върхове на графа може да доведе до _RuntimeError: dictionary changed size during iteration_, тъй като ще се създаде нов ключ при итерирането през децата на самостоятелен връх.

#### Как да избегнем проблема?

- Чрез предварително добавяне на всеки връх. Това може да се случи директно с обикновено _dictionary_.

  ```python
  graph = {node: [] for node in range(V)}
  ```

- Чрез копирането на ключовете, по които ще итерираме, в отделен списък.

  ```python
  for node in list(graph.keys()):
      dfs(node, graph)
  ```

[Пример](./Solutions/Medium/CyclicGraph/) от решенията.


## Задачи

### Easy

- [Find the Town Judge](https://leetcode.com/problems/find-the-town-judge/)
  - бонус въпрос: може ли да има двама съдии едновременно?
- [Breadth First Search: Shortest Reach](https://www.hackerrank.com/challenges/bfsshortreach/problem)
- [Find if Path Exists in Graph](https://leetcode.com/problems/find-if-path-exists-in-graph/)

### Medium

- [Count of areas](https://www.hackerrank.com/contests/sda-2021-2022-test-6-christmas/challenges/challenge-2351)
  - LeetCode аналог – [Number of Provinces](https://leetcode.com/problems/number-of-provinces/)
- [Cyclic graph](https://www.hackerrank.com/contests/sda-homework-10/challenges/-1-12)
- [Course Schedule](https://leetcode.com/problems/course-schedule/)
- [Course Schedule II](https://leetcode.com/problems/course-schedule-ii/)
- [Clone Graph](https://leetcode.com/problems/clone-graph/)
- [All Paths From Source to Target](https://leetcode.com/problems/all-paths-from-source-to-target/)
- [Премахване на ребра](https://www.hackerrank.com/contests/sda-test5-2022-2023-43wdst52/challenges/challenge-1761/problem)

# Бонус

## Бонус задачи

- [Possible Bipartition](https://leetcode.com/problems/possible-bipartition/) - Medium
  - проверка дали граф е [двуделен](https://en.wikipedia.org/wiki/Bipartite_graph)
