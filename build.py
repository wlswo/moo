#!/usr/bin/env python3
"""Moo 사이트(https://wlswo.me/moo/)를 만든다: 소개, 지원, 개인정보 처리방침. 영어(기본), 한국어, 일본어, 스페인어.

글은 모두 이 파일의 TEXT에 있다. 고친 뒤 `python3 -I build.py`를 돌리면 폴더마다 index.html이 다시 생긴다.
GitHub Pages가 main 브랜치의 이 폴더를 그대로 보여 준다(빌드 단계 없음).
가운뎃점은 쓰지 않는다(앱과 같은 규칙).
"""
import datetime
import html
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent
SITE = "https://wlswo.cloud/moo"  # 소개와 안내의 원본 주소. marketing/tools-site/deploy/apps.sh 가 여기에 올린다
PAPERS = "https://wlswo.me/moo"  # 지원과 개인정보 처리방침은 스토어와 앱에 적힌 이 주소가 원본이다
STORE = ""  # 출시한 뒤 https://apps.apple.com/app/id6849076683 을 적으면 받기 버튼이 나온다.
MAIL = "moo@wlswo.me"
LANGS = ["en", "ko", "ja", "es"]
NAMES = {"en": "English", "ko": "한국어", "ja": "日本語", "es": "Español"}
GUIDE_PAGE = "guide/auto-log/"
PAGES = ["", GUIDE_PAGE, "support/", "privacy/"]
LOCALES = {"en": "en_US", "ko": "ko_KR", "ja": "ja_JP", "es": "es_ES"}

