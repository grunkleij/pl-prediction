# new_scraper.py
import pandas as pd
import time

def scrape_match_results():
    """
    Scrapes match-by-match results (including xG) for the last 6 Premier League seasons
    and saves them to a single CSV file.
    """
    seasons = ["2024-2025", "2023-2024", "2022-2023", "2021-2022", "2020-2021", "2019-2020"]
    all_matches = []

    for season in seasons:
        try:
            url = f"https://fbref.com/en/comps/9/{season}/schedule/{season}-Premier-League-Scores-and-Fixtures"
            print(f"Scraping match data for the {season} season...")
            
            # Read the main table of scores and fixtures
            tables = pd.read_html(url)
            df = tables[0]
            
            # Filter out placeholder rows and keep only played matches
            df = df[df['Wk'].notna() & (df['Wk'] != 'Wk')]
            df = df[df['Score'].notna()]
            
            # Add a season column for reference
            df['Season'] = season
            all_matches.append(df)
            
            print(f"Successfully scraped {season}.")
            time.sleep(3)
        
        except Exception as e:
            print(f"Could not scrape data for {season}. Error: {e}")

    # Combine all seasons into a single DataFrame
    final_df = pd.concat(all_matches, ignore_index=True)
    
    # Save to a single CSV file
    final_df.to_csv("all_matches.csv", index=False)
    print("\nAll match data has been saved to all_matches.csv")

if __name__ == "__main__":
    scrape_match_results()