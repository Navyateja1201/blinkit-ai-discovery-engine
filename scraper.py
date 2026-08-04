from google_play_scraper import reviews, Sort
import pandas as pd

APP_ID = "com.grofers.customerapp"


def fetch_playstore_reviews(count=300):
    """
    Fetch live Blinkit reviews from Google Play Store.
    """

    result, continuation_token = reviews(
        APP_ID,
        lang="en",
        country="in",
        sort=Sort.NEWEST,
        count=count,
    )

    reviews_list = []

    for review in result:
        reviews_list.append({
            "Source": "Google Play",
            "User": review["userName"],
            "Rating": review["score"],
            "Date": review["at"],
            "Review": review["content"],
            "Likes": review["thumbsUpCount"]
        })

    df = pd.DataFrame(reviews_list)

    return df


if __name__ == "__main__":

    df = fetch_playstore_reviews(100)

    print(df.head())

    print(f"\nFetched {len(df)} reviews.")