TEXT = {
    "en": {
        "nav": ("Support", "Privacy"),
        "home_title": "Moo: AI Budget App and Expense Tracker for iPhone",
        "home_desc": "Log spending by chat or a receipt photo and see what you can spend each day. No bank account to link, no sign-up, no ads. Your records are stored on your iPhone.",
        "support_title": "Support",
        "support_lead": "Moo is a budget app: set your daily amount first and see how much you'll have by payday and in a year.",
        "support_mail": "Email <a class=\"link\" href=\"mailto:{m}\">{m}</a>. We usually reply within a few days. In the app: Me, Settings, Contact us.",
        "faq_title": "FAQ",
        "faq": [
            ("How is my daily budget worked out?", "Moo takes your income, subtracts your bills and what you want to save, and works out the most you can spend each day. Tap “See how it's calculated” on the Home card to see every step."),
            ("What happens to money I don't spend?", "It isn't carried over to tomorrow. On payday, what's left is added to your savings."),
            ("What's the difference between free and Moo Pro?", "Free includes the daily budget, manual logging, the calendar and weekly report, bills and subscriptions, 1 goal and 3 receipts a month. Moo Pro removes the receipt and goal limits and adds installments and card bills, auto-logging, future savings, buying options and spending insights. The first 7 days are free. You can try a little chat with moo for free. Moo Pro adds logging by chat, and Moo AI Pro adds money advice and memory on top of everything in Moo Pro. Each plan has a weekly chat limit."),
            ("How do I cancel my subscription?", "Go to Me, Settings, Manage subscription, or open iPhone Settings, tap your name, then Subscriptions. Cancel at least 24 hours before the period ends to avoid the next charge."),
            ("How do I restore a purchase?", "Go to Me, Settings, Restore purchases. Use the same Apple Account you subscribed with."),
            ("How do I log payments automatically?", "Go to Me, Auto-log Apple Pay, and follow the steps to connect a shortcut. In Korea, card payment texts can be logged too. This is a Moo Pro feature."),
            ("The widget isn't updating", "Open the app once. The widget updates right away."),
            ("How do I move to a new iPhone?", "Go to Me, Settings, Create backup file and save it. On the new iPhone, tap Restore from backup and pick that file. A full iPhone backup moves Moo's data too."),
            ("Languages and currency", "Moo follows your iPhone's language: English, Korean, Japanese or Spanish, and English for other languages. Change the currency in Me, Settings, Currency."),
            ("Where is my data?", "It's stored on this iPhone. When you chat with moo, only what's needed to answer is sent to an AI service. Deleting the app deletes what's on your iPhone. See the privacy policy for details."),
        ],
        "privacy_title": "Privacy Policy",
        "updated": "Last updated: December 24, 2026",
        "privacy_lead": "Your Moo records are stored on your iPhone. Only if you agree to chat with moo is what the chat needs sent to an AI service. We don't sell personal information or use it for advertising.",
        "privacy": [
            ("Records are stored on your iPhone", "The name, age, job, spending habits, income, bills, goals, spending and receipt photos you enter, what moo remembers and your chats are stored on this iPhone. There's no sign-up, analytics or advertising."),
            ("Camera and receipts", "The camera is used only to photograph receipts and photos you attach to a chat. Receipt text is read on your iPhone, and receipt photos are kept only inside the app. Photos attached to a chat are covered under Chatting with moo below."),
            ("Auto-log", "Card payment texts or Apple Pay payments reach Moo only when a shortcut you set up passes them to the app. Only the amount, store name and card name are read, on your iPhone."),
            ("Widget", "A few numbers for the widget, such as what's left for today, are kept in a shared app space on the same iPhone."),
            ("Chatting with moo (optional)", "Chat turns on only after you agree the first time you send a message. If you don't agree, every other part of the app still works. When you chat, we use what you say, photos you attach, the recent conversation and its summary, the records and budget looked up, details related to your question (such as name, age, job, income, savings, debt, bills and goals) and what moo remembers, only to write the answer. moo's words in the weekly review use that week's totals and what moo remembers. Place names may reveal health or beliefs. Long numbers such as card, account and phone numbers are hidden on your iPhone before sending, but some may be missed. If you ask for current information such as news or prices, the AI service turns that question into a web search. Your records, the details you entered in the app and what moo remembers are not used for the search."),
            ("Who receives it", "This goes through the Moo server, over encrypted connections, to Anthropic, PBC (USA), which provides the AI service. It's sent each time you chat, stored in the US and may be processed in other countries. Anthropic deletes it within 30 days and doesn't use it to train AI. Content flagged for breaking its usage rules may be kept for up to 2 years, and the related scores for up to 7 years, or longer if the law requires. You can reach Anthropic about privacy at privacy@anthropic.com. If you don't want this, don't agree. After agreeing, you can stop at any time in Me, Settings, Withdraw chat consent."),
            ("What the Moo server keeps", "The Moo server doesn't store your chats or records. To count usage limits it stores only your App Store purchase number, plan, usage (number of messages and cost) and refunded purchase numbers. The server runs on Oracle Cloud in South Korea, and access logs (IP address and time) are kept for about 2 weeks for security. Email us at the address below and we'll delete them. To receive news about prices and benefits in AI Pro, only your iPhone's region (country) is sent. Matching it to your age, job, income and bills happens on your iPhone."),
            ("Backups", "Backup files and CSV exports are made only when you create them, and you choose where they're saved. If iPhone backup (iCloud or a computer) is on, Moo's data is included in that backup."),
            ("Notifications", "Reminders are scheduled on your iPhone. Moo doesn't use a push notification server."),
            ("Payments", "Moo Pro and Moo AI Pro are sold by Apple through the App Store. Moo only checks whether your subscription is active and its purchase number, and can't see payment details such as your card."),
            ("Email", "We receive email only when you send it, and use it only to reply. It's kept only as long as needed to answer, and deleted whenever you ask at the address below."),
            ("Deleting your data", "Tap Me, Settings, Delete all data, or delete the app, and everything on your iPhone is deleted. You can also delete chats and memories separately in the app. What was already sent to the AI service is deleted when the period above ends."),
            ("Your rights", "You can ask us to show, correct, delete or stop using your personal information at the address below. You can withdraw your chat consent in the app at any time, and nothing more is sent after that. You can also contact the data protection authority where you live."),
            ("Changes", "If this policy changes, the new version will be posted on this page with a new date."),
        ],
        "contact": "Contact",
        "home": "Home",
    },
    "ko": {
        "nav": ("지원", "개인정보 처리방침"),
        "home_title": "Moo: 말하면 적어 주는 AI 가계부 앱",
        "home_desc": "쓴 돈을 말하거나 영수증을 찍으면 적히는 아이폰 가계부 앱이에요. 카드 결제 문자 자동 기록, 하루 예산, 고정비와 구독 관리까지. 가입 없이 무료로 시작해요.",
        "support_title": "지원",
        "support_lead": "Moo는 하루에 쓸 돈을 먼저 정하면 월급날까지, 1년 뒤에 얼마가 모이는지 보여주는 가계부예요.",
        "support_mail": "<a class=\"link\" href=\"mailto:{m}\">{m}</a>로 보내 주세요. 보통 며칠 안에 답장드려요. 앱에서는 마이, 설정, 문의하기에서 보낼 수 있어요.",
        "faq_title": "자주 묻는 질문",
        "faq": [
            ("하루 예산은 어떻게 정해지나요?", "수입에서 고정비와 모을 돈을 빼고, 남은 생활비로 하루에 쓸 수 있는 돈을 계산해요. 홈 카드의 “계산 기준 보기”에서 계산 과정을 모두 볼 수 있어요."),
            ("아낀 돈은 어떻게 되나요?", "오늘 아낀 돈을 내일 예산에 더하지는 않아요. 월급날에 남은 돈을 모아 둔 돈에 더해요."),
            ("무료와 Moo Pro는 무엇이 다른가요?", "무료로 하루 예산, 직접 기록, 기록 달력과 주간 리포트, 고정비와 구독 관리, 목표 1개, 영수증 월 3장을 쓸 수 있어요. Moo Pro는 영수증과 목표 제한이 없고 할부와 카드값, 자동 기록, 미래 자산, 구매 방법 비교, 소비 분석을 쓸 수 있어요. 처음 7일은 무료예요. moo와의 대화는 무료로도 조금 해 볼 수 있고, Moo Pro에서는 말로 기록하기를, Moo AI Pro에서는 상담과 기억까지 쓸 수 있어요. Moo AI Pro에는 Moo Pro의 기능이 모두 들어 있어요. 요금제마다 한 주에 대화할 수 있는 양이 정해져 있어요."),
            ("구독을 해지하려면?", "마이, 설정, 구독 관리로 가거나 iPhone 설정에서 내 이름, 구독으로 가서 해지해요. 기간이 끝나기 24시간 전까지 해지하면 다음 결제가 되지 않아요."),
            ("구매를 복원하려면?", "마이, 설정, 구매 복원을 눌러 주세요. 구독한 Apple 계정과 같은 계정이어야 해요."),
            ("결제를 자동으로 기록하려면?", "마이, 카드 결제 문자 자동 기록에서 안내대로 단축어를 연결해 주세요. 한국 밖에서는 Apple Pay 결제를 기록해요. Moo Pro 기능이에요."),
            ("위젯 숫자가 안 바뀌어요", "앱을 한 번 열어 주세요. 위젯도 바로 바뀌어요."),
            ("새 iPhone으로 옮기려면?", "마이, 설정, 백업 파일 만들기로 파일을 저장하고, 새 iPhone에서 백업에서 복원을 눌러 그 파일을 고르세요. iPhone 전체 백업으로 옮기면 기록도 같이 옮겨져요."),
            ("언어와 돈 단위는요?", "앱은 iPhone의 언어를 따라요. 한국어, 영어, 일본어, 스페인어이고 그 밖의 언어에서는 영어로 나와요. 돈 단위는 마이, 설정, 돈 단위에서 바꿔요."),
            ("데이터는 어디에 있나요?", "기록은 내 iPhone 안에 저장돼요. moo와 대화할 때 답에 필요한 내용만 AI로 보내요. 앱을 지우면 iPhone에 저장된 기록도 함께 지워져요. 자세한 내용은 개인정보 처리방침에 있어요."),
        ],
        "privacy_title": "개인정보 처리방침",
        "updated": "최종 수정일: 2026년 12월 24일",
        "privacy_lead": "Moo의 기록은 사용자의 iPhone에 저장됩니다. moo와의 대화에 동의한 경우에만 대화에 필요한 내용을 AI 서비스로 보냅니다. 개인정보를 판매하지 않고 광고에 쓰지 않습니다.",
        "privacy": [
            ("기록은 iPhone에 저장됩니다", "사용자가 넣은 이름, 나이, 직업, 소비 습관, 수입, 고정비, 목표, 쓴 돈, 영수증 사진, moo가 기억하는 것과 대화는 이 iPhone 안에 저장됩니다. 회원 가입, 분석 도구, 광고가 없습니다."),
            ("카메라와 영수증", "카메라는 영수증과 대화에 붙일 사진을 찍을 때만 씁니다. 영수증의 글자는 iPhone 안에서 읽으며, 영수증 사진은 앱 안에만 저장됩니다. 대화에 붙인 사진은 아래 moo와의 대화를 따릅니다."),
            ("자동 기록", "카드 결제 문자나 Apple Pay 결제는 사용자가 직접 만든 단축어가 앱에 넘겨줄 때만 받습니다. 금액, 가게 이름, 카드 이름만 iPhone 안에서 읽습니다."),
            ("위젯", "위젯에 보여 줄 숫자 몇 개(오늘 남은 예산 등)만 같은 iPhone 안의 앱 공용 공간에 둡니다."),
            ("moo와의 대화(선택)", "대화는 처음 말을 보낼 때 동의한 뒤에만 켜집니다. 동의하지 않아도 가계부의 다른 기능은 모두 쓸 수 있습니다. 대화하면 사용자가 한 말, 첨부한 사진, 최근 대화와 그 요약, 조회한 기록과 예산, 물은 것과 관련된 정보(이름, 나이, 직업, 수입, 모은 돈, 빚, 고정비, 목표 등), moo가 기억하는 것을 답을 만드는 데만 씁니다. 한 주 돌아보기의 moo의 말에는 그 주의 합계와 기억을 씁니다. 가게 이름에서 건강이나 신념이 드러날 수 있습니다. 카드, 계좌, 전화번호 같은 긴 번호는 보내기 전에 iPhone에서 가리지만 모두 찾지 못할 수 있습니다. 뉴스나 시세처럼 최신 정보를 물으면 AI 서비스가 그 질문으로 검색어를 만들어 인터넷을 찾습니다. 이때 가계부 기록과 앱에 넣은 정보, 기억은 쓰지 않습니다."),
            ("누구에게 보내나요", "위 내용은 Moo 서버를 거쳐 AI 서비스를 제공하는 Anthropic, PBC(미국)에 암호화된 통신으로 전달됩니다. 대화할 때마다 전달되며, 미국에 저장되고 다른 나라에서 처리될 수 있습니다. Anthropic은 받은 내용을 최대 30일 보관한 뒤 삭제하고 AI 학습에 쓰지 않습니다. 이용 규칙을 어긴 것으로 판정된 내용은 최대 2년, 그 판정 점수는 최대 7년 보관할 수 있고, 법이 요구하면 더 보관할 수 있습니다. Anthropic의 개인정보 문의처는 privacy@anthropic.com입니다. 원하지 않으면 동의하지 않으면 됩니다. 동의한 뒤에도 마이, 설정, 대화 동의 취소에서 언제든 멈출 수 있습니다."),
            ("Moo 서버에 남는 것", "Moo 서버는 대화와 가계부 내용을 저장하지 않습니다. 한도를 세기 위해 App Store의 구매 번호, 요금제, 사용량(횟수와 비용), 환불한 구매 번호만 저장합니다. 서버는 대한민국에 있는 Oracle Cloud에서 운영하며, 보안을 위해 접속 기록(IP 주소, 시각)을 약 2주 보관합니다. 아래 주소로 요청하면 삭제합니다. AI Pro에서 요금이나 지원 제도 소식을 받을 때는 iPhone의 지역(나라)만 보내며, 나이, 직업, 수입, 고정비와 맞춰 보는 일은 iPhone 안에서 합니다."),
            ("백업", "백업 파일과 CSV는 사용자가 직접 만들 때만 만들어지고, 저장할 곳도 사용자가 고릅니다. iPhone 백업(iCloud 또는 컴퓨터)을 켜 두었다면 Moo의 데이터도 그 백업에 포함됩니다."),
            ("알림", "알림은 iPhone 안에서 예약합니다. 푸시 알림 서버는 쓰지 않습니다."),
            ("결제", "Moo Pro와 Moo AI Pro 구독은 App Store를 통해 Apple이 판매합니다. Moo는 구독이 활성화되어 있는지와 구매 번호만 확인하며, 카드 같은 결제 정보는 볼 수 없습니다."),
            ("이메일 문의", "사용자가 직접 보낸 경우에만 받으며 답변에만 씁니다. 답변에 필요한 동안만 보관하고, 아래 주소로 요청하면 언제든 삭제합니다."),
            ("데이터 삭제", "마이, 설정, 모든 데이터 삭제를 누르거나 앱을 삭제하면 iPhone의 모든 데이터가 지워집니다. 대화와 기억은 앱에서 따로 지울 수도 있습니다. 이미 AI 서비스로 보낸 내용은 위의 보관 기간이 지나면 지워집니다."),
            ("사용자의 권리", "개인정보의 열람, 정정, 삭제, 처리 정지를 아래 주소로 요청할 수 있습니다. 대화 동의는 앱에서 언제든 취소할 수 있고, 취소하면 더 보내지 않습니다. 사는 곳의 개인정보 감독 기관에 문의하거나 신고할 수도 있습니다."),
            ("방침이 바뀔 때", "이 방침을 바꾸면 이 페이지에 올리고 최종 수정일을 고칩니다."),
        ],
        "contact": "문의",
        "home": "소개",
    },
    "ja": {
        "nav": ("サポート", "プライバシーポリシー"),
        "home_title": "Moo: 話すだけで記録できるAI家計簿アプリ",
        "home_desc": "使ったお金を話すか、レシートを撮るだけで記録できるiPhoneの家計簿アプリ。1日の予算、固定費とサブスクの管理、Apple Payの自動記録まで。登録不要、無料で始められます。",
        "support_title": "サポート",
        "support_lead": "Mooは、1日に使う金額を先に決めると、給料日までと1年後にいくら貯まるかがわかる家計簿アプリです。",
        "support_mail": "<a class=\"link\" href=\"mailto:{m}\">{m}</a> までお送りください。通常、数日以内にお返事します。アプリでは、マイ、設定、お問い合わせから送れます。",
        "faq_title": "よくある質問",
        "faq": [
            ("1日の予算はどうやって決まりますか？", "収入から固定費と貯めたい金額を引き、残りの生活費で1日に最大いくらまで使えるかを計算します。ホームのカードの「計算の基準を見る」で、計算の流れをすべて確認できます。"),
            ("使わなかったお金はどうなりますか？", "翌日には繰り越しません。給料日に、残ったお金を貯金に加えます。"),
            ("無料版とMoo Proの違いは？", "無料で、1日の予算、手入力の記録、カレンダーと週間レポート、固定費とサブスクの管理、目標1つ、レシート月3枚が使えます。Moo Proでは、レシートと目標の制限がなくなり、分割払いとカードの引き落とし、自動記録、将来の資産、買い方の比較、支出の分析が使えます。最初の7日間は無料です。mooとの会話は無料で少し試せます。Moo Proでは会話での記録、Moo AI Proでは相談と記憶も使えます。Moo AI ProにはMoo Proの機能がすべて含まれます。プランごとに1週間に使える量が決まっています。"),
            ("サブスクリプションを解約するには？", "マイ、設定、サブスクリプションを管理、またはiPhoneの設定で自分の名前、サブスクリプションから解約できます。期間が終わる24時間前までに解約すると、次の請求はありません。"),
            ("購入を復元するには？", "マイ、設定、購入を復元を押してください。購入したときと同じAppleアカウントが必要です。"),
            ("支払いを自動で記録するには？", "マイ、Apple Payの支払いを自動記録で、ショートカットをつなぐ手順に従ってください。Moo Proの機能です。"),
            ("ウィジェットの数字が変わりません", "アプリを一度開いてください。ウィジェットもすぐに更新されます。"),
            ("新しいiPhoneに移すには？", "マイ、設定、バックアップファイルを作成でファイルを保存し、新しいiPhoneでバックアップから復元を押してそのファイルを選んでください。iPhone全体のバックアップで移しても、データは一緒に移ります。"),
            ("言語とお金の単位は？", "アプリはiPhoneの言語に合わせます。日本語、英語、韓国語、スペイン語に対応し、それ以外の言語では英語で表示されます。お金の単位は、マイ、設定、お金の単位で変えられます。"),
            ("データはどこにありますか？", "このiPhoneの中に保存されます。mooと会話すると、答えに必要なものだけをAIに送ります。アプリを削除するとiPhoneのデータも一緒に消えます。詳しくはプライバシーポリシーをご覧ください。"),
        ],
        "privacy_title": "プライバシーポリシー",
        "updated": "最終更新日：2026年12月24日",
        "privacy_lead": "Mooの記録はお使いのiPhoneに保存されます。mooとの会話に同意した場合にのみ、会話に必要な内容をAIサービスへ送ります。個人情報を販売したり、広告に使ったりすることはありません。",
        "privacy": [
            ("記録はiPhoneに保存されます", "入力した名前、年齢、職業、お金の使い方、収入、固定費、目標、支出、レシートの写真、mooが覚えていること、会話は、このiPhoneの中に保存されます。会員登録、分析ツール、広告はありません。"),
            ("カメラとレシート", "カメラはレシートと、会話に付ける写真を撮るときだけ使います。レシートの文字はiPhoneの中で読み取り、レシートの写真はアプリの中だけに保存されます。会話に付けた写真は、下のmooとの会話のとおりに扱います。"),
            ("自動記録", "カードの支払いメッセージやApple Payの支払いは、ユーザーが作成したショートカットがアプリに渡したときだけ受け取ります。金額、お店の名前、カードの名前だけをiPhoneの中で読み取ります。"),
            ("ウィジェット", "ウィジェットに表示するいくつかの数字（今日の残りなど）だけを、同じiPhoneの中のアプリ共有領域に置きます。"),
            ("mooとの会話（任意）", "会話は、初めてメッセージを送るときに同意した後にのみ有効になります。同意しなくても、ほかの機能はすべて使えます。会話すると、話した内容、付けた写真、最近の会話とその要約、調べた記録と予算、質問に関係する情報（名前、年齢、職業、収入、貯金、借金、固定費、目標など）、mooが覚えていることを、答えを作るためだけに使います。週間のふりかえりのmooのひとことには、その週の合計と覚えていることを使います。お店の名前から健康や信条がわかることがあります。カード、口座、電話番号などの長い番号は送る前にiPhoneで隠しますが、すべてを見つけられないことがあります。ニュースや相場などの最新情報をたずねると、AIサービスがその質問から検索語を作ってインターネットで調べます。このとき、家計簿の記録、アプリに入れた情報、覚えていることは使いません。"),
            ("送り先", "上の内容は、Mooのサーバーを通して、AIサービスを提供するAnthropic, PBC（アメリカ）へ暗号化された通信で送られます。会話のたびに送られ、アメリカに保存され、ほかの国で処理されることがあります。Anthropicは受け取った内容を30日以内に削除し、AIの学習には使いません。利用規約違反と判定された内容は最長2年、その判定スコアは最長7年保管されることがあり、法律が求める場合はさらに長く保管されることがあります。Anthropicの個人情報に関するお問い合わせ先はprivacy@anthropic.comです。望まない場合は、同意しないでください。同意した後も、マイ、設定、会話の同意を取り消すから、いつでも止められます。"),
            ("Mooのサーバーに残るもの", "Mooのサーバーは会話や家計簿の内容を保存しません。上限を数えるため、App Storeの購入番号、プラン、使用量（回数と費用）、返金された購入番号だけを保存します。サーバーは韓国にあるOracle Cloudで運用し、セキュリティのためアクセス記録（IPアドレスと時刻）を約2週間保管します。下のアドレスへご依頼いただければ削除します。AI Proで料金や支援制度のお知らせを受け取るときは、iPhoneの地域（国）だけを送信します。年齢、職業、収入、固定費との照合はiPhoneの中で行います。"),
            ("バックアップ", "バックアップファイルとCSVは、ユーザーが作成したときだけ作られ、保存先もユーザーが選びます。iPhoneのバックアップ（iCloudまたはコンピュータ）をオンにしている場合、Mooのデータもそのバックアップに含まれます。"),
            ("通知", "通知はiPhoneの中で予約します。プッシュ通知のサーバーは使いません。"),
            ("お支払い", "Moo ProとMoo AI ProはApp Storeを通じてAppleが販売します。Mooはサブスクリプションが有効かどうかと購入番号だけを確認し、カードなどの支払い情報を見ることはできません。"),
            ("メールでのお問い合わせ", "ユーザーが送った場合にのみ受け取り、返信のためだけに使います。返信に必要な間だけ保管し、下記のアドレスにご依頼いただければいつでも削除します。"),
            ("データの削除", "マイ、設定、すべてのデータを削除を押すか、アプリを削除すると、iPhoneのすべてのデータが消えます。会話と覚えていることは、アプリで個別に消すこともできます。すでにAIサービスへ送った内容は、上の保管期間が過ぎると削除されます。"),
            ("お客様の権利", "個人情報の開示、訂正、削除、利用停止は、下のアドレスへご依頼いただけます。会話の同意はアプリでいつでも取り消すことができ、取り消した後は何も送りません。お住まいの地域の個人情報保護機関に相談することもできます。"),
            ("変更について", "この方針を変更する場合は、このページに掲載し、最終更新日を改めます。"),
        ],
        "contact": "お問い合わせ",
        "home": "紹介",
    },
    "es": {
        "nav": ("Soporte", "Privacidad"),
        "home_title": "Moo: app de control de gastos con IA para iPhone",
        "home_desc": "Registra tus gastos hablando o con una foto del recibo y mira cuánto puedes gastar al día. Sin conectar tu banco, sin registro y sin anuncios. Tus registros se guardan en tu iPhone.",
        "support_title": "Soporte",
        "support_lead": "Moo es una app de presupuesto: decide primero cuánto gastar al día y mira cuánto tendrás el día de pago y en un año.",
        "support_mail": "Escribe a <a class=\"link\" href=\"mailto:{m}\">{m}</a>. Solemos responder en unos días. En la app: Yo, Ajustes, Contactar.",
        "faq_title": "Preguntas frecuentes",
        "faq": [
            ("¿Cómo se calcula mi presupuesto diario?", "Moo toma tus ingresos, resta tus gastos fijos y lo que quieres ahorrar, y calcula lo máximo que puedes gastar cada día. Toca “Ver base del cálculo” en la tarjeta de Inicio para ver cada paso."),
            ("¿Qué pasa con el dinero que no gasto?", "No pasa al día siguiente. El día de pago, lo que quede se suma a tus ahorros."),
            ("¿Qué diferencia hay entre la versión gratis y Moo Pro?", "Gratis tienes el presupuesto diario, el registro manual, el calendario y el informe semanal, los gastos fijos y suscripciones, 1 meta y 3 recibos al mes. Moo Pro quita los límites de recibos y metas, y añade cuotas y tarjetas, registro automático, ahorros futuros, comparación de formas de compra y análisis de gastos. Los primeros 7 días son gratis. Puedes probar un poco el chat con moo gratis. Moo Pro añade registrar hablando y Moo AI Pro añade consejos y memoria, además de todo lo de Moo Pro. Cada plan tiene un límite semanal de chat."),
            ("¿Cómo cancelo mi suscripción?", "Ve a Yo, Ajustes, Gestionar suscripción, o abre los Ajustes del iPhone, toca tu nombre y luego Suscripciones. Cancela al menos 24 horas antes de que termine el periodo para evitar el siguiente cobro."),
            ("¿Cómo restauro una compra?", "Ve a Yo, Ajustes, Restaurar compras. Usa la misma cuenta de Apple con la que te suscribiste."),
            ("¿Cómo registro pagos automáticamente?", "Ve a Yo, Registro automático de Apple Pay, y sigue los pasos para conectar un atajo. Es una función de Moo Pro."),
            ("El widget no se actualiza", "Abre la app una vez. El widget se actualiza enseguida."),
            ("¿Cómo paso a un iPhone nuevo?", "Ve a Yo, Ajustes, Crear copia de seguridad y guarda el archivo. En el iPhone nuevo, toca Restaurar copia y elige ese archivo. Una copia de seguridad completa del iPhone también traslada los datos de Moo."),
            ("Idiomas y moneda", "Moo usa el idioma de tu iPhone: español, inglés, coreano o japonés, e inglés para otros idiomas. Cambia la moneda en Yo, Ajustes, Moneda."),
            ("¿Dónde están mis datos?", "Se guardan en este iPhone. Cuando hablas con moo, solo se envía a un servicio de IA lo necesario para responder. Si borras la app, se borra lo que hay en tu iPhone. Más detalles en la política de privacidad."),
        ],
        "privacy_title": "Política de privacidad",
        "updated": "Última actualización: 24 de diciembre de 2026",
        "privacy_lead": "Tus registros de Moo se guardan en tu iPhone. Solo si aceptas hablar con moo se envía a un servicio de IA lo que la conversación necesita. No vendemos datos personales ni los usamos para publicidad.",
        "privacy": [
            ("Los registros se guardan en tu iPhone", "El nombre, la edad, el trabajo, los hábitos de gasto, los ingresos, los gastos fijos, las metas, los gastos y las fotos de recibos que introduces, lo que moo recuerda y tus conversaciones se guardan en este iPhone. No hay registro de cuenta, herramientas de análisis ni publicidad."),
            ("Cámara y recibos", "La cámara solo se usa para fotografiar recibos y fotos que adjuntas al chat. El texto de los recibos se lee en tu iPhone y las fotos de los recibos se guardan solo dentro de la app. Las fotos adjuntas al chat se tratan como se explica abajo, en Hablar con moo."),
            ("Registro automático", "Los mensajes de pago con tarjeta o los pagos con Apple Pay solo llegan a Moo cuando un atajo que tú creaste los pasa a la app. Solo se leen la cantidad, el nombre de la tienda y el de la tarjeta, en tu iPhone."),
            ("Widget", "Unos pocos números para el widget, como lo que te queda hoy, se guardan en un espacio compartido de la app en el mismo iPhone."),
            ("Hablar con moo (opcional)", "El chat se activa solo después de que lo aceptes la primera vez que envías un mensaje. Si no aceptas, el resto de la app funciona igual. Cuando chateas usamos lo que dices, las fotos que adjuntas, la conversación reciente y su resumen, los registros y el presupuesto consultados, los datos relacionados con tu pregunta (como nombre, edad, trabajo, ingresos, ahorros, deudas, gastos fijos y metas) y lo que moo recuerda, solo para escribir la respuesta. Las palabras de moo en el repaso semanal usan los totales de esa semana y lo que recuerda. Los nombres de los sitios pueden revelar datos de salud o creencias. Los números largos, como los de tarjeta, cuenta o teléfono, se ocultan en tu iPhone antes de enviar, pero puede escaparse alguno. Si preguntas por información actual, como noticias o precios, el servicio de IA convierte esa pregunta en una búsqueda en internet. Para buscar no se usan tus registros, los datos que pusiste en la app ni lo que moo recuerda."),
            ("Quién lo recibe", "Esto pasa por el servidor de Moo, con conexiones cifradas, hasta Anthropic, PBC (EE. UU.), que presta el servicio de IA. Se envía cada vez que chateas, se guarda en EE. UU. y puede tratarse en otros países. Anthropic lo elimina en un plazo de 30 días y no lo usa para entrenar IA. El contenido marcado por incumplir sus normas de uso puede conservarse hasta 2 años, y las puntuaciones relacionadas hasta 7 años, o más si la ley lo exige. Puedes contactar con Anthropic sobre privacidad en privacy@anthropic.com. Si no lo deseas, no lo aceptes. Después de aceptar, puedes detenerlo cuando quieras en Yo, Ajustes, Retirar el consentimiento del chat."),
            ("Qué guarda el servidor de Moo", "El servidor de Moo no guarda tus conversaciones ni tus registros. Para contar los límites guarda solo tu número de compra de App Store, el plan, el uso (número de mensajes y coste) y los números de compras reembolsadas. El servidor funciona en Oracle Cloud, en Corea del Sur, y por seguridad conserva unas 2 semanas los registros de acceso (dirección IP y hora). Escríbenos a la dirección de abajo y los eliminaremos. Para recibir avisos sobre precios y ayudas en AI Pro solo se envía la región (país) de tu iPhone. La comparación con tu edad, trabajo, ingresos y gastos fijos se hace en tu iPhone."),
            ("Copias de seguridad", "Las copias de seguridad y los archivos CSV solo se crean cuando tú los haces, y tú eliges dónde guardarlos. Si la copia de seguridad del iPhone (en iCloud o en tu Mac o PC) está activada, los datos de Moo se incluyen en ella."),
            ("Notificaciones", "Los recordatorios se programan en tu iPhone. Moo no usa servidores de notificaciones push."),
            ("Pagos", "Apple vende Moo Pro y Moo AI Pro a través de App Store. Moo solo comprueba si tu suscripción está activa y su número de compra, y no puede ver datos de pago como tu tarjeta."),
            ("Correo electrónico", "Solo recibimos los correos que tú envías y los usamos solo para responder. Los guardamos solo el tiempo necesario para responder y los borramos cuando lo pidas en la dirección de abajo."),
            ("Eliminar tus datos", "Pulsa Yo, Ajustes, Borrar todos los datos, o elimina la app, y se borra todo lo que hay en tu iPhone. También puedes borrar por separado las conversaciones y los recuerdos en la app. Lo que ya se envió al servicio de IA se elimina cuando termina el plazo anterior."),
            ("Tus derechos", "Puedes pedirnos acceder a tus datos personales, corregirlos, eliminarlos o que dejemos de usarlos en la dirección de abajo. Puedes retirar tu consentimiento para el chat en la app cuando quieras y, desde entonces, no se envía nada más. También puedes acudir a la autoridad de protección de datos de tu lugar de residencia."),
            ("Cambios", "Si esta política cambia, publicaremos la nueva versión en esta página con una nueva fecha."),
        ],
        "contact": "Contacto",
        "home": "Inicio",
    },
}


