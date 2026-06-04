import asyncio
from TikTokApi import TikTokApi

async def main():
    api = TikTokApi()

    trending = api.trending()
    videos = trending.videos(count=5)

    async for video in videos:  # use async iteration
        print("Video ID:", video['id'])
        print("Caption:", video['desc'])
        print("Views:", video['stats']['playCount'])
        print("Likes:", video['stats']['diggCount'])
        print("---")

# Run the async function
if __name__ == "__main__":
    asyncio.run(main())
