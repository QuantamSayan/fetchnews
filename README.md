# News Headline Scraper

A small Python script that grabs the top headlines from a news website and saves them to a text file. It uses `requests` to download the page and BeautifulSoup to pull the headlines out of the HTML.

## How to run it

```
pip install -r requirements.txt
python news_scraper.py
```

That creates `headlines.txt` in the same folder, with the headlines numbered and a timestamp at the top so you know when they were scraped.

By default it scrapes the BBC News homepage. To use a different site, change the `URL` at the top of `news_scraper.py`.

## How it's put together

The script is split into three small functions, one for each step: `fetch_html()` downloads the page, `extract_headlines()` parses it, and `save_headlines()` writes the file. I did it this way so each part can be changed without touching the others. For example, if I want to save to CSV instead of a text file, only `save_headlines()` needs to change.

Settings like the URL, output filename and request headers sit at the top of the file as constants, so nobody has to dig through the logic to change them.

## Decisions worth mentioning

**Headline tags.** Most news sites put headlines in `<h2>` tags, so that's what the script looks for first. If it finds none, it falls back to `<h3>`. Every site is different, so if you switch to another one and get nothing back, inspect the page and change the tag.

**User-Agent header.** By default `requests` announces itself as a Python script, and a lot of sites will block that. The script sends a normal browser User-Agent instead, which makes it much more likely to get the full page.

**Error handling.** The request has a 10 second timeout so it can't hang forever, and `raise_for_status()` makes it fail with a clear message on a 403 or 404 instead of quietly parsing an error page. If the page loads but no headlines are found, it says so rather than writing an empty file.

**Cleaning the results.** News pages often repeat the same headline in different sections, and some tags are empty. The script strips whitespace, skips blanks and removes duplicates while keeping the original order.

**Encoding.** The file is written as UTF-8, so headlines with accents, quotes or non-English characters don't break.

## Limitations

This only works on pages that put their headlines directly in the HTML. Sites that load content with JavaScript won't work with `requests` alone, since it doesn't run scripts. For those you'd need something like Selenium or Playwright.

It's also worth checking a site's `robots.txt` and terms before scraping it, and not running the script in a tight loop.