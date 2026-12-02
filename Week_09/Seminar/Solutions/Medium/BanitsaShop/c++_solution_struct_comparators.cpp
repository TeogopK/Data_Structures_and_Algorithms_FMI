// https://www.hackerrank.com/contests/sda-hw-8-2022/challenges/fullstack-developer

#include <vector>
#include <iostream>
#include <queue>

struct Task {
    int index, start, needs;
};

struct byStartComparator {
    bool operator()(const Task &left, const Task &right) {
        return left.start > right.start;
    }
};

struct byNeedIndexComparator {
    bool operator()(const Task &left, const Task &right) {
        if (left.needs == right.needs) {
            return left.index > right.index;
        }
        return left.needs > right.needs;
    }
};

std::priority_queue<Task, std::vector<Task>, byStartComparator> pqToCome;
std::priority_queue<Task, std::vector<Task>, byNeedIndexComparator> pqWaiting;

int main() {
    int N;
    std::cin >> N;

    int t, f;
    for (int i = 0; i < N; i++) {
        std::cin >> t >> f;
        pqToCome.push({i, t, f});
    }

    long long time = 0;

    while (!pqToCome.empty() || !pqWaiting.empty()) {
        while (!pqToCome.empty() && pqToCome.top().start <= time) {
            pqWaiting.push(pqToCome.top());
            pqToCome.pop();
        }

        if (pqWaiting.empty() && !pqToCome.empty()) {
            time = pqToCome.top().start;
            continue;
        }

        Task newTask = pqWaiting.top();
        pqWaiting.pop();

        std::cout << newTask.index << " ";

        time += newTask.needs;
    }
}
