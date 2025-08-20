#!/usr/bin/env python3
import requests
from bs4 import BeautifulSoup
import json
from datetime import datetime
import sys
import time

class YahooNewsScraper:
    def __init__(self):
        self.base_url = "https://news.yahoo.co.jp"
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
        }
        
    def fetch_top_news(self):
        """Yahooニュースのトップページから記事一覧を取得"""
        try:
            response = requests.get(self.base_url, headers=self.headers, timeout=10)
            response.raise_for_status()
            return response.text
        except requests.RequestException as e:
            print(f"Error fetching page: {e}", file=sys.stderr)
            return None
    
    def parse_news(self, html_content):
        """HTMLから記事情報を抽出"""
        if not html_content:
            return []
        
        soup = BeautifulSoup(html_content, 'lxml')
        news_items = []
        
        # トピックス記事を取得
        topics = soup.find_all('div', class_='sc-dAlyuH')
        for topic in topics[:8]:  # 最初の8件のトピックスを取得
            link_elem = topic.find('a')
            if link_elem:
                title = link_elem.get_text(strip=True)
                url = link_elem.get('href')
                if url and not url.startswith('http'):
                    url = self.base_url + url
                
                if title and url:
                    news_items.append({
                        'title': title,
                        'url': url,
                        'category': 'トピックス',
                        'scraped_at': datetime.now().isoformat()
                    })
        
        # メインニュース記事を取得
        main_articles = soup.find_all('article')
        for article in main_articles[:10]:  # 最初の10件を取得
            link_elem = article.find('a')
            if link_elem:
                title_elem = article.find('h1') or article.find('h2') or article.find('h3')
                if title_elem:
                    title = title_elem.get_text(strip=True)
                else:
                    title = link_elem.get_text(strip=True)
                
                url = link_elem.get('href')
                if url and not url.startswith('http'):
                    url = self.base_url + url
                
                if title and url:
                    news_items.append({
                        'title': title,
                        'url': url,
                        'category': 'メイン',
                        'scraped_at': datetime.now().isoformat()
                    })
        
        # ニュースリストアイテムを取得（より広範囲に）
        news_list_items = soup.select('li a[href*="/articles/"], div a[href*="/articles/"]')
        for item in news_list_items[:20]:  # 最初の20件を取得
            title = item.get_text(strip=True)
            url = item.get('href')
            
            if url and not url.startswith('http'):
                url = self.base_url + url
            
            if title and url and len(title) > 10:  # タイトルが短すぎるものは除外
                # 重複チェック
                if not any(news['url'] == url for news in news_items):
                    news_items.append({
                        'title': title,
                        'url': url,
                        'category': '一般',
                        'scraped_at': datetime.now().isoformat()
                    })
        
        return news_items
    
    def save_results(self, news_items, filename='output/yahoo_news.json'):
        """結果をJSONファイルに保存"""
        import os
        os.makedirs('output', exist_ok=True)
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(news_items, f, ensure_ascii=False, indent=2)
        print(f"Saved {len(news_items)} news items to {filename}")
    
    def display_results(self, news_items):
        """結果をコンソールに表示"""
        print("\n" + "="*80)
        print("Yahoo ニュース スクレイピング結果")
        print("="*80)
        print(f"取得日時: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"取得件数: {len(news_items)}件\n")
        
        for i, item in enumerate(news_items, 1):
            print(f"{i}. [{item['category']}] {item['title']}")
            print(f"   URL: {item['url']}")
            print()
    
    def run(self):
        """スクレイピングを実行"""
        print("Yahooニュースのスクレイピングを開始します...")
        
        # HTMLを取得
        html_content = self.fetch_top_news()
        if not html_content:
            print("ページの取得に失敗しました。", file=sys.stderr)
            return
        
        # ニュースを解析
        news_items = self.parse_news(html_content)
        
        if news_items:
            # 結果を表示
            self.display_results(news_items)
            
            # JSONファイルに保存
            self.save_results(news_items)
        else:
            print("ニュース記事が見つかりませんでした。")

def main():
    scraper = YahooNewsScraper()
    scraper.run()

if __name__ == "__main__":
    main()