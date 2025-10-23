import tweepy
import pandas as pd 
import json
from datetime import datetime
import s3fs 

access_key = "Jh3Xzg0r4VB6B8q7RX6kpJCoG"
access_secret = "CcGzJznyE4O3GGT9H0uxXyp8WOeCDcqSaiXhg72OHp7vKtBh2W"
consumer_key = "1709913563240824832-mv3Bpc5Osb1s3MObmnQ3vZdaZfnGCf"
consumer_secret = "QqCTsGw5Iam39XKDvbXSGNwF2k4OP6XmYm4dKRr49OMHE"

# Twitter authentication
auth = tweepy.OAuthHandler(access_key, access_secret)   
auth.set_access_token(consumer_key, consumer_secret) 

 # # # Creating an API object 
api = tweepy.API(auth)
tweets = api.user_timeline(screen_name='@Nihar85736', 
                            # 200 is the maximum allowed count
                            count=200,
                            include_rts = False,
                            # Necessary to keep full_text 
                            # otherwise only the first 140 words are extracted
                            tweet_mode = 'extended'
                            )

print(tweets)