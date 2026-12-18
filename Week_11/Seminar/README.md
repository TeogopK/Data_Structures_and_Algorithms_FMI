# Упражнение 11

## Темата включва

- [Graph (Граф)](#graph-граф)
- [Graph representation (Представяне на граф)](#graph-representation-представяне-на-граф)
- [Breadth First Search (Обхождане в ширина)](#breadth-first-search-обхождане-в-ширина)
- [Depth First Search (Обхождане в дълбочина)](#depth-first-search-обхождане-в-дълбочина)
- [Topological sort (Топологично сортиране)](#topological-sort-топологично-сортиране)
- [Съвети за задачи](#съвети-за-задачи)
- [Задачи](#задачи)

**Драсканици от семинара на група 5 и от Python:** [drawings](drawings/)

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

<details>
  <summary>C++</summary>

```c++
vector<vector<int>> graph = {
    {0, 1, 1, 1},
    {1, 0, 1, 0},
    {1, 1, 0, 0},
    {1, 0, 0, 0}
};
```

</details>

<details>
  <summary>Python</summary>

```python
graph = [
    [0, 1, 1, 1],
    [1, 0, 1, 0],
    [1, 1, 0, 0],
    [1, 0, 0, 0]
]
```

</details>

### Adjacency list (Списък на съседство)

- Всеки връх съдържа списък с върховете, до които има непосредствени ребра (съседите).
- Ако съществува ребро от връх $V_i$ до $V_j$, списъкът на съседство на $V_i$ ще съдържа връх $V_j$.
- Изисква $\mathcal{O}(V + E)$ допълнителна памет.
- Не предоставя константна проверка дали има ребро между два върха (\*имплементацията със списък от сетове позволява).
- Подходящо представяне за _sparse_ графи.
- При _dense_ графи, когато $E$ клони към $V^2$, по-подходящо ще е представяне чрез матрица на съседство.

<details>
  <summary>C++</summary>

```c++
// може и unordered_set, зависи дали ни трябва O(1) търсене дали има директен път от един връх до друг (graph[from].find(to))
unordered_map<int, vector<int>> graph = {
    {0, {1, 2, 3}},
    {1, {0, 2}},
    {2, {0, 1}},
    {3, {0}}
};
```

</details>

<details>
  <summary>Python</summary>

```python
graph = {
    0: set([1, 2, 3]),
    1: set([0, 2]),
    2: set([0, 1]),
    3: set([0])
}
```

</details>

### Edge list (Списък на ребрата)

- Представяме графа като списък от наредени двойки.
- Често се използва като input за построяване на графа.
- Не е полезен в повечето задачи.

<details>
  <summary>C++</summary>

```c++
vector<pair<int, int>> graph = {
    {0, 1},
    {0, 2},
    {0, 3},
    {1, 2}
};
```

</details>

<details>
  <summary>Python</summary>

```python
graph = [
    (0, 1),
    (0, 2),
    (0, 3),
    (1, 2),
]
```

</details>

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

<details>
  <summary>C++</summary>

```c++
void bfs(int starting_vertex, unordered_map<int, unordered_set<int>>& graph) {
    queue<int> q;
    unordered_set<int> visited;
    q.push(starting_vertex);
    visited.insert(starting_vertex);

    int distance = 0;

    while (!q.empty()) {
        int level_size = q.size();
        cout << "At distance " << distance << ":\n";

        for (int i = 0; i < level_size; ++i) {
            int current = q.front();
            q.pop();
            cout << current << "\n";

            for (int neighbor : graph[current]) {
                if (!visited.count(neighbor)) {
                    visited.insert(neighbor);
                    q.push(neighbor);
                }
            }
        }
        distance++;
    }
}
```

</details>

<details>
  <summary>Python</summary>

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

</details>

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

<details>
  <summary>C++</summary>

```c++
void dfs(int current, unordered_set<int> &visited, unordered_map<int, unordered_set<int>> &graph) {
    cout << current << " "; // 0 3 5 6 4 1 2
    visited.insert(current);

    for (int neighbor : graph[current]) {
        if (!visited.count(neighbor)) {
            dfs(neighbor, visited, graph);
        }
    }
}
```

```c++
void dfsIterative(int start, unordered_map<int, unordered_set<int>>& graph) {
    unordered_set<int> visited;
    stack<int> s;
    s.push(start);

    while (!s.empty()) {
        int current = s.top();
        s.pop();

        if (!visited.count(current)) {
            cout << current << " ";
            visited.insert(current);

            for (int neighbor : graph[current]) {
                if (!visited.count(neighbor)) {
                    s.push(neighbor);
                }
            }
        }
    }
}
```

</details>

<details>
  <summary>Python</summary>

```python
def dfs(current, visited, graph):
    print(current) # 0 1 2 4 5 3 6

    for neighbor in graph[current]:
        if neighbor not in visited:
            visited.add(neighbor)
            dfs(neighbor, visited, graph)
```

```python
def dfs_stack(starting_vertex, graph):
    stack = [starting_vertex]
    visited = set([starting_vertex])

    while stack:
        print(stack, stack[-1])
        current = stack.pop()

        for neighbor in graph[current]:
            if neighbor not in visited:
                visited.add(neighbor)
                stack.append(neighbor)
```

</details>

Анимиран пример с друг граф за DFS:

<img width="484" alt="DFS animation" src="media/dfs_animation.svg">

#### DFS/BFS в несвързан граф

Важно е да се отбележи, че горният код работи за 1 компонента на свързаност. Тъй като графът може да не е свързан, трябва да направим "wrapper" функция, която да стартира BFS/DFS/броене на компоненти/намиране на цикъл/топологично сортиране от всеки връх. Ако върхът вече е бил обходен, не се извиква функцията.

<details>
  <summary>C++</summary>

```c++
int count_areas(unordered_map<int, unordered_set<int>>& graph) {
    int count = 0;
    unordered_set<int> visited;
    // key - vertex
    for (const auto& kvp : graph) {
        if (visited.count(kvp.first)) continue;
        dfs(kvp.first, visited, graph);
        count++;
    }
    return count;
}
```

</details>

<details>
  <summary>Python</summary>

```python
def count_areas(graph):
    count = 0
    visited = set()

    for vertex in graph:
        if vertex in visited:
            continue
        visited.add(vertex)

        dfs(vertex, visited, graph)
        count += 1

    return count
```

</details>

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

<details>
  <summary>C++</summary>

```c++
void topological_dfs(int current, unordered_set<int> &visited, vector<int> &stack, unordered_map<int, unordered_set<int>> &graph) {
    visited.insert(current);

    for (int neighbor : graph[current]) {
        if (!visited.count(neighbor)) {
            topological_dfs(neighbor, visited, stack, graph);
        }
    }
    stack.push_back(current);
}

vector<int> topological_sort(unordered_map<int, unordered_set<int>> &graph) {
    vector<int> stack;
    unordered_set<int> visited;

    for (auto iter = graph.begin(); iter != graph.end(); ++iter) {
        int vertex = iter->first;
        if (!visited.count(vertex)) {
            topological_dfs(vertex, visited, stack, graph);
        }
    }

    reverse(stack.begin(), stack.end());

    return stack; // 1 4 2 3 5 6
}
```

</details>

<details>
  <summary>Python</summary>

```python
def topological_dfs(current, stack, visited, graph):
    visited.add(current)

    for neighbor in graph[current]:
        if neighbor not in visited:
            visited.add(neighbor)
            topological_dfs(neighbor, stack, visited, graph)

    stack.append(current)

def topological_sort(graph):
    stack = []
    visited = set()

    for vertex in graph:
        if vertex in visited:
            continue
        topological_dfs(vertex, stack, visited, graph)

    stack.reverse()
    return stack

topological_sort(graph_topological) # [1, 4, 2, 3, 5, 6]
```

</details>

Друго възможно решение е: [1, 4, 5, 6, 2, 3]. Връщайки се на интуитивния пример, _Джава_ и _Джава за Напреднали_ нямат връзка със _СДА_ и _БА_, така че могат да бъдат разместени като групи.

Трети вариант е: [1, 4, 5, 2, 6, 3].

Тъй като не правим предварителна проверка кой от възлите е с _indegree = 0_, за да тръгнем от него, напълно възможно е алгоритъмът да започне от връх номер 2. Това по никакъв начин няма да повлияе на правилното завършване на алгоритъма и извеждането на коректно топологично сортиране, именно заради втората "wrapper" функция, която пуска _topological_dfs_ за всеки неизследван връх. Също така е напълно възможно да имаме несвързан граф, където топологичните сортирания на всяка компонента трябва да се съставят, но редът им в крайната наредба може да е произволен.

Написаният алгоритъм в snippet-а работи само ако сме сигурни, че графът е DAG. В противен случай трябва да използваме някой от следните алгоритми:

- Алгоритъм на Кан
- DFS с маркиране

Може да ги видите като псевдокод [тук](https://en.wikipedia.org/wiki/Topological_sorting).

<details>
  <summary>C++</summary>

Имплементации на двата алгоритъма в [Implementations](./Implementations/Toposort/).

</details>

## Съвети за задачи

Имплементация на топологично сортиране с BFS, итеративно DFS и разглеждане на основни проблеми за графи в [playground-а](playground_11.ipynb). Имплементациите са на _Python_, но обясненията важат за който и да е език!

Често срещана грешка е да не се изчиства глобалната структура, която представлява графа, при наличие на много заявки - един тест с множество графи, за всеки от които трябва да се изведе резултат.

<details>
  <summary>C++</summary>

Примерни програми с разгледаните алгоритми в [Examples](./Examples/).

Задачите, свързани с графи, имат значително по-голям вход от данни, затова може да преговорите и прилагате триковете от папката [HackerrankHacks](../../Week_01/Seminar/HackerrankHacks/) от първия семинар. Основните две неща, които ще са ви полезни, са забързването на входа и използването на статична памет.

Практичен пример как влияе забързването на входа - разгледайте [решението](./Solutions/Medium/CountOfAreas/c++_solution_dfs_recursive.cpp).

</details>

<details>
  <summary>Python</summary>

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

</details>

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