# 소개 페이지의 글. 앱 화면 설명은 App Store 스크린샷 글(앱 레포 design/store/frame.py)과 같다.
# 숫자는 화면에 찍힌 예시 값 그대로다(하루 예산 화면의 "1년이면 102만 원 모여요").
# 소개 페이지의 글. 휴대폰 안의 대화(talks, log, ask, first)는 앱의 대화 탭과 홈에 실제로 나오는 말을 옮긴 것이다.
#   talks: 첫 화면 휴대폰에서 차례로 도는 대화. (내가 한 말, [("say", moo의 말) 또는 ("rec", 분류, 날짜, 예전 금액, 금액, 이름, 상태)])
#   tour:  기능 영상(assets/video/<언어>/<기능>.mp4)의 제목과 설명. tabs는 그 위의 짧은 이름(같은 차례).
LANDING = {
    "en": {
        "badge": ("Download on the", "App Store"),
        "lang": "Language",
        "menu": ("Features", "Pricing", "FAQ"),
        "tag": "Your own AI agent for everyday spending",
        "hint": "Talk to moo",
        "hello": "Hey there",
        "h1": ("Just say it.", "moo does the rest."),
        "sub": "Say what you spent and moo logs it. Ask if you can buy something and moo answers from your budget. Set a daily budget and see how much you'll save.",
        "facts": ["No sign-up", "Stored on your iPhone", "AI chat only after you agree"],
        "talks": [
            ("Lunch, $9", [("rec", "Today", "Food", "", "$9.00", "Lunch", "Saved"), ("say", "Got it, saved! $13.10 left in today's budget.")]),
            ("Can I buy $250 earbuds?", [("say", "Better to wait today. If you buy them, you'd have only $4 left on payday."), ("say", "Want to add them as a goal and save up?")]),
            ("My rent went up to $1,650", [("say", "Change it like this?"), ("rec", "Fixed", "Monthly, day 1", "$1,600", "$1,650", "Rent", "Saved"), ("say", "Changed!")]),
        ],
        "jobs_eyebrow": "What moo does",
        "jobs_title": ("moo does the logging and the math.", "You just decide what your money is for."),
        "jobs_sub": "Keeping a budget is a chore, so it rarely lasts. moo takes that part.",
        "jobs": [
            ("Logging what you spend", "Say it or snap the receipt"),
            ("Tracking what's due", "Rent, subscriptions, installments and card bills, sorted by date"),
            ("Working out what's left", "What's left for today and what you'll have on payday"),
            ("Deciding what it's for", "This is the only part you do"),
        ],
        "jobs_by": ("moo does it", "You do it"),
        "agent_eyebrow": "Chat with moo",
        "agent_title": ("Say it and it's logged. Ask and it answers.", "Sometimes moo speaks first."),
        "agent": [
            ("Say it, it's logged", "Say what you spent or send a photo of the receipt, and moo logs it. Got it wrong? Undo on the spot."),
            ("Ask, it answers", "Ask if you can buy something, or where your money is going. moo answers from your budget and records."),
            ("It speaks up first", "Upcoming payments, days you didn't log, good news. moo brings them up first."),
        ],
        "log": ("Coffee, $4.50", "Got it, saved! $17.60 left in today's budget.", "Spending logged", "Undo"),
        "ask": ("Where is my money going?", "Mostly food. Of the $474 you spent in the last 4 weeks, $258 went to food."),
        "first": (("You saved $4.20 yesterday!", "You did great again!"), [("card", "Jan 1: Rent payment", "$1,650"), ("calendar", "2 days not logged yet", "")]),
        "agent_note": "Logging by chat comes with Moo Pro. Money advice and the morning briefing come with Moo AI Pro. You can try chatting a little for free.",
        "show_eyebrow": "Inside the app",
        "show_title": ("Pick a daily amount.", "See how much you'll save."),
        "show_sub": "Moo works out what you'll have left on payday and how much you'll save in a year. It also tells you when you can buy the things you want.",
        "tabs": ["Daily budget", "Log", "Receipts", "Bills", "Calendar", "Goals", "Auto-log"],
        "tour": [
            ("budget", "Pick a daily amount, see what you'll save", "By payday and over a year, worked out right away"),
            ("spend", "Tap the amount. That's it.", "Today's budget updates right away"),
            ("receipt", "Just snap the receipt", "Moo reads the store, date and total"),
            ("bills", "See what goes out before payday", "Rent, subscriptions, installments and card bills in one place"),
            ("log", "Days on budget and days over, at a glance", "Plus a weekly report"),
            ("goals", "When can I buy what I want?", "Enter a price and see when you can buy it"),
            ("auto", "Log Apple Pay automatically", "Connect a shortcut once"),
        ],
        "all_title": "From budget to goals, in one app",
        "all_sub": "Daily budget, logging, bills and goals. No need to track them separately.",
        "all": [
            ("target", "Daily budget", "Enter income and bills, and Moo tells you what you can spend each day"),
            ("chat", "Log by chat", "Say it and moo logs it right away"),
            ("camera", "Receipt scan", "Snap it and Moo reads the store, date and total"),
            ("card", "Bills and subscriptions", "Rent, subscriptions, installments and card bills, by date"),
            ("bolt", "Auto-log", "Log Apple Pay payments with a shortcut"),
            ("flag", "Goals", "See when you can buy what you want"),
            ("calendar", "Calendar and weekly report", "Days on budget and days over, at a glance"),
            ("grid", "Widget", "What's left for today, on your Home Screen"),
            ("bell", "Morning briefing", "moo tells you first when there's good news"),
        ],
        "vs_eyebrow": "How Moo is different",
        "vs_title": ("Less work to manage your money.", "Compared with a budget you keep by hand."),
        "vs_sub": "Moo doesn't just record. It also looks at what you're about to spend.",
        "vs_cols": ("Moo", "A budget you keep by hand"),
        "vs": [
            ("Logging", "Say it or snap the receipt", "Type in every entry"),
            ("Budget", "See what's left for today right away", "Add up what you spent and compare"),
            ("Bills", "See what's due before payday, ahead of time", "Remember and add up yourself"),
            ("Before buying", "Ask moo first", "Check your budget yourself and decide"),
        ],
        "mate_title": "moo, a friend who saves with you",
        "mate_line": "You did great today!",
        "points": [
            ("heart", "moo is on your side", "moo cheers when you stay on budget and worries on days you overspend."),
            ("lock", "Stored on your iPhone", "No sign-up needed. Your records stay on your iPhone, and only what's needed for the answer is sent when you chat with moo."),
            ("bolt", "Moo Pro", "Unlimited goals and receipt scans, plus auto-logging. Try it free for 7 days."),
        ],
        "plans_eyebrow": "Pricing",
        "plans_title": ("Start free.", "Upgrade when you need more."),
        "plans_sub": "Subscribe inside the app and cancel anytime in the App Store.",
        "plans_best": "Leave it all to moo",
        "plans": [
            ("Free", "$0", "", "No sign-up", ["Daily budget and manual logging", "Calendar and weekly report", "Bills and subscriptions", "1 goal", "3 receipt scans a month", "A little chat with moo"]),
            ("Moo Pro", "$1.99", "month", "First 7 days free", ["Everything in Free", "Unlimited goals and receipt scans", "Installments and card bills", "Apple Pay auto-logging", "Future savings, buying options, spending insights", "Logging by chat"]),
            ("Moo AI Pro", "$4.99", "month", "Advice and morning briefings", ["Everything in Moo Pro", "Money advice", "moo remembers you", "Morning briefing", "The largest chat allowance"]),
        ],
        "plans_note": "Each plan has a weekly chat allowance. Prices are for the US and may vary by country.",
        "end_title": "What people ask before installing",
        "faq_more": "More on the support page",
        "foot": ("App", "Help", "Legal"),
        "legal": "Apple, the Apple logo and App Store are trademarks of Apple Inc.",
    },
    "ko": {
        "badge": ("App Store에서", "다운로드"),
        "lang": "언어",
        "menu": ("기능", "요금제", "자주 묻는 질문"),
        "tag": "나만의 AI Agent 소비 메이트",
        "hint": "moo에게 말하기",
        "hello": "반가워요",
        "h1": ("귀찮은 돈 관리,", "moo가 대신해요"),
        "sub": "쓴 돈을 말하면 moo가 적어 줘요. 사도 될지 물어보면 내 예산을 보고 답해 줘요. 하루 예산을 정하면 얼마나 모이는지도 보여 줘요.",
        "facts": ["가입 없이 시작", "기록은 내 iPhone에 저장", "AI 대화는 동의한 뒤에만"],
        "talks": [
            ("점심 9,000원", [("rec", "오늘", "식비", "", "9,000원", "점심", "저장했어요"), ("say", "적어뒀어요! 오늘 예산이 13,100원 남았어요.")]),
            ("25만원짜리 이어폰 사도 돼?", [("say", "오늘은 참는 게 좋아요. 사면 월급날에 남는 돈이 400원밖에 안 돼요."), ("say", "이어폰을 목표로 넣어 두고 모아 볼까요?")]),
            ("월세 65만원으로 올랐어", [("say", "이렇게 바꿀까요?"), ("rec", "고정", "매달 1일", "600,000원", "650,000원", "월세", "저장했어요"), ("say", "바꿨어요!")]),
        ],
        "jobs_eyebrow": "moo가 하는 일",
        "jobs_title": ("적고 계산하는 건 moo가 해요.", "나는 어디에 쓸지만 정하면 돼요."),
        "jobs_sub": "가계부는 적는 게 귀찮아서 오래 못 쓰죠. 그 일은 moo가 맡아요.",
        "jobs": [
            ("쓴 돈 적기", "말하거나 영수증을 찍으면 끝나요"),
            ("나갈 돈 챙기기", "월세, 구독, 할부, 카드값을 날짜순으로 정리해요"),
            ("남은 돈 계산하기", "오늘 남은 예산과 월급날에 남을 돈을 알려 줘요"),
            ("어디에 쓸지 정하기", "이것만 내가 하면 돼요"),
        ],
        "jobs_by": ("moo가 해요", "내가 해요"),
        "agent_eyebrow": "moo와 대화",
        "agent_title": ("말하면 적고, 물어보면 답해요.", "먼저 알려 주기도 해요."),
        "agent": [
            ("말하면 적어요", "쓴 돈을 말하거나 영수증 사진을 보내면 moo가 적어 줘요. 잘못 적었으면 바로 취소할 수 있어요."),
            ("물어보면 답해요", "사도 되는지, 돈이 어디서 새는지 물어보세요. 내 예산과 기록을 보고 답해 줘요."),
            ("먼저 알려 줘요", "곧 나갈 돈, 기록을 빠뜨린 날, 도움이 되는 소식을 moo가 먼저 알려 줘요."),
        ],
        "log": ("모닝커피 4,500원", "적어뒀어요! 오늘 예산이 17,600원 남았어요.", "지출을 기록했어요", "실행 취소"),
        "ask": ("내 돈 어디서 새고 있어?", "식비에서 제일 많이 새고 있어요. 지난 4주 동안 나간 474,800원 중 258,500원이 식비였어요."),
        "first": (("좋은 소식을 찾았어요.", "맞는지 같이 봐요."), [("sparkle", "낸 월세를 연말정산에서 돌려받을 수 있어요", "최대 170만 원"), ("card", "18일 영상 결제", "13,500원")]),
        "agent_note": "말로 기록하기는 Moo Pro에서, 상담과 아침 브리핑은 Moo AI Pro에서 쓸 수 있어요. 대화는 무료로도 조금 해 볼 수 있어요.",
        "show_eyebrow": "앱 화면",
        "show_title": ("하루에 쓸 돈을 정하면", "얼마나 모일지 보여요."),
        "show_sub": "월급날에 남을 돈과 1년 뒤에 모일 돈을 바로 계산해요. 갖고 싶은 걸 언제 살 수 있는지도 알려 줘요.",
        "tabs": ["하루 예산", "지출 기록", "영수증", "고정비", "달력", "목표", "자동 기록"],
        "tour": [
            ("budget", "하루 예산을 정하면 모일 돈이 보여요", "월급날까지, 1년 뒤까지 얼마나 모이는지 계산해요"),
            ("spend", "금액만 넣으면 기록 끝", "오늘 남은 예산이 바로 바뀌어요"),
            ("receipt", "영수증은 찍기만 하면 돼요", "가게 이름, 날짜, 금액을 읽어 줘요"),
            ("bills", "월급날까지 나갈 돈을 미리 보여 줘요", "월세, 구독, 할부, 카드값을 한곳에 모아요"),
            ("log", "예산을 지킨 날과 넘긴 날이 한눈에 보여요", "한 주를 돌아보는 리포트도 있어요"),
            ("goals", "갖고 싶은 것, 언제 살 수 있을까요?", "가격만 넣으면 살 수 있는 날을 계산해요"),
            ("auto", "카드 결제 문자가 오면 알아서 기록해요", "단축어를 한 번만 연결하면 돼요"),
        ],
        "all_title": "예산부터 목표까지, 한 앱에서",
        "all_sub": "하루 예산, 지출 기록, 고정비, 목표를 따로 챙기지 않아도 돼요.",
        "all": [
            ("target", "하루 예산", "수입과 고정비를 넣으면 하루에 쓸 수 있는 돈을 알려 줘요"),
            ("chat", "말로 기록", "쓴 돈을 말하면 moo가 적어 줘요"),
            ("camera", "영수증 읽기", "찍으면 가게 이름, 날짜, 금액을 읽어 줘요"),
            ("card", "고정비와 구독", "월세, 구독, 할부, 카드값을 날짜순으로 정리해요"),
            ("bolt", "자동 기록", "카드 결제 문자를 단축어로 바로 기록해요"),
            ("flag", "목표", "갖고 싶은 것을 언제 살 수 있는지 알려 줘요"),
            ("calendar", "달력과 주간 리포트", "예산을 지킨 날과 넘긴 날을 한눈에 봐요"),
            ("grid", "위젯", "홈 화면에서 오늘 남은 예산을 확인해요"),
            ("bell", "아침 브리핑", "나갈 돈과 도움이 되는 소식을 아침에 먼저 알려 줘요"),
        ],
        "vs_eyebrow": "Moo가 다른 점",
        "vs_title": ("돈 관리에 손이 덜 가요.", "직접 쓰는 가계부와 비교해 봤어요."),
        "vs_sub": "기록만 하는 게 아니라, 앞으로 쓸 돈까지 같이 챙겨요.",
        "vs_cols": ("Moo", "직접 쓰는 가계부"),
        "vs": [
            ("기록", "말하거나 영수증을 찍으면 끝", "하나씩 직접 입력"),
            ("예산", "오늘 남은 예산을 바로 확인", "쓴 돈을 더해서 직접 비교"),
            ("고정비", "월급날까지 나갈 돈을 미리 확인", "따로 기억하고 계산"),
            ("사고 싶을 때", "사기 전에 moo에게 물어보기", "예산을 직접 따져 보고 결정"),
        ],
        "mate_title": "같이 아끼는 친구, moo",
        "mate_line": "오늘도 잘 해냈어요!",
        "points": [
            ("heart", "moo는 내 편이에요", "예산을 지키면 칭찬해 주고, 많이 쓴 날엔 걱정해 줘요."),
            ("lock", "내 iPhone에 저장", "가입하지 않아도 쓸 수 있어요. 기록은 iPhone에 저장하고, moo와 대화할 때만 답에 필요한 내용을 보내요."),
            ("bolt", "Moo Pro", "목표와 영수증 읽기를 제한 없이 쓰고, 자동 기록도 쓸 수 있어요. 7일 동안 무료로 써 보세요."),
        ],
        "plans_eyebrow": "요금제",
        "plans_title": ("무료로 시작하고,", "필요해지면 올려요."),
        "plans_sub": "구독은 앱 안에서 하고, App Store에서 언제든 해지할 수 있어요.",
        "plans_best": "moo에게 다 맡기기",
        "plans": [
            ("무료", "0원", "", "가입 없이 바로 시작", ["하루 예산과 직접 기록", "기록 달력과 주간 리포트", "고정비와 구독 관리", "목표 1개", "영수증 읽기 월 3장", "moo와 대화 조금"]),
            ("Moo Pro", "3,900원", "월", "처음 7일 무료", ["무료 기능 모두", "목표와 영수증 읽기 제한 없음", "할부와 카드값 관리", "카드 결제 문자 자동 기록", "미래 자산, 구매 방법 비교, 소비 분석", "말로 기록하기"]),
            ("Moo AI Pro", "8,900원", "월", "상담과 아침 브리핑까지", ["Moo Pro 기능 모두", "돈 상담", "나를 기억하는 moo", "아침 브리핑", "가장 넉넉한 대화량"]),
        ],
        "plans_note": "요금제마다 한 주에 대화할 수 있는 양이 정해져 있어요. 가격은 나라마다 다를 수 있어요.",
        "end_title": "설치하기 전에 궁금한 것들",
        "faq_more": "지원 페이지에서 더 보기",
        "foot": ("앱", "도움", "약관"),
        "legal": "Apple, Apple 로고, App Store는 Apple Inc.의 상표예요.",
    },
    "ja": {
        "badge": ("App Storeから", "ダウンロード"),
        "lang": "言語",
        "menu": ("機能", "料金", "よくある質問"),
        "tag": "私だけのAI家計エージェント",
        "hint": "mooに話しかける",
        "hello": "こんにちは",
        "h1": ("話すだけ。", "あとはmooがやります"),
        "sub": "使ったお金は話すだけで記録。買っても大丈夫か聞くと、予算を見て答えます。1日の予算を決めると、いくら貯まるかもわかります。",
        "facts": ["登録不要", "記録はiPhoneに保存", "AIとの会話は同意した後にだけ"],
        "talks": [
            ("ランチ 900円", [("rec", "今日", "食費", "", "900円", "ランチ", "保存しました"), ("say", "書いておきました！今日の予算は残り1,310円です。")]),
            ("2万5千円のイヤホン、買ってもいい？", [("say", "今日はがまんしましょう。買うと、給料日に残るお金が40円だけになります。"), ("say", "イヤホンを目標に入れて、貯めていきますか？")]),
            ("家賃が65,000円に上がった", [("say", "こう変えますか？"), ("rec", "固定", "毎月1日", "60,000円", "65,000円", "家賃", "保存しました"), ("say", "変えました！")]),
        ],
        "jobs_eyebrow": "mooがやること",
        "jobs_title": ("記録と計算はmooがやります。", "あなたは何に使うかを決めるだけ。"),
        "jobs_sub": "家計簿は、つけるのが面倒で続きにくいもの。その部分をmooが引き受けます。",
        "jobs": [
            ("使ったお金を記録する", "話すか、レシートを撮るだけ"),
            ("出ていくお金を確認する", "家賃、サブスク、分割払い、カードの引き落としを日付順に整理します"),
            ("残りを計算する", "今日の残りの予算と、給料日に残るお金がわかります"),
            ("何に使うかを決める", "あなたがやるのはこれだけです"),
        ],
        "jobs_by": ("mooがやります", "あなたが決めます"),
        "agent_eyebrow": "mooと会話",
        "agent_title": ("話せば記録、聞けば答えます。", "mooから知らせることもあります。"),
        "agent": [
            ("話せば記録します", "使ったお金を話すか、レシートの写真を送るとmooが記録します。間違えたらその場で取り消せます。"),
            ("聞けば答えます", "買っても大丈夫か、お金がどこで減っているのか聞いてみましょう。予算と記録を見て答えます。"),
            ("先に知らせます", "出ていくお金、記録していない日、うれしいお知らせ。mooのほうから知らせます。"),
        ],
        "log": ("コーヒー 450円", "書いておきました！今日の予算は残り1,760円です。", "支出を記録しました", "取り消す"),
        "ask": ("お金、どこで減ってる？", "食費がいちばん多いです。この4週間で使った47,480円のうち、25,850円が食費でした。"),
        "first": (("昨日は420円節約しました！", "今回もよくがんばりました！"), [("card", "1月1日 家賃の支払い", "65,000円"), ("calendar", "まだ記録していない日が2日あります", "")]),
        "agent_note": "会話での記録はMoo Pro、お金の相談と朝のブリーフィングはMoo AI Proで使えます。会話は無料で少し試せます。",
        "show_eyebrow": "アプリの画面",
        "show_title": ("1日に使うお金を決めると、", "いくら貯まるかが見えます。"),
        "show_sub": "給料日に残るお金と、1年後に貯まるお金をすぐに計算します。欲しいものがいつ買えるかもわかります。",
        "tabs": ["1日の予算", "記録", "レシート", "固定費", "カレンダー", "目標", "自動記録"],
        "tour": [
            ("budget", "1日の予算を決めると、貯まるお金が見える", "給料日まで、1年後までにいくら貯まるか計算します"),
            ("spend", "金額を押すだけで記録完了", "今日の残りの予算がすぐに変わります"),
            ("receipt", "レシートは撮るだけ", "お店の名前、日付、金額を読み取ります"),
            ("bills", "給料日までに出ていくお金が前もって見える", "家賃、サブスク、分割払い、カードをひとつにまとめます"),
            ("log", "予算を守った日とオーバーした日がひと目でわかる", "1週間を振り返るレポートも"),
            ("goals", "欲しいものはいつ買える？", "値段を入れるだけで、買える日を計算します"),
            ("auto", "Apple Payの支払いを自動で記録", "ショートカットを一度つなぐだけ"),
        ],
        "all_title": "予算から目標まで、ひとつのアプリで",
        "all_sub": "1日の予算、支出の記録、固定費、目標を別々に管理しなくて大丈夫です。",
        "all": [
            ("target", "1日の予算", "収入と固定費を入れると、1日に使えるお金がわかります"),
            ("chat", "会話で記録", "話すとmooがすぐに記録します"),
            ("camera", "レシート読み取り", "撮るだけでお店、日付、金額を読み取ります"),
            ("card", "固定費とサブスク", "家賃、サブスク、分割払い、カードの引き落としを日付順に"),
            ("bolt", "自動記録", "Apple Payの支払いをショートカットで記録"),
            ("flag", "目標", "欲しいものがいつ買えるかわかります"),
            ("calendar", "カレンダーと週間レポート", "守った日とオーバーした日をひと目で"),
            ("grid", "ウィジェット", "ホーム画面で今日の残りを確認"),
            ("bell", "朝のブリーフィング", "うれしいお知らせがある日は先に知らせます"),
        ],
        "vs_eyebrow": "Mooが違うところ",
        "vs_title": ("お金の管理に手間がかかりません。", "自分でつける家計簿と比べてみました。"),
        "vs_sub": "記録するだけでなく、これから使うお金まで一緒に見ます。",
        "vs_cols": ("Moo", "自分でつける家計簿"),
        "vs": [
            ("記録", "話すか、レシートを撮るだけ", "ひとつずつ手入力"),
            ("予算", "今日の残りの予算がすぐわかる", "使った額を足して自分で比べる"),
            ("固定費", "給料日までに出ていくお金を前もって確認", "自分で覚えて計算"),
            ("欲しいとき", "買う前にmooに聞く", "自分で予算を確かめて決める"),
        ],
        "mate_title": "一緒に節約する友だち、moo",
        "mate_line": "今日もよくがんばりました！",
        "points": [
            ("heart", "mooはあなたの味方", "予算を守るとほめてくれて、使いすぎた日は心配してくれます。"),
            ("lock", "iPhoneに保存", "登録しなくても使えます。記録はiPhoneに保存し、mooと会話するときだけ答えに必要な内容を送ります。"),
            ("bolt", "Moo Pro", "目標とレシート読み取りが無制限、自動記録も使えます。7日間無料で試せます。"),
        ],
        "plans_eyebrow": "料金プラン",
        "plans_title": ("無料で始めて、", "必要になったら切り替え。"),
        "plans_sub": "登録はアプリの中で。App Storeからいつでも解約できます。",
        "plans_best": "ぜんぶmooにおまかせ",
        "plans": [
            ("無料", "0円", "", "登録なしですぐに", ["1日の予算と手入力の記録", "カレンダーと週間レポート", "固定費とサブスクの管理", "目標1つ", "レシート読み取り月3枚", "mooとの会話を少し"]),
            ("Moo Pro", "300円", "月", "最初の7日間は無料", ["無料の機能すべて", "目標とレシート読み取りが無制限", "分割払いとカードの引き落とし", "Apple Payの自動記録", "将来の資産、買い方の比較、支出の分析", "会話で記録"]),
            ("Moo AI Pro", "800円", "月", "相談と朝のブリーフィングまで", ["Moo Proの機能すべて", "お金の相談", "あなたを覚えているmoo", "朝のブリーフィング", "いちばん多い会話量"]),
        ],
        "plans_note": "プランごとに1週間に会話できる量が決まっています。価格は国によって異なる場合があります。",
        "end_title": "インストールの前に気になること",
        "faq_more": "サポートページでもっと見る",
        "foot": ("アプリ", "サポート", "規約"),
        "legal": "Apple、Appleのロゴ、App StoreはApple Inc.の商標です。",
    },
    "es": {
        "badge": ("Descárgalo en el", "App Store"),
        "lang": "Idioma",
        "menu": ("Funciones", "Precios", "Preguntas frecuentes"),
        "tag": "Tu propio agente de IA para tus gastos",
        "hint": "Habla con moo",
        "hello": "Hola",
        "h1": ("Tú lo dices.", "moo se encarga."),
        "sub": "Di lo que gastaste y moo lo registra. Pregunta si puedes comprar algo y responde según tu presupuesto. Fija un presupuesto diario y mira cuánto vas a ahorrar.",
        "facts": ["Sin registro", "Guardado en tu iPhone", "Chat con IA, solo si lo aceptas"],
        "talks": [
            ("Menú del día, 9 €", [("rec", "Hoy", "Comida", "", "9,00 €", "Menú del día", "Guardado"), ("say", "¡Anotado! Te quedan 13,10 € del presupuesto de hoy.")]),
            ("¿Puedo comprar unos auriculares de 250 €?", [("say", "Hoy mejor espera. Si los compras, el día de pago te quedarían solo 4 €."), ("say", "¿Los añado como meta y vamos ahorrando?")]),
            ("Me subieron el alquiler a 650 €", [("say", "¿Lo cambio así?"), ("rec", "Fijo", "Día 1 de cada mes", "600 €", "650 €", "Alquiler", "Guardado"), ("say", "¡Cambiado!")]),
        ],
        "jobs_eyebrow": "Lo que hace moo",
        "jobs_title": ("moo registra y hace las cuentas.", "Tú solo decides en qué gastar."),
        "jobs_sub": "Llevar las cuentas cansa, y por eso casi nunca dura. De esa parte se encarga moo.",
        "jobs": [
            ("Registrar lo que gastas", "Dilo o toma una foto del recibo"),
            ("Controlar lo que sale", "Alquiler, suscripciones, cuotas y tarjetas, ordenados por fecha"),
            ("Calcular lo que queda", "Lo que te queda hoy y lo que tendrás el día de pago"),
            ("Decidir en qué gastar", "Es lo único que haces tú"),
        ],
        "jobs_by": ("Lo hace moo", "Lo haces tú"),
        "agent_eyebrow": "Habla con moo",
        "agent_title": ("Lo dices y queda registrado. Preguntas y responde.", "A veces moo habla primero."),
        "agent": [
            ("Lo dices y lo registra", "Di lo que gastaste o envía una foto del recibo y moo lo registra. Si se equivoca, deshazlo al instante."),
            ("Preguntas y responde", "Pregunta si puedes comprar algo o por dónde se te va el dinero. Responde según tu presupuesto y tus registros."),
            ("Te avisa primero", "Pagos próximos, días sin registrar y buenas noticias. moo te avisa primero."),
        ],
        "log": ("Café, 4,50 €", "¡Anotado! Te quedan 17,60 € del presupuesto de hoy.", "Gasto registrado", "Deshacer"),
        "ask": ("¿Por dónde se me va el dinero?", "Sobre todo en comida. De los 474 € que gastaste en las últimas 4 semanas, 258 € fueron en comida."),
        "first": (("¡Ayer ahorraste 4,20 €!", "¡Lo lograste otra vez!"), [("card", "1 ene: pago de alquiler", "650 €"), ("calendar", "2 días aún sin registrar", "")]),
        "agent_note": "El registro por chat viene con Moo Pro. Los consejos y el resumen de la mañana, con Moo AI Pro. Puedes probar el chat un poco gratis.",
        "show_eyebrow": "Dentro de la app",
        "show_title": ("Elige cuánto gastar al día.", "Mira cuánto vas a ahorrar."),
        "show_sub": "Moo calcula cuánto te quedará el día de pago y cuánto ahorrarás en un año. También te dice cuándo podrás comprar lo que quieres.",
        "tabs": ["Presupuesto", "Registro", "Recibos", "Gastos fijos", "Calendario", "Metas", "Automático"],
        "tour": [
            ("budget", "Elige una cantidad diaria y mira cuánto ahorras", "Hasta el día de pago y en un año, calculado al momento"),
            ("spend", "Toca la cantidad y listo", "Tu presupuesto de hoy se actualiza al instante"),
            ("receipt", "Solo fotografía el recibo", "Moo lee la tienda, la fecha y el total"),
            ("bills", "Mira lo que sale antes del día de pago", "Vivienda, suscripciones, cuotas y tarjetas en un solo lugar"),
            ("log", "Los días que cumpliste y los que te pasaste, de un vistazo", "Y un informe cada semana"),
            ("goals", "¿Cuándo podré comprar lo que quiero?", "Pon el precio y mira cuándo podrás comprarlo"),
            ("auto", "Registra Apple Pay automáticamente", "Conecta un atajo una sola vez"),
        ],
        "all_title": "Del presupuesto a las metas, en una app",
        "all_sub": "Presupuesto diario, registro, gastos fijos y metas. Sin llevarlos por separado.",
        "all": [
            ("target", "Presupuesto diario", "Indica ingresos y gastos fijos, y Moo te dice cuánto puedes gastar al día"),
            ("chat", "Registro por chat", "Dilo y moo lo registra al momento"),
            ("camera", "Lectura de recibos", "Haz la foto y Moo lee la tienda, la fecha y el total"),
            ("card", "Gastos fijos y suscripciones", "Alquiler, suscripciones, cuotas y tarjetas, por fecha"),
            ("bolt", "Registro automático", "Registra tus pagos con Apple Pay con un atajo"),
            ("flag", "Metas", "Mira cuándo podrás comprar lo que quieres"),
            ("calendar", "Calendario e informe semanal", "Los días que cumpliste y los que te pasaste, de un vistazo"),
            ("grid", "Widget", "Lo que te queda hoy, en la pantalla de inicio"),
            ("bell", "Resumen de la mañana", "moo te avisa primero cuando hay buenas noticias"),
        ],
        "vs_eyebrow": "En qué se diferencia Moo",
        "vs_title": ("Llevar tu dinero da menos trabajo.", "Comparado con llevar las cuentas a mano."),
        "vs_sub": "Moo no solo registra. También mira lo que vas a gastar.",
        "vs_cols": ("Moo", "Llevar las cuentas a mano"),
        "vs": [
            ("Registro", "Dilo o haz una foto del recibo", "Escribir cada gasto"),
            ("Presupuesto", "Ves al momento lo que te queda hoy", "Sumar lo gastado y comparar tú"),
            ("Gastos fijos", "Ves por adelantado lo que sale antes del día de pago", "Recordarlo y sumarlo tú"),
            ("Antes de comprar", "Pregúntale a moo primero", "Revisar tu presupuesto y decidir tú"),
        ],
        "mate_title": "moo, un amigo que ahorra contigo",
        "mate_line": "¡Hoy también lo lograste!",
        "points": [
            ("heart", "moo está de tu lado", "moo te felicita cuando cumples tu presupuesto y se preocupa los días que gastas de más."),
            ("lock", "Guardado en tu iPhone", "No hace falta registrarse. Tus datos se guardan en tu iPhone y, cuando hablas con moo, solo se envía lo necesario para responder."),
            ("bolt", "Moo Pro", "Metas y recibos sin límite, y registro automático. Pruébalo gratis 7 días."),
        ],
        "plans_eyebrow": "Precios",
        "plans_title": ("Empieza gratis.", "Sube de plan cuando lo necesites."),
        "plans_sub": "Te suscribes dentro de la app y puedes cancelar cuando quieras en App Store.",
        "plans_best": "Déjaselo todo a moo",
        "plans": [
            ("Gratis", "0 €", "", "Sin registro", ["Presupuesto diario y registro manual", "Calendario e informe semanal", "Gastos fijos y suscripciones", "1 meta", "3 recibos al mes", "Un poco de chat con moo"]),
            ("Moo Pro", "1,99 €", "mes", "Los primeros 7 días gratis", ["Todo lo de Gratis", "Metas y recibos sin límite", "Cuotas y tarjetas", "Registro automático de Apple Pay", "Ahorros futuros, formas de compra, análisis de gastos", "Registrar hablando"]),
            ("Moo AI Pro", "5,99 €", "mes", "Consejos y resumen de la mañana", ["Todo lo de Moo Pro", "Consejos sobre tu dinero", "moo te recuerda", "Resumen de la mañana", "El mayor límite de chat"]),
        ],
        "plans_note": "Cada plan tiene un límite semanal de chat. Precios para España; pueden variar según el país.",
        "end_title": "Lo que se pregunta antes de instalar",
        "faq_more": "Más en la página de soporte",
        "foot": ("App", "Ayuda", "Legal"),
        "legal": "Apple, el logotipo de Apple y App Store son marcas comerciales de Apple Inc.",
    },
}

