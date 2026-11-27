# Упражнение 8

## Темата включва

- [Динамично програмиране](#dynamic-programming-динамично-програмиране)
- [Кога една задача се решава с динамично програмиране?](#кога-една-задача-се-решава-с-динамично-програмиране)
- [Компоненти](#компоненти)
- [Подходи](#подходи)
- [Стъпки за решаване](#стъпки-за-решаване-на-такъв-тип-задачи)
- [Примери с основни задачи](#примери-с-основни-задачи)
- [Задачи с DP грид (матрица)](#задачи-с-dp-грид-матрица)
- [Задачи](#задачи)

## Dynamic programming (Динамично програмиране)

Динамичното програмиране е алгоритмична техника, при която решаваме сложен проблем, като го разделяме на подпроблеми и запазваме резултатите им.
Основната идея е всеки подпроблем да бъде решен точно веднъж и неговият резултат да бъде запазен, в случай че се нуждаем от него отново. С тази оптимизация можем да намалим сложността на някои алгоритми от експоненциална до полиномиална.

Техниката за запазване на вече получени резултати се нарича **мемоизация** (memoization). С нея печелим бързодействие за сметка на памет.

За разлика от "разделяй и владей" (divide and conquer), при динамичното програмиране подпроблемите се припокриват (поради което запазваме резултатите им).

Една от дилемите на програмирането е [Space-time tradeoff](https://en.wikipedia.org/wiki/Space%E2%80%93time_tradeoff) (компромис между време и памет).

## Кога една задача се решава с динамично програмиране?
Има две основни характеристики на проблемите, които предполагат, че задачата може да се реши с динамично програмиране:
- **Optimal substructure** (оптимална подструктура) - оптималното решение на задачата може да се намери чрез оптималните решения на нейните подзадачи, вместо да се пробват всички възможни варианти.
- **Overlapping subproblems** (припокриващи се подзадачи) - някои подзадачи трябва да бъдат пресметнати повече от веднъж, за да се реши финалният проблем.

Обикновено такива задачи търсят:
- Максимална/минимална стойност
- Брой начини да се направи нещо

## Компоненти

### State (Състояние)
Параметрите, които описват една подзадача, и стойността, която търсим за нея.
- Фибоначи: state-ът е *N*, а *F(N)* е N-тото число на Фибоначи.
- Unique Paths: state-ът е клетката *(i, j)*, а *dp[i][j]* е броят пътища до нея.

### Base case (База)
Отговорите на най-малките подзадачи, които знаем директно, без рекурентната зависимост.
- Фибоначи: *F(0) = 0* и *F(1) = 1*.
- Unique Paths: *dp[0][j] = dp[i][0] = 1*, защото до всяка клетка от първия ред или първата колона има само един път.

### Recurrence relation (Рекурентна зависимост)
Уравнение, което изразява отговора на една подзадача чрез отговорите на по-малки подзадачи.
- Фибоначи: *F(N) = F(N - 1) + F(N - 2)*
- Unique Paths: *dp[i][j] = dp[i - 1][j] + dp[i][j - 1]*

## Подходи

### Top-down approach (Отгоре надолу)
Започваме от проблема, който искаме да решим, разделяме го на подпроблеми и така рекурсивно, докато не стигнем базата. Имплементира се рекурсивно. С този подход пресмятаме само подпроблемите, които са ни нужни за финалния.

### Bottom-up approach (Отдолу нагоре)
Започваме да решаваме от най-малките проблеми и от тях постепенно решаваме по-големи, докато не решим финалния, който искаме. Имплементира се итеративно.
С този подход може да пресметнем резултатите на подпроблеми, които не са ни нужни за решаването на финалния. Полезен е, когато се нуждаем от резултатите на всички подпроблеми.

## Стъпки за решаване на такъв тип задачи
- Измисляме state
- Измисляме рекурентната зависимост
- Пробваме

## Примери с основни задачи

### Пример с Фибоначи - Memoization (Мемоизация)

- State - *F(N)* - връща N-тото число на Фибоначи
- База - *F(0)* = 0, *F(1)* = 1
- Рекурентно уравнение - *F(N)* = *F(N - 1)* + *F(N - 2)*

Рекурсивна имплементация на алгоритъма:

<details>
	<summary>C++</summary>

```c++
size_t fibonacci(size_t n) {
	if (n == 0 || n == 1) {
		return n;
	}

	return fibonacci(n - 1) + fibonacci(n - 2);
}
```
	
</details>

<details>
	<summary>Python</summary>

```python
def fibonacci(n):
    if n == 0 or n == 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)
```
	
</details>

В тази имплементация `fibonacci` се извиква многократно с един и същ входен параметър. Забележете колко пъти се пресмята `fibonacci(3)`:

<img width="500" alt="Fibonacci recursion tree" src="media/fibonacci_recursion_tree.svg" />

Затова можем да използваме **мемоизация**, за да запазваме вече пресметнатите стойности и да не се налага да ги пресмятаме втори път.

<details>
	<summary>C++</summary>
	
```c++
size_t fibonacci(size_t n) {
	if (n == 0 || n == 1) {
		return n;
	}
	static size_t dp[1000]{};

	if (dp[n] == 0) {
		dp[n] = fibonacci(n - 1) + fibonacci(n - 2);
	}

	return dp[n];
}
```

</details>

<details>
	<summary>Python</summary>

```python
memo = {}

def fibonacci(n):
    if n == 0 or n == 1:
        return n

    if n not in memo:
        memo[n] = fibonacci(n - 1) + fibonacci(n - 2)

    return memo[n]
```

</details>


При извикване с n = 5 `fibonacci(3)` ще бъде пресметнато само първия път, а следващите пъти стойността ще бъде взимана директно от кеша (cache).

### Пример с Фибоначи - Tabulation (Табулация)

Същата задача може да бъде решена и като започнем от по-малките проблеми и, надграждайки, стигнем до проблема, който искаме да решим.

<details>
	<summary>C++</summary>

```c++
long long fibonacci(size_t n) {
	if (n == 0 || n == 1) {
		return n;
	}

	long long prevPrev = 0, prev = 1, curr;
	for (size_t i = 2; i <= n; i++) {
		curr = prevPrev + prev;
		prevPrev = prev;
		prev = curr;
	}
	return curr;
}
```

</details>


<details>
	<summary>Python</summary>

```python
def fibonacci(n):
    if n == 0 or n == 1:
        return n

    prev_prev, prev = 0, 1
    for _ in range(2, n + 1):
        curr = prev_prev + prev
        prev_prev, prev = prev, curr

    return curr
```

	
</details>

## Задачи с DP грид (матрица)
Пример - [Unique Paths](https://leetcode.com/problems/unique-paths/)

Задачи, при които state-ът представлява матрица. За грид с размери $m \times n$ тези задачи имат сложност по памет $\mathcal{O}(m \cdot n)$. Много често в тези гридове ни трябва само предишният ред спрямо текущия, следователно можем да пазим само по два реда и да ги разменяме на всяка стъпка, което сваля паметта до $\mathcal{O}(n)$.

<details>
	<summary>C++</summary>

```c++
// O(m * n) memory
int uniquePaths(int m, int n) {
	vector<vector<int>> dp(m, vector<int>(n, 1));
 
	for(int i = 1; i < m; i++) {
		for(int j = 1; j < n; j++) {
			dp[i][j] = dp[i - 1][j] + dp[i][j - 1];
		}
	}
        
	return dp[m - 1][n - 1];
}


// O(n) memory
int uniquePaths(int m, int n) {
	vector<int> prev(n, 1);    

	for(int i = 1; i < m; ++i) {
		vector<int> curr(n, 1);
		for(int j = 1; j < n; ++j) {
			curr[j] = prev[j] + curr[j - 1];
		}
		prev = std::move(curr);
	}
    
	return prev[n - 1];
}

// O(n) smarter (works in some cases)
int uniquePaths(int m, int n) {
	vector<int> dp(n, 1);
	for(int i = 1; i < m; ++i) {
		for(int j = 1; j < n; ++j) {
			dp[j] += dp[j - 1];
		}
	}

	return dp[n - 1];
}
```

</details>


<details>
	<summary>Python</summary>

```python
# O(m * n) memory
def uniquePaths(m, n):
    dp = [[1] * n for _ in range(m)]

    for i in range(1, m):
        for j in range(1, n):
            dp[i][j] = dp[i - 1][j] + dp[i][j - 1]

    return dp[m - 1][n - 1]


# O(n) memory
def uniquePaths(m, n):
    prev = [1] * n

    for _ in range(1, m):
        curr = [1] * n
        for j in range(1, n):
            curr[j] = prev[j] + curr[j - 1]
        prev = curr

    return prev[-1]


# O(n) smarter (works in some cases)
def uniquePaths(m, n):
    dp = [1] * n
    for _ in range(1, m):
        for j in range(1, n):
            dp[j] += dp[j - 1]
    return dp[-1]
```

	
</details>

## Още ресурси
- [Reddit DP roadmap](https://www.reddit.com/r/leetcode/comments/14o10jd/the_ultimate_dynamic_programming_roadmap/)
- [AlgoMonster](https://algo.monster/problems/dynamic_programming_intro)

## Задачи

### Easy
- [Fibonacci Number](https://leetcode.com/problems/fibonacci-number/) (от лекции) <details><summary>Идея</summary><img width="450" alt="Fibonacci Number DP" src="media/fibonacci_number_dp.svg" /></details>
	- Подобни:
		- [Climbing Stairs](https://leetcode.com/problems/climbing-stairs/) <details><summary>Идея</summary><img width="450" alt="Climbing Stairs DP" src="media/climbing_stairs_dp.svg" /></details>
		- [Min Cost Climbing Stairs](https://leetcode.com/problems/min-cost-climbing-stairs/) <details><summary>Идея</summary><img width="520" alt="Min Cost Climbing Stairs DP" src="media/min_cost_climbing_stairs_dp.svg" /></details>

### Medium
- [Coin Change](https://leetcode.com/problems/coin-change/) (от лекции) <details><summary>Идея</summary><img width="550" alt="Coin Change DP" src="media/coin_change_dp.svg" /></details>
- [House Robber](https://leetcode.com/problems/house-robber/) <details><summary>Идея</summary><img width="420" alt="House Robber DP" src="media/house_robber_dp.svg" /></details>
	- Follow-up: [House Robber III](https://leetcode.com/problems/house-robber-iii/) <details><summary>Идея</summary><img width="460" alt="House Robber III DP" src="media/house_robber_iii_dp.svg" /></details>
		- DP върху дърво
- [Minimum Path Sum](https://leetcode.com/problems/minimum-path-sum/) (от лекции) <details><summary>Идея</summary><img width="450" alt="Minimum Path Sum DP" src="media/minimum_path_sum_dp.svg" /></details>
	- Подобни:
		- [Unique Paths](https://leetcode.com/problems/unique-paths/) <details><summary>Идея</summary><img width="420" alt="Unique Paths DP" src="media/unique_paths_dp.svg" /></details>
		- [Unique Paths II](https://leetcode.com/problems/unique-paths-ii/) <details><summary>Идея</summary><img width="400" alt="Unique Paths II DP" src="media/unique_paths_ii_dp.svg" /></details>
- [Triangle](https://leetcode.com/problems/triangle/) <details><summary>Идея</summary><img width="480" alt="Triangle DP" src="media/triangle_dp.svg" /></details>
- [Jump Game](https://leetcode.com/problems/jump-game/) <details><summary>Идея</summary><img width="420" alt="Jump Game" src="media/jump_game_dp.svg" /></details>

### Hard
- [Longest Common Subsequence](https://leetcode.com/problems/longest-common-subsequence/) (от лекции) <details><summary>Идея</summary><img width="370" alt="Longest Common Subsequence DP" src="media/longest_common_subsequence_dp.svg" /></details>
	- [Wikipedia](https://en.wikipedia.org/wiki/Longest_common_subsequence)
	- [Клип с обяснение](https://www.youtube.com/watch?v=Qf5R-uYQRPk)
	- [Longest Palindromic Subsequence](https://leetcode.com/problems/longest-palindromic-subsequence/) <details><summary>Идея</summary><img width="400" alt="Longest Palindromic Subsequence DP" src="media/longest_palindromic_subsequence_dp.svg" /></details>
		- чрез рекурентна зависимост
		- чрез LCS
- 0/1 Knapsack problem (задача за раницата) (от лекции) <details><summary>Идея</summary><img width="580" alt="0/1 Knapsack DP" src="media/knapsack_dp.svg" /></details>
	- [Клип с обяснение](https://www.youtube.com/watch?v=xOlhR_2QCXY)
	- Подобни:
		- [Partition Equal Subset Sum](https://leetcode.com/problems/partition-equal-subset-sum/) - Medium <details><summary>Идея</summary><img width="540" alt="Partition Equal Subset Sum DP" src="media/partition_equal_subset_sum_dp.svg" /></details>
		- [Target Sum](https://leetcode.com/problems/target-sum/) - Medium <details><summary>Идея</summary><img width="500" alt="Target Sum DP" src="media/target_sum_dp.svg" /></details>
- [Longest Increasing Subsequence](https://leetcode.com/problems/longest-increasing-subsequence/) (от лекции) <details><summary>Идея</summary><img width="450" alt="Longest Increasing Subsequence DP" src="media/longest_increasing_subsequence_dp.svg" /></details>

[Решения](./Solutions/README.md)

# Бонус

## Бонус задачи
- [Minimum Insertion Steps to Make a String Palindrome](https://leetcode.com/problems/minimum-insertion-steps-to-make-a-string-palindrome/) - Hard <details><summary>Идея</summary><img width="450" alt="Minimum Insertion Steps DP" src="media/minimum_insertion_steps_dp.svg" /></details>
	- Коя задача можем да преизползваме за тази?
- [Maximum Subarray](https://leetcode.com/problems/maximum-subarray/) <details><summary>Идея</summary><img width="480" alt="Maximum Subarray DP" src="media/maximum_subarray_dp.svg" /></details>
