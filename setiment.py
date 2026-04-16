import pandas as pd

# Create the sentiment analysis dataset
data = {
    "input": [
        "I love this product!", 
        "This is the worst purchase I have ever made.", 
        "Not bad, but could be improved.", 
        "I am so happy with my new phone!", 
        "The service was terrible, I will never come back.", 
        "Meh, it's okay but nothing special.", 
        "Absolutely fantastic experience!", 
        "I regret buying this, it broke after one use.", 
        "I don't really have an opinion on this.", 
        "Such a great movie, I highly recommend it!"
    ],
    "output": [
        "positive", 
        "negative", 
        "neutral", 
        "positive", 
        "negative", 
        "neutral", 
        "positive", 
        "negative", 
        "neutral", 
        "positive"
    ]
}

# Create a DataFrame from the data
df = pd.DataFrame(data)

# Save to CSV
file_path = './sentiment_analysis_data.csv'
df.to_csv(file_path, index=False)

file_path