# 줄 아이콘(24칸). 앱 아이콘과 같은 굵기와 둥근 끝으로 그렸다.
# 안내 페이지(guide/auto-log/): 검색해서 들어오는 사람을 위한 글. 순서와 이름은 앱의 자동 기록 화면(앱 레포 Auto/AutoView.swift)과 같게 쓴다.
#   shot 옆에 steps, 그 아래 rows(이렇게 적혀요), faq(안 될 때). 한국어는 카드 결제 문자, 다른 언어는 Apple Pay다.
GUIDE = {
    "en": {
        "link": "Set up auto-logging",
        "home_link": "How to log Apple Pay with a shortcut",
        "crumb": "Guide",
        "title": "Automatic expense tracker for iPhone: log Apple Pay",
        "desc": "Set up one iPhone Shortcuts automation and every Apple Pay purchase is logged as spending, with the store and amount. Step by step, plus what to check if it doesn't work.",
        "h1": "Log Apple Pay automatically with one iPhone shortcut",
        "lead": "Pay with Apple Pay and Moo logs the store and amount for you. You set up one automation in the Shortcuts app, once. There's no bank account to link.",
        "before_title": "Before you start",
        "before": ["An iPhone with iOS 17 or later, and Moo", "At least one card in Apple Wallet", "Auto-logging is a Moo Pro feature. The first 7 days are free."],
        "steps_title": "How to set it up",
        "steps": [
            ("Open auto-logging in Moo", "In the Me tab, tap “Auto-log Apple Pay”, then “Open Shortcuts”. A new automation opens."),
            ("Choose “Wallet”", "On iOS 17 and 18 it's called “Transaction”. Choose all your cards, and choose “Run Immediately” too."),
            ("Create a new shortcut", "Tap “Create New Shortcut”, find Moo and choose “Add payment to Moo”."),
            ("Connect the amount and store", "Tap the faded “Amount” and “Store”. Under “Shortcut Input”, choose the amount for one and the merchant for the other."),
            ("Check it with your next payment", "After you pay with Apple Pay, the auto-logging screen in Moo says “Connected” and shows the last payment."),
        ],
        "alt": "Moo's auto-logging screen, connected, with the steps to set up the shortcut",
        "rows_title": "What gets logged",
        "rows": [
            ("Apple Pay purchases", "The store and amount are logged as spending right away."),
            ("Another currency", "Moo asks how much to log. It doesn't guess the exchange rate."),
            ("No amount", "If the amount can't be read, the payment goes to your to-check list."),
            ("Not included", "Payments with a physical card, or with a card number typed in online, don't come in. Snap the receipt or just tell moo."),
        ],
        "faq_title": "If something doesn't work",
        "faq": [
            ("I can't find Moo in the list", "Tap “Create New Shortcut” first, then search for Moo. Open Moo once if you've just installed it."),
            ("I paid, but nothing was logged", "Check that the automation is set to “Run Immediately”. If it asks before running, nothing is logged until you tap the notification. Also check that the amount and store are connected to “Shortcut Input”."),
            ("Do I need to link my bank?", "No, Moo doesn't connect to bank accounts. The shortcut passes only the payment to the app, and it's read on your iPhone."),
            ("Will a receipt be logged twice?", "No, if the same payment also comes in as a receipt, the two are merged."),
        ],
        "end": "Start with a daily budget",
        "end_sub": "Once spending logs itself, all that's left is to check what you can still spend today.",
        "more": "See everything Moo does",
    },
    "ko": {
        "link": "자동 기록 연결하기",
        "home_link": "카드 문자 자동 기록, 연결하는 법",
        "crumb": "안내",
        "title": "아이폰 가계부 자동 입력, 단축어로 카드 문자 기록하는 법",
        "desc": "카드 결제 문자가 오면 아이폰 가계부에 저절로 적히게 하는 방법이에요. 단축어 자동화를 한 번만 만들면 돼요. 연결하는 순서와 기록이 안 될 때 볼 것을 정리했어요.",
        "h1": "아이폰 가계부 자동 입력, 단축어 하나면 돼요",
        "lead": "카드 결제 문자가 오면 Moo가 가게와 금액을 읽어서 적어 줘요. iPhone의 단축어 앱에서 자동화를 한 번만 만들면 돼요.",
        "before_title": "시작하기 전에",
        "before": ["iOS 17 이상인 iPhone과 Moo가 필요해요", "카드사에서 결제 문자를 받고 있어야 해요. 카드 앱 알림만 받는다면 카드사에서 문자 알림을 켜 주세요.", "자동 기록은 Moo Pro 기능이에요. 처음 7일은 무료예요."],
        "steps_title": "연결하는 순서",
        "steps": [
            ("Moo에서 자동 기록 화면으로 가기", "마이에서 ‘카드 결제 문자 자동 기록’을 누르고 ‘단축어 열기’를 눌러요. 새 자동화를 만드는 화면으로 바로 넘어가요."),
            ("‘메시지’ 고르기", "언제 실행할지 고르는 목록에서 ‘메시지’를 골라요."),
            ("‘Web발신’ 붙여넣기", "‘메시지 포함 내용’에 Web발신을 넣고 ‘즉시 실행’을 골라요. 카드 결제 문자에는 이 말이 붙어 있어서 카드마다 따로 만들지 않아도 돼요. Moo에서 넘어왔다면 이미 복사돼 있어요."),
            ("새로운 단축어 만들기", "‘새로운 단축어 생성’을 누르고 Moo를 찾아 ‘Moo에 넣기’를 골라요."),
            ("받은 문자 이어 주기", "흐린 ‘카드 결제 문자’를 누르고 키보드 위의 ‘단축어 입력’을 골라요. 저절로 이어지지 않으니 꼭 눌러 주세요."),
            ("다음 결제 때 확인하기", "카드로 결제한 뒤 Moo의 자동 기록 화면에 ‘연결됐어요’와 마지막 문자가 보이면 끝이에요."),
        ],
        "alt": "카드 결제 문자 자동 기록이 연결된 Moo 화면. 확인할 결제와 연결하는 방법이 보여요",
        "rows_title": "이렇게 적혀요",
        "rows": [
            ("승인", "가게와 금액을 쓴 돈으로 바로 기록해요."),
            ("승인 취소", "같은 결제를 찾아서 지워요."),
            ("할부", "개월 수까지 기록해요."),
            ("해외 결제", "원화로 얼마인지 물어봐요. 환율을 어림잡아 넣지 않아요."),
            ("체크카드", "현금, 체크로 기록해요."),
            ("광고와 인증번호", "읽지 않고 넘어가요."),
        ],
        "faq_title": "기록이 안 될 때",
        "faq": [
            ("목록에서 Moo를 찾을 수 없어요", "‘새로운 단축어 생성’을 먼저 누른 뒤에 Moo를 찾아 주세요. 자동화 화면에서 바로 찾으면 나오지 않아요."),
            ("문자가 왔는데 적히지 않았어요", "자동화가 ‘즉시 실행’으로 되어 있는지 봐 주세요. 실행하기 전에 묻게 되어 있으면 알림을 눌러야 적혀요. ‘카드 결제 문자’ 자리에 ‘단축어 입력’이 들어 있는지도 확인해 주세요."),
            ("어떤 카드를 읽나요?", "신한, KB국민, 삼성, 현대, 롯데, 우리, 하나, NH농협을 비롯한 국내 카드의 결제 문자를 읽어요. 읽지 못한 문자는 자동 기록 화면에 모아 둬요."),
            ("문자 내용이 밖으로 나가나요?", "금액, 가게 이름, 카드 이름만 읽고, 읽는 일은 iPhone 안에서 해요."),
            ("영수증도 찍으면 두 번 적히나요?", "같은 결제는 하나로 합쳐서 한 번만 남겨요."),
        ],
        "end": "적는 일이 줄면 예산만 보면 돼요",
        "end_sub": "하루 예산을 정해 두면 결제할 때마다 오늘 남은 예산이 바로 바뀌어요.",
        "more": "Moo가 하는 일 모두 보기",
    },
    "ja": {
        "link": "自動記録の設定方法",
        "home_link": "Apple Payをショートカットで自動記録する方法",
        "crumb": "ガイド",
        "title": "iPhoneのショートカットで家計簿を自動入力する方法",
        "desc": "Apple Payで支払うと、お店と金額が家計簿に自動で記録されるようにする方法です。ショートカットのオートメーションを一度作るだけ。設定の手順と、記録されないときの確認点をまとめました。",
        "h1": "家計簿の自動入力は、ショートカットひとつで",
        "lead": "Apple Payで支払うと、Mooがお店と金額を記録します。iPhoneの「ショートカット」アプリでオートメーションを一度作るだけです。銀行口座の連携はいりません。",
        "before_title": "はじめる前に",
        "before": ["iOS 17以降のiPhoneとMoo", "ウォレットに登録したカード", "自動記録はMoo Proの機能です。最初の7日間は無料です。"],
        "steps_title": "設定の手順",
        "steps": [
            ("Mooで自動記録の画面を開く", "「マイ」で「Apple Payの支払いを自動記録」をタップし、「ショートカットを開く」をタップします。新しいオートメーションの画面に移ります。"),
            ("「ウォレット」を選ぶ", "iOS 17と18では「取引」という名前です。カードをすべて選び、「すぐに実行」も選びます。"),
            ("新しいショートカットを作る", "「新規ショートカットを作成」をタップし、Mooを探して「Mooに支払いを追加」を選びます。"),
            ("金額とお店をつなぐ", "薄く表示された「金額」と「お店」をタップし、「ショートカットの入力」からそれぞれ金額と加盟店を選びます。"),
            ("次の支払いで確認する", "Apple Payで支払ったあと、Mooの自動記録の画面に「つながりました」と最後の支払いが表示されれば完了です。"),
        ],
        "alt": "自動記録がつながったMooの画面。確認する支払いと、つなぎ方の手順が表示されています",
        "rows_title": "記録される内容",
        "rows": [
            ("Apple Payの支払い", "お店と金額を、使ったお金としてすぐに記録します。"),
            ("外貨の支払い", "いくらで記録するかを聞きます。為替レートを推測して入れることはありません。"),
            ("金額なし", "金額を読み取れないときは、確認リストにまとめます。"),
            ("記録されないもの", "実物のカードでの支払いと、オンラインでカード番号を入力した支払いは入りません。レシートを撮るか、mooに話してください。"),
        ],
        "faq_title": "うまくいかないとき",
        "faq": [
            ("一覧にMooが見つかりません", "先に「新規ショートカットを作成」をタップしてから、Mooを探してください。インストールしたばかりのときは、Mooを一度開いてください。"),
            ("支払ったのに記録されません", "オートメーションが「すぐに実行」になっているか確認してください。実行前に確認する設定だと、通知をタップするまで記録されません。金額とお店に「ショートカットの入力」が入っているかも確認してください。"),
            ("銀行口座の連携は必要ですか？", "いいえ、Mooは銀行口座に接続しません。ショートカットが渡した支払いだけを、iPhoneの中で読み取ります。"),
            ("レシートも撮ると二重に記録されますか？", "いいえ、同じ支払いはひとつにまとめます。"),
        ],
        "end": "記録が減れば、予算を見るだけ",
        "end_sub": "1日の予算を決めておくと、支払うたびに今日の残りの予算がすぐに変わります。",
        "more": "Mooの機能をすべて見る",
    },
    "es": {
        "link": "Configurar el registro automático",
        "home_link": "Cómo registrar Apple Pay con un atajo",
        "crumb": "Guía",
        "title": "Control de gastos en iPhone: Apple Pay con un atajo",
        "desc": "Crea una automatización en Atajos y cada pago con Apple Pay se registra como gasto, con la tienda y el importe. Paso a paso, y qué revisar si no funciona.",
        "h1": "Registra tus gastos solo con un atajo de iPhone",
        "lead": "Pagas con Apple Pay y Moo registra la tienda y el importe. Solo tienes que crear una automatización en la app Atajos, una vez. No hace falta conectar tu banco.",
        "before_title": "Antes de empezar",
        "before": ["Un iPhone con iOS 17 o posterior, y Moo", "Al menos una tarjeta en Wallet", "El registro automático es una función de Moo Pro. Los primeros 7 días son gratis."],
        "steps_title": "Cómo configurarlo",
        "steps": [
            ("Abre el registro automático en Moo", "En la pestaña Yo, toca “Registro automático de Apple Pay” y luego “Abrir Atajos”. Pasas a una automatización nueva."),
            ("Elige “Wallet”", "En iOS 17 y 18 se llama “Transacción”. Elige todas las tarjetas y también “Ejecutar inmediatamente”."),
            ("Crea un atajo nuevo", "Toca “Crear atajo nuevo”, busca Moo y elige “Añadir pago a Moo”."),
            ("Conecta el importe y la tienda", "Toca “Importe” y “Tienda”, que aparecen en gris. En “Entrada del atajo”, elige el importe para uno y el comercio para el otro."),
            ("Compruébalo con tu próximo pago", "Después de pagar con Apple Pay, la pantalla de registro automático de Moo muestra “Conectado” y el último pago."),
        ],
        "alt": "Pantalla de registro automático de Moo, conectada, con los pasos para configurar el atajo",
        "rows_title": "Qué se registra",
        "rows": [
            ("Pagos con Apple Pay", "La tienda y el importe se registran al momento como gasto."),
            ("Otra moneda", "Moo te pregunta cuánto registrar. No calcula el cambio a ojo."),
            ("Sin importe", "Si no se puede leer el importe, el pago va a la lista por revisar."),
            ("Lo que no entra", "No entran los pagos con la tarjeta física ni los hechos online con el número de tarjeta. Haz una foto del recibo o díselo a moo."),
        ],
        "faq_title": "Si algo no funciona",
        "faq": [
            ("No encuentro Moo en la lista", "Toca primero “Crear atajo nuevo” y busca Moo después. Si acabas de instalarlo, ábrelo una vez."),
            ("He pagado y no se ha registrado nada", "Comprueba que la automatización esté en “Ejecutar inmediatamente”. Si pregunta antes de ejecutarse, no se registra nada hasta que toques el aviso. Revisa también que el importe y la tienda estén conectados a “Entrada del atajo”."),
            ("¿Tengo que conectar mi banco?", "No, Moo no se conecta a cuentas bancarias. El atajo solo pasa el pago a la app, y se lee en tu iPhone."),
            ("¿Se registra dos veces si añado el recibo?", "No, si el mismo pago entra también con un recibo, se unen en uno."),
        ],
        "end": "Empieza con un presupuesto diario",
        "end_sub": "Cuando los gastos se registran solos, solo queda mirar cuánto puedes gastar hoy.",
        "more": "Ver todo lo que hace Moo",
    },
}


