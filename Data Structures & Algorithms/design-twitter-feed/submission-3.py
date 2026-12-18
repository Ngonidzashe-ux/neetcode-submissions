class Twitter:

    def __init__(self):
        self.feed = []
        self.time = 1
        self.followings = defaultdict(set)

        
    """
    Post 
    """
    def postTweet(self, userId: int, tweetId: int) -> None:
        heapq.heappush(self.feed, (-self.time, userId, tweetId))
        self.time += 1
        
    """
    1. Go through each tweet in order
    2. If the tweet was made by someone the user follows, then add it to the feed until you are done
    2. Retrieve the top 10 but this mean
    
    """
    def getNewsFeed(self, userId: int) -> List[int]:
        result = []
        temp = []
        while self.feed:
            time, user, tweetId = heapq.heappop(self.feed)
            if user in self.followings[userId] or user == userId:
                result.append(tweetId)
            temp.append((time, user, tweetId))
            if len(result) == 10:
                break
        for elem in temp:
            heapq.heappush(self.feed, elem)
        return result

        
    """
    1. Have a dictionary that maps follower to all the people they follow
    
    """
    def follow(self, followerId: int, followeeId: int) -> None:
        self.followings[followerId].add(followeeId)

    """
    Locate the follower and remove the followee from people he follows
    """
        

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followeeId in self.followings[followerId]:
            self.followings[followerId].remove(followeeId)

        
