#include <bits/stdc++.h>

// Могат ли N студенти да се изкъпят за M минути.
bool check(long long M, const std::vector<long long>& r, long long N) {
    long long total = 0;
    for (long long ri : r) {
        total += (M + ri) / (5 + ri);
        if (total >= N) {
            return true;
        }
    }
    return total >= N;
}

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);

    long long n;
    int k;
    std::cin >> n >> k;

    std::vector<long long> r(k);
    for (int i = 0; i < k; i++) {
        std::cin >> r[i];
    }
    // Всички N студенти в най-бързата баня - горна граница за отговора.
    long long minR = *std::min_element(r.begin(), r.end());
    long long lo = 5;
    long long hi = 5 + (n - 1) * (5 + minR);
    long long answer;
    while (lo <= hi) {
        long long mid = lo + (hi - lo) / 2;
        if (check(mid, r, n)) {
            answer = mid;
            hi = mid - 1;
        }
        else {
            lo = mid + 1;
        }
    }

    std::cout << answer << '\n';

    return 0;
}
