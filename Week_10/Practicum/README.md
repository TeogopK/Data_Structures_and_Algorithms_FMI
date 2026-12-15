# Бонус: Range Queries

## Обща постановка на задачата
Даден е масив с n числа и се интересуваме от следния тип заявки:
<li>sum(a,b) - търсим сумата на елементите в интервала [a, b]</li>
<li>min(a,b) - търсим минилания елемент в интервала [a, b]</li>
<li>max(a,b) - търсим максималния елемент в интервала [a, b]</li>

Най-простият начин за решаване на задачата е следният:
Обхождаме в един цикъл всички елементи в подинтервала [a, b].

Сложността за разрешаването на една заявка е O(n), а на всички заявки е 0(qn).

При големи n и q това е доста бавен подход.

## Заявки към статичен масив
Най-простата ситуация е когато масивът остава статичен, т.е. между заявките масивът остава непроменен.
За сума на подинтервал решението е просто чрез имплементация на prefix sum array.

Примерна имплементация:
```c++
vector<int> prefixSum(n + 1, 0);
prefixSum[0] = arr[0];
for (int i = 1; i <= n; i++) {
    prefixSum[i] = prefixSum[i - 1] + arr[i];
}
cout << a > 0 ? prefixSum[b] - prefixSum[a - 1] : prefixSum[b];
```
Строенето на масива отнема O(n) време.
Всяка една заявка се отговаря по следния начин:
sum(a, b) = sum(b) - sum(a)

Тази техника може да се генерализира до 2D - масиви доста лесно.

## Difference array
Доста често трябва да се изпълняват range update queries една след друга. Най-интуитивното решение би било да се изпълни всяка една заявка отделно за общо време O(q*n).
Техниката с допълнителен масив(difference array), където за константно време обновяваме само границите на range-a ни помага цялостно проблема да го сведем до време O(q + n), защото
след изпълнението на всяка заявка за време 0(n) чрез използване на prefix sum възстановяваме масива в неговото финално състояние.
```c++
vector<int> diff(n, 0);
void update(int l, int r, int val) { // add val to each element in the subarray [l, r].
    diff[l] += val;

    if (r + 1 < n) { // the effect of + val is cancelled after index r, if r + 1 is in the array boundaries.
        diff[r + 1] -= val;
    }
}
```
След заявките чрез prefix sum техника в diff масива diff[i] e стойността, с която трябва да се промени arr[i].
```c++
void reconstruct() {
    for (int i = 1; i < n; i++) {
        diff[i] += diff[i - 1];
    }
    for (int i = 0; i < n; i++) {
        arr[i] += diff[i];
    }
}
```

- [**Shifting Letters**](https://leetcode.com/problems/shifting-letters/description/)
- [**Corporate Flight Booking**](https://leetcode.com/problems/corporate-flight-bookings/description/)

## Segment trees
Сегментните дървета са структура от данни, която поддържа 2 операции:
<li>Обработка на някаква range заявка</li>
<li>Обновяване на стойността на елемент от масива</li>

Сегментните дървета поддържат sum, min, max range-queries, като и заявката и обновяването на елемент са със сложност O(logn).
Сегментното дърво е двоично дърво, при която листата са елементи от масива, а другите върхове съдържат информация, която е необходима за обработката на range-заявката.
Ще предполагаме, че размерът на масива е степен на двойката, а ако не е, то може да разширим масива с нули докато стане степен на двойката.
Ще разгледаме сегментно дърво, поддържащо sum-queries, а за min, max-queries е аналогично.


Имплементация:
Пазим масив segmentTree с дължина 2n, където n e степен на двойката и е дължината на оригиналния масив.
Елементите на сегментното дърво се съхраняват отгоре надолу.
segmentTree[1] е сумата на целия масив, а segmentTree[2] и segmentTree[3] са неговите деца, сумата на лявата и дясната половини.
Стойностите от segmentTree[n] до segmentTree[2n-1] са стойностите на елементите на оригиналния масив.

![Сегментно дърво](../Practicum/images/segmentTrere1.png)


Примерна имплементация на строене:
```c++
int n = 1;
while (n < arr.size()) {
    n *= 2;
}

arr.resize(n, 0);

vector<int>segmentTree(2 * n);
for(int i = 2 * n - 1; i >= 1; i--) {
    if (i >= n) {
        segmentTree[i] = arr[i - n];
    }
    else {
        segmentTree[i] = segmentTree[2 * i] + segmentTree[2 * i + 1];
    }
}
```
При така построеното дърво забелязваме:
<li>Родителят на tree[k] е tree[k/2]</li>
<li> Ако възел е на четен индекс то е ляво дете, а ако е на нечетен индекс, то е дясно дете</li>

Отговор на sum(a, b):
```c++
int sum(int a, int b) {
    a += n; b += n;
    int s = 0;
    while (a <= b) {
        if (a % 2 == 1) s += tree[a++];
        if (b % 2 == 0) s += tree[b--];
        a /= 2; b /= 2;
    }
    return s;
}
```
В началото започваме с range [a+n, b+n]. След това на всяка стъпка вървим нагоре по дървото, като стойностите, които не принадлежат на по-горния range се добавят.
The function maintains a range that is initially [a+n,b+n]. Then, at each step,


Update value на индекс k с добавяне на x;
```c++
void add(int k, int x) {
    k += n;
    tree[k] += x;
    for (k /= 2; k >= 1; k /= 2) {
        tree[k] = tree[2 * k]+tree[2 * k + 1];
    }
}
```
Първо обновяваме стойността на най-ниското ниво в дървото и след това обновяваме стойностите на всички вътрешни върхове нагоре по веригата до върха.
Тъй като сегментното дърво има logn нива, то сложността и на двете функции е O(logn).


## Задачи
- [Range Sum Query - Immutable](https://leetcode.com/problems/range-sum-query-immutable/description/)
- [Range Sum Query - Mutable](https://leetcode.com/problems/range-sum-query-mutable/description/)
- [Process Tasks Using Servers](https://leetcode.com/problems/process-tasks-using-servers/description/)
