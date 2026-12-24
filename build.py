#!/usr/bin/env python3
"""Moo 사이트(https://wlswo.me/moo/)를 만든다: 소개, 지원, 개인정보 처리방침. 영어(기본), 한국어, 일본어, 스페인어.

글은 모두 이 파일의 TEXT에 있다. 고친 뒤 `python3 -I build.py`를 돌리면 폴더마다 index.html이 다시 생긴다.
GitHub Pages가 main 브랜치의 이 폴더를 그대로 보여 준다(빌드 단계 없음).
가운뎃점은 쓰지 않는다(앱과 같은 규칙).
"""
import html
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent
SITE = "https://wlswo.me/moo"
STORE = "https://apps.apple.com/app/id6849076683"
MAIL = "moo@wlswo.me"
LANGS = ["en", "ko", "ja", "es"]
NAMES = {"en": "English", "ko": "한국어", "ja": "日本語", "es": "Español"}
PAGES = ["", "support/", "privacy/"]

TEXT = {
    "en": {
        "nav": ("Support", "Privacy"),
        "home_title": "Moo: Powerful Money Mate",
        "home_desc": "Set a daily budget and see how much you'll save by payday and in a year. Your records are stored on your iPhone.",
        "hero": "How much can I spend today?",
        "hero_sub": "Set your daily amount first. Moo shows how much you'll have by payday, in a year, and for the things you want.",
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
        "home_title": "Moo: 하루 예산 가계부",
        "home_desc": "하루 예산을 정하면 월급날까지, 1년 뒤에 얼마가 모이는지 보여주는 가계부. 기록은 내 iPhone에 저장돼요.",
        "hero": "오늘은 얼마까지 써도 될까?",
        "hero_sub": "하루에 쓸 돈을 먼저 정하세요. 월급날까지, 1년 뒤, 갖고 싶은 것까지 얼마가 모이는지 Moo가 보여줘요.",
        "support_title": "지원",
        "support_lead": "Moo는 하루에 쓸 돈을 먼저 정하면 월급날까지, 1년 뒤에 얼마가 모이는지 보여주는 가계부예요.",
        "support_mail": "<a class=\"link\" href=\"mailto:{m}\">{m}</a>로 보내 주세요. 보통 며칠 안에 답장드려요. 앱에서는 마이, 설정, 문의하기에서 보낼 수 있어요.",
        "faq_title": "자주 묻는 질문",
        "faq": [
            ("하루 예산은 어떻게 정해지나요?", "수입에서 고정비와 모을 돈을 빼고, 남은 생활비로 하루에 최대 얼마까지 쓸 수 있는지 계산해요. 홈 카드의 “계산 기준 보기”에서 과정을 모두 볼 수 있어요."),
            ("아낀 돈은 어떻게 되나요?", "내일로 넘기지 않아요. 월급날에 남은 돈을 모아 둔 돈에 더해요."),
            ("무료와 Moo Pro는 무엇이 다른가요?", "무료로 하루 예산, 직접 기록, 기록 달력과 주간 리포트, 고정비와 구독 관리, 목표 1개, 영수증 월 3장을 쓸 수 있어요. Moo Pro는 영수증과 목표 제한이 없고 할부와 카드값, 자동 기록, 미래 자산, 구매 방법 비교, 소비 분석이 열려요. 처음 7일은 무료예요. moo와의 대화는 무료로 조금 써 볼 수 있고, Moo Pro는 말로 기록하기를, Moo AI Pro는 상담과 기억까지 열어요. Moo AI Pro에는 Moo Pro의 기능이 모두 들어 있어요. 요금제마다 한 주에 쓸 수 있는 양이 정해져 있어요."),
            ("구독을 해지하려면?", "마이, 설정, 구독 관리로 가거나 iPhone 설정에서 내 이름, 구독으로 가서 해지해요. 기간이 끝나기 24시간 전까지 해지하면 다음 결제가 되지 않아요."),
            ("구매를 복원하려면?", "마이, 설정, 구매 복원을 눌러 주세요. 구독한 Apple 계정과 같은 계정이어야 해요."),
            ("결제를 자동으로 기록하려면?", "마이, 카드 결제 문자 자동 기록에서 단축어를 연결하는 방법을 따라 해 주세요. 한국 밖에서는 Apple Pay 결제를 기록해요. Moo Pro 기능이에요."),
            ("위젯 숫자가 안 바뀌어요", "앱을 한 번 열어 주세요. 위젯도 바로 바뀌어요."),
            ("새 iPhone으로 옮기려면?", "마이, 설정, 백업 파일 만들기로 파일을 저장하고, 새 iPhone에서 백업에서 복원을 눌러 그 파일을 고르세요. iPhone 전체 백업으로 옮겨도 함께 옮겨져요."),
            ("언어와 돈 단위는요?", "앱은 iPhone의 언어를 따라요. 한국어, 영어, 일본어, 스페인어이고 그 밖의 언어에서는 영어로 나와요. 돈 단위는 마이, 설정, 돈 단위에서 바꿔요."),
            ("데이터는 어디에 있나요?", "이 iPhone 안에 저장돼요. moo와 대화하면 답에 필요한 것만 AI로 보내요. 앱을 지우면 iPhone의 것은 함께 지워져요. 자세한 것은 개인정보 처리방침에 있어요."),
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
        "home_title": "Moo: 1日の予算で貯める家計簿",
        "home_desc": "1日の予算を決めると、給料日まで、1年後にいくら貯まるかがわかる家計簿。記録はiPhoneに保存されます。",
        "hero": "今日はいくらまで使っていい？",
        "hero_sub": "1日に使う金額を先に決めましょう。給料日まで、1年後、欲しいものまでにいくら貯まるかをMooが見せてくれます。",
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
        "home_title": "Moo: presupuesto diario y ahorro",
        "home_desc": "Fija un presupuesto diario y mira cuánto ahorrarás el día de pago y en un año. Tus registros se guardan en tu iPhone.",
        "hero": "¿Cuánto puedo gastar hoy?",
        "hero_sub": "Decide primero cuánto gastar al día. Moo te muestra cuánto tendrás el día de pago, en un año y para lo que quieres comprar.",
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
LANDING = {
    "en": {
        "badge": ("Download on the", "App Store"),
        "free": "Free on iPhone",
        "lang": "Language",
        "chip": ("Extra saved in a year", 1020, "${n}", "en-US"),
        "tour_title": "One daily amount. Moo does the rest.",
        "tour": [
            ("budget", "Pick a daily amount, see your year", "Moo works out how much you'll save"),
            ("spend", "Tap the amount. That's it.", "Today's budget updates right away"),
            ("receipt", "Just snap the receipt", "Moo reads the store, date and total"),
            ("bills", "Know what goes out before payday", "Rent, subscriptions, installments, card bills"),
            ("log", "On budget or over, day by day", "Plus a weekly report"),
            ("goals", "When can I buy what I want?", "Enter a price and see when you can buy it"),
            ("auto", "Log Apple Pay automatically", "Connect a shortcut once"),
        ],
        "mate_title": "A mate, not a spreadsheet",
        "mate_line": "You did great today!",
        "points": [
            ("heart", "Your money mate", "moo cheers when you stay on budget and worries when you overspend."),
            ("lock", "Stored on your iPhone", "No sign-up. Your records stay on your iPhone, and only what's needed is sent when you chat with moo."),
            ("bolt", "Moo Pro", "Unlimited goals and receipt scans, plus auto-logging. Try it free for 7 days."),
        ],
        "end_title": "Start with today's amount",
        "end_sub": "Set it once, and Moo works out the rest.",
        "faq_more": "More answers on the support page",
        "legal": "Apple, the Apple logo and App Store are trademarks of Apple Inc.",
    },
    "ko": {
        "badge": ("App Store에서", "다운로드"),
        "free": "iPhone에서 무료",
        "lang": "언어",
        "chip": ("1년이면 더 모이는 돈", 102, "{n}만 원", "ko-KR"),
        "tour_title": "하루 예산 하나로 시작해요",
        "tour": [
            ("budget", "하루 예산만 정하면 1년 뒤가 보여요", "얼마나 모이는지 바로 계산해요"),
            ("spend", "금액만 누르면 기록 끝", "기록하면 오늘 남은 예산이 바로 바뀌어요"),
            ("receipt", "영수증은 찍기만 하세요", "가게, 날짜, 금액을 알아서 읽어요"),
            ("bills", "월급날까지 나갈 돈을 미리 알아요", "월세, 구독, 할부, 카드값까지"),
            ("log", "지킨 날과 넘긴 날을 달력으로", "한 주를 돌아보는 리포트도 있어요"),
            ("goals", "갖고 싶은 것, 언제 살 수 있을까?", "가격만 넣으면 언제 살 수 있는지 알려줘요"),
            ("auto", "카드 결제 문자로 자동 기록", "단축어를 한 번만 연결하면 돼요"),
        ],
        "mate_title": "가계부 말고, 재정 메이트",
        "mate_line": "오늘도 잘 해냈어요!",
        "points": [
            ("heart", "재정 메이트 moo", "예산을 지키면 칭찬하고, 많이 쓰면 걱정해요."),
            ("lock", "내 iPhone에 저장", "가입 없이 써요. 기록은 iPhone에 저장하고, moo와 대화할 때만 필요한 것을 보내요."),
            ("bolt", "Moo Pro", "목표와 영수증 읽기는 무제한, 자동 기록까지. 7일 동안 무료로 써 보세요."),
        ],
        "end_title": "오늘 쓸 돈부터 정해 보세요",
        "end_sub": "한 번 정하면 나머지는 Moo가 계산해요.",
        "faq_more": "더 궁금한 점은 지원 페이지에 있어요",
        "legal": "Apple, Apple 로고, App Store는 Apple Inc.의 상표예요.",
    },
    "ja": {
        "badge": ("App Storeから", "ダウンロード"),
        "free": "iPhoneで無料",
        "lang": "言語",
        "chip": ("1年で多く貯まるお金", 102000, "¥{n}", "ja-JP"),
        "tour_title": "1日の金額を決めるところから",
        "tour": [
            ("budget", "1日の金額を決めるだけで1年後が見える", "いくら貯まるかすぐに計算"),
            ("spend", "金額を押すだけで記録完了", "記録するとすぐに今日の残りが変わります"),
            ("receipt", "レシートは撮るだけ", "お店、日付、金額を自動で読み取ります"),
            ("bills", "給料日までに出ていくお金が前もってわかる", "家賃、サブスク、分割払い、カードまで"),
            ("log", "守った日とオーバーした日をカレンダーで", "1週間を振り返るレポートも"),
            ("goals", "欲しいものはいつ買える？", "値段を入れるだけで、いつ買えるかわかります"),
            ("auto", "Apple Payの支払いを自動で記録", "ショートカットを一度つなぐだけ"),
        ],
        "mate_title": "家計簿じゃなくて、お金の相棒",
        "mate_line": "今日もよくがんばりました！",
        "points": [
            ("heart", "お金の相棒moo", "予算を守るとほめてくれて、使いすぎると心配します。"),
            ("lock", "iPhoneに保存", "登録なしで使えます。記録はiPhoneに保存し、mooと会話するときだけ必要なものを送ります。"),
            ("bolt", "Moo Pro", "目標とレシート読み取りが無制限、自動記録も。7日間無料で試せます。"),
        ],
        "end_title": "まずは今日使えるお金から",
        "end_sub": "一度決めれば、あとはMooが計算します。",
        "faq_more": "ほかの質問はサポートページへ",
        "legal": "Apple、Appleのロゴ、App StoreはApple Inc.の商標です。",
    },
    "es": {
        "badge": ("Descárgalo en el", "App Store"),
        "free": "Gratis en iPhone",
        "lang": "Idioma",
        "chip": ("Ahorro extra en un año", 1020, "{n} €", "es-ES"),
        "tour_title": "Una cantidad diaria y Moo hace el resto",
        "tour": [
            ("budget", "Elige una cantidad diaria y mira tu año", "Moo calcula cuánto ahorrarás"),
            ("spend", "Toca la cantidad y listo", "Tu presupuesto de hoy se actualiza al instante"),
            ("receipt", "Solo fotografía el recibo", "Moo lee la tienda, la fecha y el total"),
            ("bills", "Lo que sale antes del día de pago", "Vivienda, suscripciones, cuotas y tarjetas"),
            ("log", "Día a día, dentro o fuera del presupuesto", "Y un informe cada semana"),
            ("goals", "¿Cuándo podré comprar lo que quiero?", "Pon el precio y mira cuándo podrás comprarlo"),
            ("auto", "Registra Apple Pay automáticamente", "Conecta un atajo una sola vez"),
        ],
        "mate_title": "Un compañero, no una hoja de cálculo",
        "mate_line": "¡Hoy también lo lograste!",
        "points": [
            ("heart", "Tu compañero de finanzas", "moo te felicita cuando cumples tu presupuesto y se preocupa cuando gastas de más."),
            ("lock", "Guardado en tu iPhone", "Sin registro. Tus datos se guardan en tu iPhone y solo se envía lo necesario cuando hablas con moo."),
            ("bolt", "Moo Pro", "Metas y recibos sin límite, y registro automático. Pruébalo gratis 7 días."),
        ],
        "end_title": "Empieza por lo de hoy",
        "end_sub": "Fíjalo una vez y Moo calcula el resto.",
        "faq_more": "Más respuestas en la página de soporte",
        "legal": "Apple, el logotipo de Apple y App Store son marcas comerciales de Apple Inc.",
    },
}

# 앱 아이콘과 같은 줄 아이콘(Majesticons). 지구본만 같은 굵기로 따로 그렸다.
ICONS = {
    "heart": '<path d="M17 4c-3.2 0-5 2.667-5 4 0-1.333-1.8-4-5-4S3 6.667 3 8c0 7 9 12 9 12s9-5 9-12c0-1.333-.8-4-4-4z"/>',
    "lock": '<path d="M8 10H6a2 2 0 0 0-2 2v7a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-7a2 2 0 0 0-2-2h-2m-8 0V7a4 4 0 0 1 4-4v0a4 4 0 0 1 4 4v3m-8 0h8m-4 4v3"/>',
    "bolt": '<path d="M4 14 14 3v7h6L10 21v-7H4z"/>',
    "chevron": '<path d="m17 10-5 5-5-5"/>',
    "check": '<path d="m5 12.5 4.5 4.5L19 7.5"/>',
    "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.6 2.5 3.8 5.6 3.8 9s-1.2 6.5-3.8 9c-2.6-2.5-3.8-5.6-3.8-9S9.4 5.5 12 3z"/>',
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


def url(lang, page):
    return f"{SITE}/{'' if lang == 'en' else lang + '/'}{page}"


def href(lang, page):
    return f"/moo/{'' if lang == 'en' else lang + '/'}{page}"


def esc(s):
    return html.escape(s, quote=False)


def icon(name, cls="ic"):
    return f'<svg class="{cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[name]}</svg>'


def badge(lang, cls=""):
    small, big = LANDING[lang]["badge"]
    return (f'<a class="store{" " + cls if cls else ""}" href="{STORE}" translate="no">'
            f'<svg class="apple" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="{APPLE}"/></svg>'
            f'<span><small>{esc(small)}</small><strong>{esc(big)}</strong></span></a>')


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


def frame(inner, cls="", depth=False):
    """실제 iPhone처럼: 티타늄 테두리, 검은 베젤, 옆 버튼, 유리 반사, 부드러운 그림자. depth면 옆면 두께도 그린다(기울여 보여줄 때)."""
    side = f'<span class="side">{"<i></i>" * 12}</span>' if depth else ""
    keys = '<b class="key action"></b><b class="key up"></b><b class="key down"></b><b class="key power"></b>'
    return (f'<div class="phone{" " + cls if cls else ""}"><span class="cast"></span>{side}{keys}'
            f'<div class="edge"><div class="body"><div class="screen">{inner}</div><span class="glass"></span></div></div></div>')


def phone(lang, shot, cls="", lazy=True, extra="", depth=False):
    img = (f'<img src="/moo/assets/screens/{lang}/{shot}.webp" alt="" width="960" height="2086"'
           f'{" loading=\"lazy\"" if lazy else ""} decoding="async">')
    return frame(img + extra, cls, depth)


def clip(lang, shot, on=False):
    """기능이 움직이는 영상(앱을 시뮬레이터에서 녹화한 것, 앱 레포 design/site/record.sh). 보일 때만 받는다."""
    src = f"/moo/assets/video/{lang}/{shot}"
    return (f'<video muted playsinline loop preload="none" poster="{src}.webp" data-shot="{shot}"'
            f'{" class=\"on\"" if on else ""} aria-hidden="true"><source src="{src}.mp4" type="video/mp4"></video>')


def layout(lang, page, title, desc, body):
    t = TEXT[lang]
    alternates = "\n".join(f'  <link rel="alternate" hreflang="{l}" href="{url(l, page)}">' for l in LANGS)
    choices = "\n".join(
        f'          <li><a href="{href(l, page)}" lang="{l}" hreflang="{l}"{" aria-current=\"true\"" if l == lang else ""}>{NAMES[l]}{icon("check") if l == lang else ""}</a></li>'
        for l in LANGS)
    app_meta = '\n  <meta name="apple-itunes-app" content="app-id=6849076683">' if page == "" else ""
    # 소개 페이지는 처음 들어올 때 한 번(탭을 닫기 전까지) 앱 스플래시처럼 로고를 그린다.
    intro_check = (';try{if(!sessionStorage.getItem("moo-intro")&&!matchMedia("(prefers-reduced-motion: reduce)").matches)'
                   'document.documentElement.classList.add("intro-on")}catch(e){}') if page == "" else ""
    year = "2026"
    return f"""<!doctype html>
<html lang="{lang}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{esc(title)}</title>
  <meta name="description" content="{html.escape(desc)}">
  <meta name="theme-color" content="#2b2d31">
  <link rel="canonical" href="{url(lang, page)}">
{alternates}
  <link rel="alternate" hreflang="x-default" href="{url('en', page)}">
  <link rel="icon" href="/moo/assets/favicon.png">
  <link rel="apple-touch-icon" href="/moo/assets/icon.png">
  <meta property="og:title" content="{html.escape(title)}">
  <meta property="og:description" content="{html.escape(desc)}">
  <meta property="og:image" content="{SITE}/assets/icon.png">{app_meta}
  <link rel="preload" href="/moo/assets/JetBrainsMono-Variable.ttf" as="font" type="font/ttf" crossorigin>
  <link rel="stylesheet" href="/moo/assets/site.css">
  <script>document.documentElement.classList.add("js"){intro_check}</script>
  <script src="/moo/assets/site.js" defer></script>
</head>
<body>
  <header class="top">
    <a class="brand" href="{href(lang, '')}" translate="no"><img src="/moo/assets/icon.png" alt="" width="30" height="30">Moo</a>
    <nav class="links"><a href="{href(lang, 'support/')}">{esc(t['nav'][0])}</a><a href="{href(lang, 'privacy/')}">{esc(t['nav'][1])}</a></nav>
    <details class="lang">
      <summary aria-label="{esc(LANDING[lang]['lang'])}">{icon("globe")}<span>{NAMES[lang]}</span>{icon("chevron", "ic chev")}</summary>
      <div class="menu" translate="no">
        <ul>
{choices}
        </ul>
      </div>
    </details>
  </header>
{body}
  <footer class="foot">
    <div class="foot-in">
      <a class="brand" href="{href(lang, '')}" translate="no"><img src="/moo/assets/icon.png" alt="" width="24" height="24">Moo</a>
      <nav><a href="{href(lang, 'support/')}">{esc(t['nav'][0])}</a><a href="{href(lang, 'privacy/')}">{esc(t['nav'][1])}</a><a href="mailto:{MAIL}">{MAIL}</a></nav>
    </div>
    <p class="fine">&copy; {year} Moo. {esc(LANDING[lang]['legal'])}</p>
  </footer>
</body>
</html>
"""


def home(lang):
    t, h = TEXT[lang], LANDING[lang]
    label, value, fmt, locale = h["chip"]
    chip = (f'<div class="chip" data-count="{value}" data-format="{html.escape(fmt)}" data-locale="{locale}">'
            f'<span>{esc(label)}</span><b>{esc(fmt.replace("{n}", format(value, ",") if locale != "es-ES" else str(value)))}</b></div>')
    steps = "\n".join(
        f'        <li class="step" data-shot="{shot}">\n'
        f'          <span class="num">{i:02d}</span>\n'
        f'          <h3>{esc(title)}</h3>\n'
        f'          <p>{esc(sub)}</p>\n'
        f'          {frame(clip(lang, shot), "inline")}<span class="play" aria-hidden="true"><i></i></span>\n'
        f'        </li>'
        for i, (shot, title, sub) in enumerate(h["tour"], 1))
    first = h["tour"][0][0]
    stack = "".join(clip(lang, shot, shot == first) for shot, _, _ in h["tour"])
    points = "\n".join(
        f'          <li class="reveal"{" data-shades" if name == "bolt" else ""} tabindex="0" style="--d:{i * 80}ms">{icon(name)}<div><h3>{esc(a)}</h3><p>{esc(b)}</p></div></li>'
        for i, (name, a, b) in enumerate(h["points"]))
    body = f"""  <div class="intro" aria-hidden="true"><canvas></canvas></div>
  <section class="hero">
    <svg class="trend" viewBox="0 0 1200 320" preserveAspectRatio="none" aria-hidden="true"><path pathLength="1" d="M0 290 L80 276 L150 284 L230 250 L300 262 L380 222 L450 236 L530 190 L600 204 L680 158 L750 170 L830 128 L900 140 L980 96 L1050 104 L1120 60 L1200 48"/></svg>
    <div class="hero-in">
      <div class="hero-text">
        <p class="eyebrow reveal">{esc(t['home_title'])}</p>
        <h1 class="reveal" style="--d:80ms">{esc(t['hero'])}</h1>
        <p class="sub reveal" style="--d:160ms">{esc(t['hero_sub'])}</p>
        <div class="get reveal" style="--d:240ms">{badge(lang)}<span class="free">{esc(h['free'])}</span></div>
      </div>
      <div class="hero-phone reveal" style="--d:200ms">
        <div class="float"><div class="tilt">{phone(lang, "home", "three", lazy=False, depth=True)}</div></div>
        {chip}
      </div>
    </div>
  </section>
  <section class="tour">
    <h2 class="reveal">{esc(h['tour_title'])}</h2>
    <div class="tour-in">
      <ol class="steps">
{steps}
      </ol>
      <div class="dots"></div>
      <div class="tour-phone" aria-hidden="true"><div class="hold">{frame(stack)}<span class="play"><i></i></span></div></div>
    </div>
  </section>
  <section class="mate">
    <div class="mate-in">
      <div class="moo-box reveal">
        <p class="bubble">{esc(h['mate_line'])}</p>
        {moo()}
      </div>
      <div>
        <h2 class="reveal">{esc(h['mate_title'])}</h2>
        <ul class="points">
{points}
        </ul>
      </div>
    </div>
  </section>
  <section class="end">
    <h2 class="reveal">{esc(h['end_title'])}</h2>
    <p class="reveal" style="--d:80ms">{esc(h['end_sub'])}</p>
    <div class="reveal" style="--d:160ms">{badge(lang)}</div>
  </section>
{faq(lang)}"""
    return layout(lang, "", t["home_title"], t["home_desc"], body)


# 소개 페이지 맨 끝의 자주 묻는 질문: 지원 페이지의 질문 중 처음 오는 사람이 궁금해할 것만.
FAQ_PICK = (0, 1, 2, 5, 9, 3, 7)


def faq(lang):
    t = TEXT[lang]
    items = [t["faq"][i] for i in FAQ_PICK]
    rows = "\n".join(
        f'        <details class="reveal" style="--d:{i * 50}ms"><summary><span>{esc(q)}</span><i class="pm" aria-hidden="true"></i></summary>'
        f'<div class="a"><p>{esc(a)}</p></div></details>'
        for i, (q, a) in enumerate(items))
    data = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}
    ld = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    return f"""  <section class="faq" id="faq">
    <div class="faq-in">
      <h2 class="reveal">{esc(t['faq_title'])}</h2>
      <div class="qa">
{rows}
      </div>
      <p class="more reveal"><a class="link" href="{href(lang, 'support/')}">{esc(LANDING[lang]['faq_more'])}</a></p>
    </div>
    <script type="application/ld+json">{ld}</script>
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


def support(lang):
    t = TEXT[lang]
    extra = f'\n    <p>{t["support_mail"].format(m=MAIL)}</p>\n    <h2>{esc(t["faq_title"])}</h2>'
    body = doc(lang, t["support_title"], t["support_lead"], t["faq"], extra)
    return layout(lang, "support/", f'{t["support_title"]}, Moo', t["support_lead"], body)


def privacy(lang):
    t = TEXT[lang]
    body = doc(lang, t["privacy_title"], t["privacy_lead"], t["privacy"], updated=t["updated"])
    body = body.replace("  </main>", f'    <h2>{esc(t["contact"])}</h2>\n    <p><a class="link" href="mailto:{MAIL}">{MAIL}</a></p>\n  </main>')
    return layout(lang, "privacy/", f'{t["privacy_title"]}, Moo', t["privacy_lead"], body)


def main():
    for lang in LANGS:
        base = ROOT if lang == "en" else ROOT / lang
        for page, make in zip(PAGES, (home, support, privacy)):
            folder = base / page
            folder.mkdir(parents=True, exist_ok=True)
            text = make(lang)
            assert "·" not in text, (lang, page)
            (folder / "index.html").write_text(text)
    urls = "\n".join(f"  <url><loc>{url(l, p)}</loc></url>" for l in LANGS for p in PAGES)
    (ROOT / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}\n</urlset>\n')
    print(json.dumps({l: [url(l, p) for p in PAGES] for l in LANGS}, ensure_ascii=False, indent=1))


main()
