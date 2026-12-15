## Практикум №10 по Структури от данни и алгоритми

Бонус тема: Range Queries

## Темата включва
- [Обща постановка на задачата](#обща-постановка-на-задачата)
- [Заявки към статичен масив](#заявки-към-статичен-масив)
- [Difference array](#difference-array)
- [Segment trees](#segment-trees)
- [Задачи в час](#задачи-в-час)
- [Допълнителни задачи](#допълнителни-задачи)

## Обща постановка на задачата
Даден е масив с n числа и се интересуваме от следния тип заявки:
- sum(a, b) - търсим сумата на елементите в интервала [a, b]
- min(a, b) - търсим минималния елемент в интервала [a, b]
- max(a, b) - търсим максималния елемент в интервала [a, b]

Най-простият начин за решаване на задачата е следният: обхождаме в един цикъл всички елементи в подинтервала [a, b].

Сложността за отговор на една заявка е O(n), а на всички q заявки - O(qn).

При големи n и q това е доста бавен подход.

## Заявки към статичен масив
Най-простата ситуация е, когато масивът е статичен, т.е. между заявките масивът остава непроменен.
За сума на подинтервал решението е просто - чрез prefix sum масив, в който prefixSum[i] е сумата на елементите от 0 до i.

Примерна имплементация:
```c++
vector<int> prefixSum(n);
prefixSum[0] = arr[0];
for (int i = 1; i < n; i++) {
    prefixSum[i] = prefixSum[i - 1] + arr[i];
}

int sum(int a, int b) {
    return a > 0 ? prefixSum[b] - prefixSum[a - 1] : prefixSum[b];
}
```
Строенето на масива отнема O(n) време.
Всяка заявка се отговаря за O(1) по следния начин:
sum(a, b) = prefixSum[b] - prefixSum[a - 1]

Тази техника може да се генерализира доста лесно и за двумерни масиви.

## Difference array
Доста често трябва да се изпълняват range update заявки една след друга. Най-интуитивното решение би било да се изпълни всяка заявка отделно, за общо време O(q * n).

Техниката с допълнителен масив (difference array), в който за константно време обновяваме само границите на range-а, свежда цялата задача до време O(q + n), защото след изпълнението на всички заявки възстановяваме масива в неговото финално състояние за време O(n) чрез prefix sum.
```c++
vector<int> diff(n, 0);

void update(int l, int r, int val) { // add val to each element in the subarray [l, r]
    diff[l] += val;

    if (r + 1 < n) { // the effect of +val is cancelled after index r, if r + 1 is in the array boundaries
        diff[r + 1] -= val;
    }
}
```
След заявките, чрез prefix sum върху diff, diff[i] е стойността, с която трябва да се промени arr[i].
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

## Segment trees
Сегментните дървета са структура от данни, която поддържа 2 операции:
- обработка на range заявка
- обновяване на стойността на елемент от масива

Сегментните дървета поддържат sum, min и max range заявки, като и заявката, и обновяването на елемент са със сложност O(log n).
Сегментното дърво е двоично дърво, в което листата са елементите на масива, а останалите върхове съдържат информацията, необходима за обработката на range заявката.
Ще предполагаме, че размерът на масива е степен на двойката, а ако не е, можем да разширим масива с нули, докато стане степен на двойката.
Ще разгледаме сегментно дърво, поддържащо sum заявки; за min и max заявки е аналогично.

Имплементация:
Пазим масив segmentTree с дължина 2n, където n е дължината на оригиналния масив (степен на двойката).
Елементите на сегментното дърво се съхраняват отгоре надолу:
- segmentTree[1] е сумата на целия масив, а segmentTree[2] и segmentTree[3] са неговите деца - сумите на лявата и дясната половина.
- Стойностите от segmentTree[n] до segmentTree[2n - 1] са стойностите на елементите на оригиналния масив.

![Сегментно дърво](media/segment_tree_example.png)

Примерна имплементация на строене:
```c++
int n = 1;
while (n < arr.size()) {
    n *= 2;
}

arr.resize(n, 0);

vector<int> segmentTree(2 * n);
for (int i = 2 * n - 1; i >= 1; i--) {
    if (i >= n) {
        segmentTree[i] = arr[i - n];
    }
    else {
        segmentTree[i] = segmentTree[2 * i] + segmentTree[2 * i + 1];
    }
}
```
При така построеното дърво забелязваме, че:
- родителят на segmentTree[k] е segmentTree[k / 2];
- ако връх е на четен индекс, той е ляво дете, а ако е на нечетен индекс - дясно дете.

Отговор на sum(a, b):
```c++
int sum(int a, int b) {
    a += n; b += n;
    int s = 0;
    while (a <= b) {
        if (a % 2 == 1) s += segmentTree[a++];
        if (b % 2 == 0) s += segmentTree[b--];
        a /= 2; b /= 2;
    }
    return s;
}
```
В началото започваме с range [a + n, b + n]. След това на всяка стъпка се качваме едно ниво нагоре в дървото, като стойностите на върховете, които не принадлежат на по-горния range, се добавят към сумата.

Обновяване на стойността на индекс k чрез добавяне на x:
```c++
void add(int k, int x) {
    k += n;
    segmentTree[k] += x;
    for (k /= 2; k >= 1; k /= 2) {
        segmentTree[k] = segmentTree[2 * k] + segmentTree[2 * k + 1];
    }
}
```
Първо обновяваме стойността на най-ниското ниво в дървото и след това обновяваме стойностите на всички вътрешни върхове нагоре по веригата до корена.
Тъй като сегментното дърво има log n нива, сложността и на двете функции е O(log n).

## Задачи в час

### Prefix sum

- [**Range Sum Query - Immutable**](https://leetcode.com/problems/range-sum-query-immutable/description/) - Easy

### Difference array

- [**Shifting Letters**](https://leetcode.com/problems/shifting-letters/description/) - Medium
- [**Corporate Flight Bookings**](https://leetcode.com/problems/corporate-flight-bookings/description/) - Medium

### Segment tree

- [**Range Sum Query - Mutable**](https://leetcode.com/problems/range-sum-query-mutable/description/) - Medium

## Допълнителни задачи

- [**Process Tasks Using Servers**](https://leetcode.com/problems/process-tasks-using-servers/description/) - Medium