ICONS = {
    "heart": '<path d="M17 4c-3.2 0-5 2.667-5 4 0-1.333-1.8-4-5-4S3 6.667 3 8c0 7 9 12 9 12s9-5 9-12c0-1.333-.8-4-4-4z"/>',
    "lock": '<path d="M8 10H6a2 2 0 0 0-2 2v7a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-7a2 2 0 0 0-2-2h-2m-8 0V7a4 4 0 0 1 4-4v0a4 4 0 0 1 4 4v3m-8 0h8m-4 4v3"/>',
    "bolt": '<path d="M4 14 14 3v7h6L10 21v-7H4z"/>',
    "chevron": '<path d="m17 10-5 5-5-5"/>',
    "check": '<path d="m5 12.5 4.5 4.5L19 7.5"/>',
    "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.6 2.5 3.8 5.6 3.8 9s-1.2 6.5-3.8 9c-2.6-2.5-3.8-5.6-3.8-9S9.4 5.5 12 3z"/>',
    "chat": '<path d="M12 4c4.7 0 8.5 3.2 8.5 7.2s-3.8 7.2-8.5 7.2c-.9 0-1.7-.1-2.5-.3L5 20l.9-3.6c-1.5-1.3-2.4-3.1-2.4-5.2C3.5 7.2 7.3 4 12 4z"/><path d="M8.5 10h7M8.5 13h4.5"/>',
    "home": '<path d="M4 11.2 12 4l8 7.2V19a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1v-7.8z"/>',
    "card": '<rect x="3" y="6" width="18" height="13" rx="2.2"/><path d="M3 10.5h18M7 15h3"/>',
    "flag": '<path d="M6 21V4h11.5l-2.2 4 2.2 4H6"/>',
    "person": '<circle cx="12" cy="8" r="3.6"/><path d="M5 20c.8-3.5 3.6-5.5 7-5.5s6.2 2 7 5.5"/>',
    "plus": '<path d="M12 5v14M5 12h14"/>',
    "up": '<path d="M12 19V5M6 11l6-6 6 6"/>',
    "target": '<circle cx="12" cy="12" r="8.5"/><circle cx="12" cy="12" r="4"/><path d="M12 12h.01"/>',
    "camera": '<path d="M4 8.5a2 2 0 0 1 2-2h2L9.5 4.5h5L16 6.5h2a2 2 0 0 1 2 2V17a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2V8.5z"/><circle cx="12" cy="12.7" r="3.2"/>',
    "calendar": '<rect x="4" y="5" width="16" height="15" rx="2.2"/><path d="M4 10h16M8.5 3v4M15.5 3v4"/>',
    "grid": '<rect x="4" y="4" width="7" height="7" rx="1.8"/><rect x="13" y="4" width="7" height="7" rx="1.8"/><rect x="4" y="13" width="7" height="7" rx="1.8"/><rect x="13" y="13" width="7" height="7" rx="1.8"/>',
    "bell": '<path d="M6 10a6 6 0 1 1 12 0c0 4 1.5 5.5 2 6.5H4c.5-1 2-2.5 2-6.5z"/><path d="M10 19.5a2 2 0 0 0 4 0"/>',
    "sparkle": '<path d="M11 4l1.7 4.8L17.5 10.5l-4.8 1.7L11 17l-1.7-4.8L4.5 10.5l4.8-1.7L11 4z"/><path d="M18.5 15.5v4M16.5 17.5h4"/>',
    "yes": '<circle cx="12" cy="12" r="9"/><path d="m8.3 12.3 2.5 2.5 4.9-5.3"/>',
    "no": '<circle cx="12" cy="12" r="9"/><path d="m9 9 6 6M15 9l-6 6"/>',
}
APPLE = "M12.152 6.896c-.948 0-2.415-1.078-3.96-1.04-2.04.027-3.91 1.183-4.961 3.014-2.117 3.675-.546 9.103 1.519 12.09 1.013 1.454 2.208 3.09 3.792 3.039 1.52-.065 2.09-.987 3.935-.987 1.831 0 2.35.987 3.96.948 1.637-.026 2.676-1.48 3.676-2.948 1.156-1.688 1.636-3.325 1.662-3.415-.039-.013-3.182-1.221-3.22-4.857-.026-3.04 2.48-4.494 2.597-4.559-1.429-2.09-3.623-2.324-4.39-2.376-2-.156-3.675 1.09-4.61 1.09zM15.53 3.83c.843-1.012 1.4-2.427 1.245-3.83-1.207.052-2.662.805-3.532 1.818-.78.896-1.454 2.338-1.273 3.714 1.338.104 2.715-.688 3.559-1.701"

