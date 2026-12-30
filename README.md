# Where are America's collectors?

**If you sold trading cards or collectibles, which states would you advertise in first?**

The obvious answer is the states with the most people. This project checks that against what people search for on Google, and the obvious answer turns out to be wrong in some big states.

The answer is on this page, so there's nothing to install.

![Map of the US showing how often people in each state search for collectibles](images/map.png)

## What I found

**1. More people does not always mean more collectors.** Georgia has 3.3 million more people than Washington, but the two states search for collectibles about the same amount. Per person, Washington searches 47% more.

![Georgia and Washington compared by population and by share of collector searches](images/georgia_vs_washington.png)

**2. Five bigger states scored at least 10% above average two years in a row:** Nevada, Washington, California, Kentucky, and Arizona.

**3. Five scored at least 15% below average two years in a row:** Mississippi, Georgia, Louisiana, Alabama, and Arkansas.

## What I would do with this

Start a small advertising test in Washington and Arizona. Run the same test in Georgia, which has more people than either one. If Washington and Arizona bring in customers for less money, search data is a better guide than population, and the rest of the budget should follow it.

## How it works

1. **Count the searches.** Google Trends shows how popular a search is in each state. I used five: Pokemon cards, Funko Pop, sports cards, comic books, and One Piece cards.
2. **Combine them into one score.** Searches that are more popular across the country count for more. A score of 100 is the US average, so 120 means 20% more interest than average.
3. **Adjust for size.** Multiplying the score by the state's population estimates its share of all US collector searches.
4. **Check it against last year.** Search data can be jumpy, so I only call a state strong or weak if it held up in both 2025 and 2026.

## What this can't tell you

- **Searching isn't buying.** This shows interest, not sales.
- **Small states are less reliable.** States marked with a * have fewer than 1.5 million people. Wyoming jumped from 80 to 123 in one year, so I left small states out of the findings. Hawaii ranked first in both years, but it is small too.
- **The word "collectibles" didn't work.** I tried it first. Wyoming scored 100 and no other state passed 28, which looks like noise. The names of actual hobbies gave steadier results.
- **It covers five hobbies.** Coins, watches, and sneakers aren't included.

## Run it yourself

This part is optional. It rebuilds the scores and both charts from the saved data.

1. Install [Python](https://www.python.org/downloads/). On Windows, tick **Add python.exe to PATH** in the installer.
2. Click the green **Code** button at the top of this page, choose **Download ZIP**, and unzip it.
3. Open a terminal in the folder that contains `hotspots.py`. On Windows, right-click inside the folder and choose **Open in Terminal**.
4. Run these two commands, one at a time:

```bash
python -m pip install pandas matplotlib
python hotspots.py
```

On a Mac, type `python3` instead of `python`. It worked if you see a list that starts with "Strong both years".

The scores for every state are in [results/state_scores.csv](results/state_scores.csv).

## Sources

- [Google Trends](https://trends.google.com/trends/explore?geo=US&q=pokemon%20cards,sports%20cards,one%20piece%20cards,funko%20pop,comic%20books), pulled December 29, 2026. "2026" is Dec 28, 2025 to Dec 27, 2026. "2025" is the 52 weeks before that.
- [US Census Bureau](https://www2.census.gov/programs-surveys/popest/datasets/2020-2025/state/totals/), 2025 state population estimates.

Everything here is public data.
