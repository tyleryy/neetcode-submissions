
import heapq
class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        
        count = Counter(tasks)
        maxHeap = [-cnt for cnt in count.values()] # schedule most frequent tasks first
        heapq.heapify(maxHeap)

        time = 0
        queue = deque() # pairs (-cnt, idleTime)
        # order of tasks scheduled
        # pair data is metadata to add back to the maxHeap to record the next task

        while maxHeap or queue: # if at least one is non-empty, we still have tasks to process
            time += 1
            if maxHeap:
                cnt = heapq.heappop(maxHeap) + 1 # process one task
                if cnt: # not 0
                    queue.append([cnt, time + n])
            # else:
            #     time = queue[0][1] # only one type of task left
            
            if queue and queue[0][1] == time:
                heapq.heappush(maxHeap, queue.popleft()[0])
        return time

            




