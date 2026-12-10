class Twitter:

    def __init__(self):
        self.followingMap = {}
        self.tweetMap = {}
        self.timeline = 0

    def postTweet(self, userId: int, tweetId: int) -> None:
        if userId not in self.tweetMap:
            self.tweetMap[userId] = []
        self.tweetMap[userId].append((self.timeline, tweetId))
        self.timeline -= 1
        

    def getNewsFeed(self, userId: int) -> List[int]:
        if userId not in self.followingMap:
            self.followingMap[userId] = set()
        self.followingMap[userId].add(userId)
        minHeap = []
        res = []
        for followedUserId in self.followingMap[userId]:
            if followedUserId in self.tweetMap:
                for tweet in self.tweetMap[followedUserId]:
                    heapq.heappush(minHeap, tweet)

        while minHeap and len(res) < 10:
            res.append(heapq.heappop(minHeap)[1])
        return res

    def follow(self, followerId: int, followeeId: int) -> None:
        if followerId not in self.followingMap:
            self.followingMap[followerId] = set()
        self.followingMap[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followerId not in self.followingMap:
            return
        self.followingMap[followerId].discard(followeeId)
        