# moo 그림. 앱의 BuffaloArt(ios/Hope/Design/Buffalo.swift)와 같은 칸이다. 앱처럼 움직이지 않고 눈과 선글라스만 바뀐다.
MOO = [
    "....bb......................",
    "...bcb....bbbbb........bb...",
    "..bcb...bbdddeebbb.....bcb..",
    ".bccb.bbdddbbdbddebb....bcb.",
    ".bccbbeedbbeddddddddb...bcfb",
    ".bfccbbbbeddddddcdcdebbbccfb",
    ".bffcccccbededdddcedbbfccffb",
    "..bffcccfbeeeddeddebbebfffb.",
    ".bebffffbedddeebedbeddbbbb..",
    ".beebbbbedddddeebbeddddbedb.",
    "beebdddeeddbbdddeeddbbdbbbdb",
    "bebdebbeddbbabdddddgabbbeeeb",
    "bdbbdeebddbbbbdddddgbbbbbbb.",
    "bddebbbedddbbddbbbbbbbdb....",
    "beddeeeeddddddbdcccdbdddb...",
    "bedddddbeddddbdbdddbdbddb...",
    "bedddddbeddddbdddddddbdeb...",
    "beedddddbeeddbedbbbdebehb...",
    "beeddddddbheeebedddbbebb....",
    ".beeddddddeeeeebbbbeeheb....",
    ".bebededddddeeeeeeeeeeb.....",
    "..bbeeeeddddddeeeeeeeb......",
    "..bebeebddddeddeeehebb......",
    "..beebbbedddbeeeehbeb.......",
    "...bhhb.bdddbbbbbbeeb.......",
    "...bbb..beeeb...bhhb........",
    ".........bbb.....bbb........",
]
MOO_COLORS = {"a": "#ffffff", "b": "#10142f", "c": "#f9e1b9", "d": "#db9e6f", "e": "#ad6d5a", "f": "#d2af91", "g": "#1c2248", "h": "#6c4b5c", "k": "#05070f"}
# 감은 눈: 앱의 closing과 같은 칸을 털색으로 덮는다.
MOO_LIDS = [(10, [11, 12]), (11, [10, 11, 12, 13]), (13, [11, 12]), (10, [20, 21]), (11, [19, 20, 21])]
MOO_SHADES = [
    ".....kkkkkkkkkkkkkkkkkkk....",
    ".........kkakakk.kkakakk....",
    ".........kakakkk.kakakkk....",
    ".........kkkkkkk.kkkkkkk....",
    "..........kkkkk...kkkkk.....",
]
MOO_SHADES_ROW = 9

