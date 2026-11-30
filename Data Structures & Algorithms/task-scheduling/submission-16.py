class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        counter = collections.Counter(tasks)
        available = [-val for val in counter.values()]
        heapq.heapify(available)
        cooldown = collections.deque([])

        time = 0
        while available or cooldown:
            time += 1

            if available:
                freq = heapq.heappop(available)
                if -freq > 1:
                    cooldown.append((time + n, freq + 1))

            while cooldown and cooldown[0][0] == time:
                _, freq = cooldown.popleft()
                heapq.heappush(available, freq)
        return time
