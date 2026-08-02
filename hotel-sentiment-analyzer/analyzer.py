import pandas as pd

class GuestSentimentAnalyzer:
    def __init__(self):
        # Otel sektörü için temel duygu anahtar kelimeleri sözlüğü
        self.positive_keywords = ["clean", "excellent", "friendly", "great", "comfortable", "perfect", "wonderful"]
        self.negative_keywords = ["dirty", "noisy", "rude", "poor", "broken", "slow", "terrible", "expensive"]

    def analyze_review(self, review_text: str):
        text_lower = review_text.lower()
        
        pos_count = sum(1 for word in self.positive_keywords if word in text_lower)
        neg_count = sum(1 for word in self.negative_keywords if word in text_lower)
        
        if pos_count > neg_count:
            return "Positive"
        elif neg_count > pos_count:
            return "Negative"
        else:
            return "Neutral"

    def process_batch_reviews(self):
        # Simüle edilmiş misafir yorumları
        reviews = [
            {"review_id": 1, "comment": "The room was extremely clean and staff was friendly. Excellent location!"},
            {"review_id": 2, "comment": "Ac was broken and the room was very noisy. Terrible experience."},
            {"review_id": 3, "comment": "The breakfast was average, nothing special but acceptable."},
            {"review_id": 4, "comment": "Wonderful sea view and very comfortable beds. Perfect holiday!"}
        ]
        
        results = []
        for r in reviews:
            sentiment = self.analyze_review(r["comment"])
            results.append({
                "review_id": r["review_id"],
                "comment": r["comment"],
                "sentiment": sentiment
            })
            
        df = pd.DataFrame(results)
        print("--- Guest Sentiment Analysis Report ---")
        print(df)
        df.to_csv("sentiment_analysis_report.csv", index=False)

if __name__ == "__main__":
    analyzer = GuestSentimentAnalyzer()
    analyzer.process_batch_reviews()