# 휴대폰 화면 위의 신호, 와이파이, 배터리
STATUS = ('<svg viewBox="0 0 68 14" aria-hidden="true"><g fill="currentColor"><rect y="9" width="3.2" height="5" rx="1"/><rect x="5" y="6.5" width="3.2" height="7.5" rx="1"/>'
          '<rect x="10" y="3.5" width="3.2" height="10.5" rx="1"/><rect x="15" y=".5" width="3.2" height="13.5" rx="1"/></g>'
          '<path d="M24.5 5.2a10.5 10.5 0 0 1 14 0M27 8a6.8 6.8 0 0 1 9 0" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/><circle cx="31.5" cy="11.6" r="1.6" fill="currentColor"/>'
          '<rect x="44.5" y="1" width="20" height="12" rx="3.6" fill="none" stroke="currentColor" stroke-opacity=".4"/><rect x="46.3" y="2.8" width="16.4" height="8.4" rx="2" fill="currentColor"/>'
          '<rect x="65.6" y="4.8" width="1.8" height="4.4" rx=".9" fill="currentColor" fill-opacity=".45"/></svg>')


def url(lang, page):
    return f"{PAPERS if page in ('support/', 'privacy/') else SITE}/{'' if lang == 'en' else lang + '/'}{page}"


def href(lang, page):
    return f"/moo/{'' if lang == 'en' else lang + '/'}{page}"


def esc(s):
    return html.escape(s, quote=False)


def icon(name, cls="ic"):
    return f'<svg class="{cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[name]}</svg>'


def apple():
    return f'<svg class="apple" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="{APPLE}"/></svg>'


def badge(lang):
    if not STORE:
        return ""
    small, big = LANDING[lang]["badge"]
    return f'<a class="store" href="{STORE}" translate="no">{apple()}<span><small>{esc(small)}</small><strong>{esc(big)}</strong></span></a>'


def cells(art, top=0, only=None):
    """칸을 색마다 한 path로 묶는다."""
    paths = {}
    for y, row in enumerate(art):
        for x, c in enumerate(row):
            if c == "." or (only and (y, x) not in only):
                continue
            paths.setdefault(c, []).append(f"M{x} {y + top}h1v1h-1z")
    return "".join(f'<path fill="{MOO_COLORS[c]}" d="{"".join(d)}"/>' for c, d in sorted(paths.items()))


def moo():
    lids = {(r, c) for r, cs in MOO_LIDS for c in cs}
    closed = [["d" if (y, x) in lids else ch for x, ch in enumerate(row)] for y, row in enumerate(MOO)]
    return (f'<svg class="moo" viewBox="0 -6 28 33" shape-rendering="crispEdges" role="img" aria-label="moo">'
            f'<g>{cells(MOO)}</g><g class="lids">{cells(closed, only=lids)}</g>'
            f'<g class="shades">{cells(MOO_SHADES, top=MOO_SHADES_ROW)}</g></svg>')


# 기울인 휴대폰의 옆면 색: 앞에서 뒤로(0→1). 앞뒤 모서리는 밝고 가운데는 어둡다(검은 금속에 비친 빛).
SIDE = [(0, "2b2b30"), (.06, "9a9ba4"), (.13, "3c3c42"), (.3, "17171a"), (.46, "313136"), (.62, "121214"),
        (.86, "1e1e22"), (.94, "74757e"), (1, "1a1a1d")]


def shade(t):
    """SIDE에서 t(0~1) 자리의 색."""
    for (t0, c0), (t1, c1) in zip(SIDE, SIDE[1:]):
        if t <= t1:
            v = (t - t0) / (t1 - t0)
            return "#" + "".join(f"{round(int(c0[i:i + 2], 16) * (1 - v) + int(c1[i:i + 2], 16) * v):02x}" for i in (0, 2, 4))
    return "#" + SIDE[-1][1]


def frame(inner, cls="", depth=0):
    """실제 iPhone처럼: 티타늄 테두리, 검은 베젤, 옆 버튼, 유리 반사, 부드러운 그림자.
    depth를 주면 기울여 보여줄 때의 옆면 두께를 그만큼 겹쳐 그린다(같은 모양을 뒤로 쌓는다)."""
    if depth:
        side = '<span class="side">' + "".join(f'<i style="--n:{n};--c:{shade(n / depth)}"></i>' for n in range(1, depth + 1)) + '</span>'
        middle = range(round(depth * .3), round(depth * .72))   # 옆 버튼은 옆면 가운데에
        keys = "".join(f'<b class="key {name}" style="--n:{n}"></b>' for name in ("action", "up", "down") for n in middle)
        cls = (cls + " deep").strip()
    else:
        side = ""
        keys = '<b class="key action"></b><b class="key up"></b><b class="key down"></b><b class="key power"></b>'
    return (f'<div class="phone{" " + cls if cls else ""}"><span class="cast"></span>{side}{keys}'
            f'<div class="edge"><div class="body"><div class="screen">{inner}</div><span class="glass"></span></div></div></div>')


def clip(lang, shot, on=False):
    """기능이 움직이는 영상(앱을 시뮬레이터에서 녹화한 것, 앱 레포 design/site/record.sh). 보일 때만 받는다.
    같은 영상이 작은 크기로도 있고(sizes.sh), 화면에 그려지는 크기에 가까운 것을 site.js가 고른다."""
    src = f"/moo/assets/video/{lang}/{shot}"
    return (f'<video muted playsinline preload="none" poster="{src}.webp" data-shot="{shot}" data-src="{src}"'
            f'{" class=\"on\"" if on else ""} aria-hidden="true"><source src="{src}.mp4" type="video/mp4"></video>')


def said(item):
    """moo가 한 말 한 줄, 또는 기록 카드."""
    if item[0] == "say":
        return f'<p class="m moo-say">{esc(item[1])}</p>'
    _, kind, when, old, amount, name, note = item
    return (f'<div class="m rec"><span class="meta">{esc(kind)}<i></i>{esc(when)}</span><b class="name">{esc(name)}</b>'
            f'{f"<s>{esc(old)}</s>" if old else ""}<strong>{esc(amount)}</strong><span class="ok">{esc(note)}</span></div>')


def chat(lang):
    """첫 화면 휴대폰 안: 큰 인사, 내 말풍선, moo의 답, 아래에 입력 칸과 탭 막대. 대화 셋이 차례로 돈다(site.js).
    말과 기록 카드는 앱의 것이다. 아래는 앱처럼 유리 알약 둘이 떠 있고(iOS 26 리퀴드 글래스), 탭 막대에는 그림만 있다.
    스크립트가 없으면 첫 대화만 보인다."""
    h = LANDING[lang]
    talks = "".join(f'<div class="talk"><p class="m me">{esc(me)}</p>{"".join(said(i) for i in items)}</div>'
                    for me, items in h["talks"])
    tabs = "".join(f'<span{" class=\"on\"" if i == 0 else ""}>{icon(name)}</span>'
                   for i, name in enumerate(("chat", "home", "card", "flag", "person")))
    return (f'<div class="chat" aria-hidden="true">'
            f'<div class="status"><b>9:41</b>{STATUS}</div>'
            f'<div class="hello">{moo()}<p>{esc(h["hello"])}</p></div>'
            f'<div class="talks">{talks}</div>'
            f'<div class="dock">'
            f'<div class="field glass"><span class="plus">{icon("plus")}</span><span class="typed" data-hint="{html.escape(h["hint"])}"></span>'
            f'<span class="send">{icon("up")}</span></div>'
            f'<div class="tabs glass">{tabs}</div></div></div>')


def lines(text):
    """문장마다 줄을 바꾼다(한 문장이면 그대로). 줄 하나가 좁은 칸에서 다시 접히는 것은 브라우저에 맡긴다."""
    text = re.sub("([’」])(?=[가-힣ぁ-ん])", "\\1\u2060", text)   # 따옴표 뒤의 조사가 혼자 다음 줄로 떨어지지 않게
    parts = [p for p in re.split(r"(?<=[.!?])\s+|(?<=[。！？])(?=[^\s」』）)])", text) if p]
    if len(parts) < 2:
        return esc(text)
    return " ".join(f'<span class="ln">{esc(p)}</span>' for p in parts)


def two(pair):
    """두 줄 제목: 둘째 줄은 흐리게 보인다."""
    return f'{esc(pair[0])} <span>{esc(pair[1])}</span>'


def linked(data):
    """검색엔진이 읽는 구조화 데이터(JSON-LD) 한 덩이."""
    text = json.dumps({"@context": "https://schema.org", **data}, ensure_ascii=False).replace("</", "<\\/")
    return f'<script type="application/ld+json">{text}</script>'


def app_data(lang):
    """앱 정보. 가격은 요금제의 무료 줄에서 온다. 별점은 진짜 리뷰가 생기기 전에는 넣지 않는다."""
    t, h = TEXT[lang], LANDING[lang]
    currency = {"en": "USD", "ko": "KRW", "ja": "JPY", "es": "EUR"}[lang]
    return linked({
        "@type": "MobileApplication", "name": "Moo", "url": url(lang, ""), "description": t["home_desc"], "inLanguage": lang,
        "image": f"{SITE}/assets/icon.png", "operatingSystem": "iOS 17.0", "applicationCategory": "FinanceApplication",
        **({"installUrl": STORE} if STORE else {}), "featureList": [name for _, name, _ in h["all"]],
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": currency}})


def trail(lang, page, name):
    """검색 결과의 주소 자리에 보이는 길: Moo > 이 페이지."""
    return linked({"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Moo", "item": url(lang, "")},
        {"@type": "ListItem", "position": 2, "name": name, "item": url(lang, page)}]})


def layout(lang, page, title, desc, body, data=""):
    t, h = TEXT[lang], LANDING[lang]
    alternates = "\n".join(f'  <link rel="alternate" hreflang="{l}" href="{url(l, page)}">' for l in LANGS)
    choices = "\n".join(
        f'          <li><a href="{href(l, page)}" lang="{l}" hreflang="{l}"{" aria-current=\"true\"" if l == lang else ""}>{NAMES[l]}{icon("check") if l == lang else ""}</a></li>'
        for l in LANGS)
    app_meta = '\n  <meta name="apple-itunes-app" content="app-id=6849076683">' if page == "" else ""
    # 소개 페이지는 처음 들어올 때 한 번(탭을 닫기 전까지) 앱 스플래시처럼 로고를 그린다.
    intro_check = (';try{if(!sessionStorage.getItem("moo-intro")&&!matchMedia("(prefers-reduced-motion: reduce)").matches)'
                   'document.documentElement.classList.add("intro-on")}catch(e){}') if page == "" else ""
    locales = "\n".join(f'  <meta property="og:locale:alternate" content="{LOCALES[l]}">' for l in LANGS if l != lang)
    year = "2026"
    phone_js = '\n  <script src="/moo/assets/phone.js" defer></script>' if page == "" else ""
    home_at = href(lang, "")
    features, pricing, questions = h["menu"]
    app, help_, legal = h["foot"]
    return f"""<!doctype html>
<html lang="{lang}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{esc(title)}</title>
  <meta name="description" content="{html.escape(desc)}">
  <meta name="theme-color" content="#ffffff">
  <link rel="canonical" href="{url(lang, page)}">
{alternates}
  <link rel="alternate" hreflang="x-default" href="{url('en', page)}">
  <link rel="icon" href="/moo/assets/favicon.png">
  <link rel="apple-touch-icon" href="/moo/assets/icon.png">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="Moo">
  <meta property="og:url" content="{url(lang, page)}">
  <meta property="og:title" content="{html.escape(title)}">
  <meta property="og:description" content="{html.escape(desc)}">
  <meta property="og:image" content="{SITE}/assets/og/{lang}.jpg">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:locale" content="{LOCALES[lang]}">
{locales}
  <meta name="twitter:card" content="summary_large_image">{app_meta}
  {data}
  <link rel="preload" href="/moo/assets/JetBrainsMono-Variable.ttf" as="font" type="font/ttf" crossorigin>
  <link rel="stylesheet" href="/moo/assets/site.css">
  <script>document.documentElement.classList.add("js"){intro_check}</script>
  <script src="/moo/assets/site.js" defer></script>{phone_js}
</head>
<body>
  <header class="top">
    <a class="brand" href="{home_at}" translate="no"><img src="/moo/assets/icon.png" alt="" width="30" height="30">Moo</a>
    <nav class="links"><a href="{home_at}#features">{esc(features)}</a><a href="{home_at}#pricing">{esc(pricing)}</a><a href="{home_at}#faq">{esc(questions)}</a><a href="{href(lang, 'support/')}">{esc(t['nav'][0])}</a></nav>
    <details class="lang">
      <summary aria-label="{esc(h['lang'])}">{icon("globe")}<span>{NAMES[lang]}</span>{icon("chevron", "ic chev")}</summary>
      <div class="menu" translate="no">
        <ul>
{choices}
        </ul>
      </div>
    </details>
    {f'<a class="cta" href="{STORE}" translate="no">{apple()}App Store</a>' if STORE else ""}
  </header>
{body}
  <footer class="foot">
    <div class="foot-in">
      <a class="brand" href="{home_at}" translate="no"><img src="/moo/assets/icon.png" alt="" width="26" height="26">Moo</a>
      <nav class="cols">
        <div><h4>{esc(app)}</h4><a href="{home_at}#features">{esc(features)}</a><a href="{home_at}#pricing">{esc(pricing)}</a><a href="{home_at}#faq">{esc(questions)}</a>{f'<a href="{STORE}" translate="no">App Store</a>' if STORE else ""}</div>
        <div><h4>{esc(help_)}</h4><a href="{href(lang, 'support/')}">{esc(t['nav'][0])}</a><a href="{href(lang, GUIDE_PAGE)}">{esc(GUIDE[lang]['link'])}</a>{'<a href="https://wlswo.cloud/tools/living-budget/">생활비 계산기</a>' if lang == "ko" else ""}<a href="mailto:{MAIL}">{MAIL}</a></div>
        <div><h4>{esc(legal)}</h4><a href="{href(lang, 'privacy/')}">{esc(t['nav'][1])}</a></div>
      </nav>
    </div>
    <p class="fine">&copy; {year} Moo. {esc(h['legal'])}</p>
  </footer>
</body>
</html>
"""


def plan(lang, i, row):
    """요금제 카드 하나. 셋째(Moo AI Pro)에는 무지개 테두리와 빛이 돈다."""
    name, price, per, tag, items = row
    ai = i == 2
    lines = "".join(f"<li>{icon('check')}{esc(x)}</li>" for x in items)
    every = f'<span class="per">/ {esc(per)}</span>' if per else ""
    best = f'<span class="best">{icon("sparkle")}{esc(LANDING[lang]["plans_best"])}</span>' if ai else ""
    return (f'      <li class="tier{" ai" if ai else ""} reveal" style="--d:{i * 90}ms">{"<i class=\"aura\"></i>" if ai else ""}'
            f'<div class="card"><div class="head"><h3 translate="no">{esc(name)}</h3>{best}</div>'
            f'<p class="price"><b>{esc(price)}</b>{every}</p><p class="why">{esc(tag)}</p><ul>{lines}</ul></div></li>')


def home(lang):
    t, h = TEXT[lang], LANDING[lang]
    facts = "".join(f'<li>{icon("check")}{esc(f)}</li>' for f in h["facts"])
    by_moo, by_me = h["jobs_by"]
    jobs = "\n".join(
        f'        <li class="reveal" style="--d:{i * 70}ms"><span class="n">{i + 1}</span><div><h3>{esc(a)}</h3><p>{lines(b)}</p></div>'
        f'<span class="by">{esc(by_me if i == len(h["jobs"]) - 1 else by_moo)}</span></li>'
        for i, (a, b) in enumerate(h["jobs"]))
    # moo와 대화: 카드마다 작은 대화. 말로 기록(되돌리기), 물어보기, moo가 먼저 알려 주는 것.
    log_me, log_moo, toast, undo = h["log"]
    ask_me, ask_moo = h["ask"]
    (hey_a, hey_b), todo = h["first"]
    minis = [
        f'<p class="m me">{esc(log_me)}</p><p class="m">{esc(log_moo)}</p>'
        f'<div class="toast">{icon("check")}<span>{esc(toast)}</span><b>{esc(undo)}</b></div>',
        f'<p class="m me">{esc(ask_me)}</p><p class="m">{esc(ask_moo)}</p>',
        f'<div class="hey">{moo()}<p>{esc(hey_a)}<br>{esc(hey_b)}</p></div><ul class="todo">'
        + "".join(f'<li>{icon(name)}<span>{esc(text)}</span><b>{esc(value)}</b></li>' for name, text, value in todo) + '</ul>',
    ]
    cards = "\n".join(
        f'        <li class="reveal" style="--d:{i * 90}ms"><h3>{esc(a)}</h3><p>{lines(b)}</p><div class="mini" aria-hidden="true">{mini}</div></li>'
        for i, ((a, b), mini) in enumerate(zip(h["agent"], minis)))
    # 앱 화면: 알약(짧은 이름) → 제목과 설명 → 휴대폰 안의 영상
    first = h["tour"][0][0]
    pills = "".join(
        f'<button class="pill{" on" if shot == first else ""}" type="button" role="tab" aria-selected="{"true" if shot == first else "false"}" data-shot="{shot}">{esc(name)}</button>'
        for name, (shot, _, _) in zip(h["tabs"], h["tour"]))
    shots = "\n".join(
        f'          <div class="shot{" on" if shot == first else ""}" data-shot="{shot}"><span class="num">{i:02d}</span><h3>{esc(a)}</h3><p>{lines(b)}</p></div>'
        for i, (shot, a, b) in enumerate(h["tour"], 1))
    stack = "".join(clip(lang, shot, shot == first) for shot, _, _ in h["tour"])
    grid = "\n".join(
        f'        <li class="reveal" style="--d:{(i % 3) * 70}ms">{icon(name)}<div><h3>{esc(a)}</h3><p>{lines(b)}</p></div></li>'
        for i, (name, a, b) in enumerate(h["all"]))
    ours, theirs = h["vs_cols"]
    vs = "\n".join(
        f'          <tr><th scope="row">{esc(label)}</th><td><span>{icon("yes")}{esc(a)}</span></td><td><span>{esc(b)}</span></td></tr>'
        for label, a, b in h["vs"])
    points = "\n".join(
        f'          <li class="reveal"{" data-shades" if name == "bolt" else ""} tabindex="0" style="--d:{i * 80}ms">{icon(name)}<div><h3>{esc(a)}</h3><p>{lines(b)}</p></div></li>'
        for i, (name, a, b) in enumerate(h["points"]))
    plans = "\n".join(plan(lang, i, row) for i, row in enumerate(h["plans"]))
    body = f"""  <div class="intro" aria-hidden="true"><canvas></canvas></div>
  <main class="home">
  <section class="hero">
    <p class="tag reveal"><i></i>{esc(h['tag'])}</p>
    <h1 class="reveal" style="--d:70ms">{two(h['h1'])}</h1>
    <p class="sub reveal" style="--d:140ms">{lines(h['sub'])}</p>
    <div class="get reveal" style="--d:210ms">{badge(lang)}</div>
    <ul class="facts reveal" style="--d:280ms">{facts}</ul>
    <div class="hero-phone reveal" style="--d:240ms">
      <span class="glow"></span>
      <div class="tilt">{frame(chat(lang), depth=20)}</div>
    </div>
  </section>
  <section class="jobs two">
    <div class="side">
      <p class="eyebrow reveal">{esc(h['jobs_eyebrow'])}</p>
      <h2 class="reveal" style="--d:60ms">{two(h['jobs_title'])}</h2>
      <p class="lede reveal" style="--d:120ms">{lines(h['jobs_sub'])}</p>
    </div>
    <ol class="rows">
{jobs}
    </ol>
  </section>
  <section class="agent">
    <p class="eyebrow reveal">{esc(h['agent_eyebrow'])}</p>
    <h2 class="reveal" style="--d:60ms">{two(h['agent_title'])}</h2>
    <ul class="cards">
{cards}
    </ul>
    <p class="small reveal">{lines(h['agent_note'])}</p>
  </section>
  <section class="show" id="features">
    <div class="center">
      <p class="eyebrow reveal">{esc(h['show_eyebrow'])}</p>
      <h2 class="reveal" style="--d:60ms">{two(h['show_title'])}</h2>
      <p class="lede reveal" style="--d:120ms">{lines(h['show_sub'])}</p>
    </div>
    <div class="pills reveal" role="tablist">{pills}</div>
    <div class="stage reveal">
      <div class="shots">
{shots}
      </div>
      {frame(stack)}
    </div>
  </section>
  <section class="all">
    <h2 class="reveal">{esc(h['all_title'])}</h2>
    <p class="lede reveal" style="--d:60ms">{lines(h['all_sub'])}</p>
    <ul class="grid">
{grid}
    </ul>
  </section>
  <section class="vs two">
    <div class="side">
      <p class="eyebrow reveal">{esc(h['vs_eyebrow'])}</p>
      <h2 class="reveal" style="--d:60ms">{two(h['vs_title'])}</h2>
      <p class="lede reveal" style="--d:120ms">{lines(h['vs_sub'])}</p>
    </div>
    <table class="table reveal">
      <thead><tr><td></td><th scope="col">{esc(ours)}</th><th scope="col">{esc(theirs)}</th></tr></thead>
      <tbody>
{vs}
      </tbody>
    </table>
  </section>
  <section class="mate two">
    <div class="moo-box reveal">
      <p class="bubble">{lines(h['mate_line'])}</p>
      {moo()}
    </div>
    <div>
      <h2 class="reveal">{esc(h['mate_title'])}</h2>
      <ul class="points">
{points}
      </ul>
    </div>
  </section>
  <section class="plans" id="pricing">
    <div class="center">
      <p class="eyebrow reveal">{esc(h['plans_eyebrow'])}</p>
      <h2 class="reveal" style="--d:60ms">{two(h['plans_title'])}</h2>
      <p class="lede reveal" style="--d:120ms">{lines(h['plans_sub'])}</p>
    </div>
    <ul class="tiers">
{plans}
    </ul>
    <p class="small reveal">{lines(h['plans_note'])}</p>
  </section>
{faq(lang)}
  </main>"""
    return layout(lang, "", t["home_title"], t["home_desc"], body, app_data(lang))


# 소개 페이지 맨 끝의 자주 묻는 질문: 지원 페이지의 질문 중 처음 오는 사람이 궁금해할 것만.
FAQ_PICK = (0, 1, 2, 5, 9, 3, 7)


def faq(lang):
    t, h = TEXT[lang], LANDING[lang]
    items = [t["faq"][i] for i in FAQ_PICK]
    rows = "\n".join(
        f'      <details class="reveal" style="--d:{i * 40}ms"><summary><span>{esc(q)}</span><i class="pm" aria-hidden="true"></i></summary>'
        f'<div class="a"><p>{lines(a)}</p></div></details>'
        for i, (q, a) in enumerate(items))
    ld = linked({"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]})
    return f"""  <section class="faq two" id="faq">
    <div class="side">
      <h2 class="reveal">{esc(t['faq_title'])} <span>{esc(h['end_title'])}</span></h2>
      <div class="get reveal" style="--d:70ms">{badge(lang)}</div>
      <p class="more reveal" style="--d:140ms"><a class="link" href="{href(lang, 'support/')}">{esc(h['faq_more'])}</a><br><a class="link" href="{href(lang, GUIDE_PAGE)}">{esc(GUIDE[lang]['home_link'])}</a></p>
    </div>
    <div class="qa">
{rows}
    </div>
    {ld}
  </section>"""


def doc(lang, title, lead, items, extra="", updated=""):
    rows = "\n".join(f"        <dt>{esc(a)}</dt>\n        <dd>{esc(b)}</dd>" for a, b in items)
    return f"""  <main class="page doc">
    <p class="kicker">Moo</p>
    <h1>{esc(title)}</h1>{f'{chr(10)}    <p class="updated">{esc(updated)}</p>' if updated else ''}
    <p class="lead">{esc(lead)}</p>{extra}
    <div class="box">
      <dl>
{rows}
      </dl>
    </div>
  </main>"""


def guide(lang):
    """검색해서 들어오는 사람을 위한 안내: 결제를 단축어로 자동 기록하기."""
    g = GUIDE[lang]
    before = "".join(f"<li>{icon('check')}<span>{lines(x)}</span></li>" for x in g["before"])
    steps = "\n".join(f'        <li><h3>{esc(a)}</h3><p>{lines(b)}</p></li>' for a, b in g["steps"])
    def rows(items):
        return "\n".join(f"        <dt>{esc(a)}</dt>\n        <dd>{lines(b)}</dd>" for a, b in items)
    shot = f'<img src="/moo/assets/video/{lang}/auto.webp" alt="{html.escape(g["alt"])}" width="880" height="1912">'
    body = f"""  <main class="page doc guide">
    <p class="kicker"><a href="{href(lang, '')}">Moo</a> / {esc(g['crumb'])}</p>
    <h1>{esc(g['h1'])}</h1>
    <p class="lead">{lines(g['lead'])}</p>
    <h2>{esc(g['before_title'])}</h2>
    <ul class="ready">{before}</ul>
    <h2>{esc(g['steps_title'])}</h2>
    <div class="how">
      <ol class="steps">
{steps}
      </ol>
      {frame(shot)}
    </div>
    <h2>{esc(g['rows_title'])}</h2>
    <div class="box">
      <dl>
{rows(g['rows'])}
      </dl>
    </div>
    <h2>{esc(g['faq_title'])}</h2>
    <div class="box">
      <dl>
{rows(g['faq'])}
      </dl>
    </div>
    <div class="next">
      <h2>{esc(g['end'])}</h2>
      <p>{lines(g['end_sub'])}</p>
      <div class="get">{badge(lang)}</div>
      <p><a class="link" href="{href(lang, '')}">{esc(g['more'])}</a></p>
    </div>
  </main>"""
    return layout(lang, GUIDE_PAGE, f'{g["title"]} | Moo', g["desc"], body, trail(lang, GUIDE_PAGE, g["link"]))


def support(lang):
    t = TEXT[lang]
    extra = f'\n    <p>{t["support_mail"].format(m=MAIL)}</p>\n    <h2>{esc(t["faq_title"])}</h2>'
    body = doc(lang, t["support_title"], t["support_lead"], t["faq"], extra)
    return layout(lang, "support/", f'{t["support_title"]}, Moo', t["support_lead"], body, trail(lang, "support/", t["support_title"]))


def privacy(lang):
    t = TEXT[lang]
    body = doc(lang, t["privacy_title"], t["privacy_lead"], t["privacy"], updated=t["updated"])
    body = body.replace("  </main>", f'    <h2>{esc(t["contact"])}</h2>\n    <p><a class="link" href="mailto:{MAIL}">{MAIL}</a></p>\n  </main>')
    return layout(lang, "privacy/", f'{t["privacy_title"]}, Moo', t["privacy_lead"], body, trail(lang, "privacy/", t["privacy_title"]))


def dates():
    """지난 사이트맵에 적힌 페이지마다의 고친 날."""
    old = ROOT / "sitemap.xml"
    return dict(re.findall(r"<loc>([^<]+)</loc>\s*<lastmod>([^<]+)</lastmod>", old.read_text())) if old.exists() else {}


def main():
    was, today = dates(), datetime.date.today().isoformat()
    entries = []
    for lang in LANGS:
        base = ROOT if lang == "en" else ROOT / lang
        for page, make in zip(PAGES, (home, guide, support, privacy)):
            folder = base / page
            folder.mkdir(parents=True, exist_ok=True)
            text = make(lang)
            assert "·" not in text, (lang, page)
            file, at = folder / "index.html", url(lang, page)
            # 고친 날은 글이 정말 바뀌었을 때만 오늘로 옮긴다. 검색엔진은 거짓 날짜를 믿지 않는다.
            same = file.exists() and file.read_text() == text
            file.write_text(text)
            others = "".join(f'<xhtml:link rel="alternate" hreflang="{l}" href="{url(l, page)}"/>' for l in LANGS)
            if not at.startswith(SITE):
                continue  # 사이트맵에는 원본이 wlswo.cloud인 쪽만 적는다
            entries.append(f"  <url><loc>{at}</loc>\n    <lastmod>{was.get(at, today) if same else today}</lastmod>\n    {others}"
                           f'<xhtml:link rel="alternate" hreflang="x-default" href="{url("en", page)}"/></url>')
    (ROOT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
                                      'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + "\n".join(entries) + "\n</urlset>\n")
    print(f"{len(entries)}쪽을 만들었다")


if __name__ == "__main__":
    main()
