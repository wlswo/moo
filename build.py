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
        "store": "View on the App Store",
        "home_title": "Moo: Powerful Money Mate",
        "home_desc": "Set a daily budget and see how much you'll save by payday and in a year. Everything stays on your iPhone.",
        "hero": "How much can I spend today?",
        "hero_sub": "Set your daily amount first. Moo shows how much you'll have by payday, in a year, and for the things you want.",
        "features": [
            ("Daily budget", "The most you can spend each day, worked out from your income, bills and savings."),
            ("Log in seconds", "Tap in an amount or snap a receipt. Receipts are read on your iPhone."),
            ("Bills", "Rent, subscriptions, installments and card bills, in the order they're due."),
            ("Goals", "See when you can buy what you want, and how much sooner if you spend a little less."),
            ("Your money mate", "moo cheers when you stay on budget and worries when you overspend."),
            ("Only on your iPhone", "No sign-up, no server. Your records never leave your iPhone."),
        ],
        "support_title": "Support",
        "support_lead": "Moo is a budget app: set your daily amount first and see how much you'll have by payday and in a year.",
        "support_mail": "Email <a class=\"link\" href=\"mailto:{m}\">{m}</a>. We usually reply within a few days. In the app: Me, Settings, Contact us.",
        "faq_title": "FAQ",
        "faq": [
            ("How is my daily budget worked out?", "Moo takes your income, subtracts your bills and what you want to save, and works out the most you can spend each day. Tap “See how it's calculated” on the Home card to see every step."),
            ("What happens to money I don't spend?", "It isn't carried over to tomorrow. On payday, what's left is added to your savings."),
            ("What's the difference between free and Moo Pro?", "Free includes the daily budget, manual logging, the calendar and weekly report, bills and subscriptions, 1 goal and 3 receipts a month. Moo Pro removes the receipt and goal limits and adds installments and card bills, auto-logging, future savings, buying options, spending insights and AI questions. The first 7 days are free."),
            ("How do I cancel my subscription?", "Go to Me, Settings, Manage subscription, or open iPhone Settings, tap your name, then Subscriptions. Cancel at least 24 hours before the period ends to avoid the next charge."),
            ("How do I restore a purchase?", "Go to Me, Settings, Restore purchases. Use the same Apple Account you subscribed with."),
            ("How do I log payments automatically?", "Go to Me, Auto-log Apple Pay, and follow the steps to connect a shortcut. In Korea, card payment texts can be logged too. This is a Moo Pro feature."),
            ("The widget isn't updating", "Open the app once. The widget updates right away."),
            ("How do I move to a new iPhone?", "Go to Me, Settings, Create backup file and save it. On the new iPhone, tap Restore from backup and pick that file. A full iPhone backup moves Moo's data too."),
            ("Languages and currency", "Moo follows your iPhone's language: English, Korean, Japanese or Spanish, and English for other languages. Change the currency in Me, Settings, Currency."),
            ("Where is my data?", "Only on this iPhone. Deleting the app deletes it too. See the privacy policy for details."),
        ],
        "privacy_title": "Privacy Policy",
        "updated": "Last updated: December 20, 2026",
        "privacy_lead": "Moo doesn't collect any personal information. Nothing is stored on a server, shared with others or sold.",
        "privacy": [
            ("Everything stays on your iPhone", "The name, age, job, spending habits, income, bills, goals, spending and receipt photos you enter are stored only on this iPhone. There's no account, server, analytics or advertising, and the developer can't see your data."),
            ("Camera and receipts", "The camera is used only to photograph receipts. Receipt text is read on your iPhone, and photos are kept only inside the app."),
            ("Auto-log", "Card payment texts or Apple Pay payments reach Moo only when a shortcut you set up passes them to the app. Only the amount, store name and card name are read, on your iPhone."),
            ("Widget", "A few numbers for the widget, such as what's left for today, are kept in a shared app space on the same iPhone."),
            ("AI questions", "Moo turns what you choose into text and copies it. Moo never sends it to an AI service. The text leaves out your name, age, job and card issuer, and hides hospital and pharmacy names. Once you paste it into another app, that app's privacy policy applies."),
            ("Backups", "Backup files and CSV exports are made only when you create them, and you choose where they're saved. If iPhone backup (iCloud or a computer) is on, Moo's data is included in that backup."),
            ("Notifications", "Reminders are scheduled on your iPhone. Moo doesn't use a push notification server."),
            ("Payments", "Moo Pro is sold by Apple through the App Store. Moo only checks whether your subscription is active and can't see your payment details."),
            ("Email", "We receive email only when you send it, and use it only to reply. It's kept only as long as needed to answer, and deleted whenever you ask at the address below."),
            ("Deleting your data", "Go to Me, Settings, Delete all, or delete the app, to erase all data."),
            ("Changes", "If this policy changes, the new version will be posted on this page with a new date."),
        ],
        "contact": "Contact",
        "home": "Home",
    },
    "ko": {
        "nav": ("지원", "개인정보 처리방침"),
        "store": "App Store에서 보기",
        "home_title": "Moo: 하루 예산 가계부",
        "home_desc": "하루 예산을 정하면 월급날까지, 1년 뒤에 얼마가 모이는지 보여주는 가계부. 모든 기록은 내 iPhone에만 있어요.",
        "hero": "오늘은 얼마까지 써도 될까?",
        "hero_sub": "하루에 쓸 돈을 먼저 정하세요. 월급날까지, 1년 뒤, 갖고 싶은 것까지 얼마가 모이는지 Moo가 보여줘요.",
        "features": [
            ("하루 예산", "수입, 고정비, 모을 돈으로 하루에 최대 얼마까지 쓸 수 있는지 알려줘요."),
            ("쓴 돈 기록", "금액을 누르거나 영수증을 찍으면 끝이에요. 영수증은 iPhone 안에서 읽어요."),
            ("고정비", "월세, 구독, 할부, 카드값을 나가는 날짜순으로 보여줘요."),
            ("목표", "갖고 싶은 것을 언제 살 수 있는지, 조금 덜 쓰면 얼마나 앞당겨지는지 보여줘요."),
            ("재정 메이트 moo", "예산을 지키면 칭찬하고, 많이 쓰면 걱정해요."),
            ("내 iPhone에만", "가입도 서버도 없어요. 기록은 iPhone 밖으로 나가지 않아요."),
        ],
        "support_title": "지원",
        "support_lead": "Moo는 하루에 쓸 돈을 먼저 정하면 월급날까지, 1년 뒤에 얼마가 모이는지 보여주는 가계부예요.",
        "support_mail": "<a class=\"link\" href=\"mailto:{m}\">{m}</a>로 보내 주세요. 보통 며칠 안에 답장드려요. 앱에서는 마이, 설정, 문의하기에서 보낼 수 있어요.",
        "faq_title": "자주 묻는 질문",
        "faq": [
            ("하루 예산은 어떻게 정해지나요?", "수입에서 고정비와 모을 돈을 빼고, 남은 생활비로 하루에 최대 얼마까지 쓸 수 있는지 계산해요. 홈 카드의 “계산 기준 보기”에서 과정을 모두 볼 수 있어요."),
            ("아낀 돈은 어떻게 되나요?", "내일로 넘기지 않아요. 월급날에 남은 돈을 모아 둔 돈에 더해요."),
            ("무료와 Moo Pro는 무엇이 다른가요?", "무료로 하루 예산, 직접 기록, 기록 달력과 주간 리포트, 고정비와 구독 관리, 목표 1개, 영수증 월 3장을 쓸 수 있어요. Moo Pro는 영수증과 목표 제한이 없고 할부와 카드값, 자동 기록, 미래 자산, 구매 방법 비교, 소비 분석, AI 질문 만들기가 열려요. 처음 7일은 무료예요."),
            ("구독을 해지하려면?", "마이, 설정, 구독 관리로 가거나 iPhone 설정에서 내 이름, 구독으로 가서 해지해요. 기간이 끝나기 24시간 전까지 해지하면 다음 결제가 되지 않아요."),
            ("구매를 복원하려면?", "마이, 설정, 구매 복원을 눌러 주세요. 구독한 Apple 계정과 같은 계정이어야 해요."),
            ("결제를 자동으로 기록하려면?", "마이, 카드 결제 문자 자동 기록에서 단축어를 연결하는 방법을 따라 해 주세요. 한국 밖에서는 Apple Pay 결제를 기록해요. Moo Pro 기능이에요."),
            ("위젯 숫자가 안 바뀌어요", "앱을 한 번 열어 주세요. 위젯도 바로 바뀌어요."),
            ("새 iPhone으로 옮기려면?", "마이, 설정, 백업 파일 만들기로 파일을 저장하고, 새 iPhone에서 백업에서 복원을 눌러 그 파일을 고르세요. iPhone 전체 백업으로 옮겨도 함께 옮겨져요."),
            ("언어와 돈 단위는요?", "앱은 iPhone의 언어를 따라요. 한국어, 영어, 일본어, 스페인어이고 그 밖의 언어에서는 영어로 나와요. 돈 단위는 마이, 설정, 돈 단위에서 바꿔요."),
            ("데이터는 어디에 있나요?", "이 iPhone 안에만 있어요. 앱을 지우면 함께 지워져요. 자세한 것은 개인정보 처리방침에 있어요."),
        ],
        "privacy_title": "개인정보 처리방침",
        "updated": "최종 수정일: 2026년 12월 20일",
        "privacy_lead": "Moo는 어떤 개인정보도 수집하거나, 서버에 저장하거나, 제3자와 공유하거나 판매하지 않습니다.",
        "privacy": [
            ("모든 데이터는 iPhone 안에만 있습니다", "사용자가 넣은 이름, 나이, 직업, 소비 습관, 수입, 고정비, 목표, 쓴 돈, 영수증 사진은 이 iPhone 안에만 저장됩니다. 계정, 서버, 분석 도구, 광고가 없으며 개발자는 이 데이터를 볼 수 없습니다."),
            ("카메라와 영수증", "카메라는 영수증을 찍을 때만 씁니다. 영수증의 글자는 iPhone 안에서 읽으며, 사진은 앱 안에만 저장됩니다."),
            ("자동 기록", "카드 결제 문자나 Apple Pay 결제는 사용자가 직접 만든 단축어가 앱에 넘겨줄 때만 받습니다. 금액, 가게 이름, 카드 이름만 iPhone 안에서 읽습니다."),
            ("위젯", "위젯에 보여 줄 숫자 몇 개(오늘 남은 돈 등)만 같은 iPhone 안의 앱 공용 공간에 둡니다."),
            ("AI 질문 만들기", "사용자가 고른 내용을 글로 만들어 복사할 뿐, Moo가 AI 서비스로 보내지 않습니다. 이 글에는 이름, 나이, 직업, 카드사 이름을 넣지 않고 병원과 약국 이름은 가립니다. 사용자가 다른 앱에 붙여 넣은 뒤에는 그 앱의 개인정보 처리방침이 적용됩니다."),
            ("백업", "백업 파일과 CSV는 사용자가 직접 만들 때만 만들어지고, 저장할 곳도 사용자가 고릅니다. iPhone 백업(iCloud 또는 컴퓨터)을 켜 두었다면 Moo의 데이터도 그 백업에 포함됩니다."),
            ("알림", "알림은 iPhone 안에서 예약합니다. 푸시 알림 서버는 쓰지 않습니다."),
            ("결제", "Moo Pro 구독은 App Store를 통해 Apple이 판매합니다. Moo는 구독이 활성화되어 있는지만 확인하며, 결제 정보는 볼 수 없습니다."),
            ("이메일 문의", "사용자가 직접 보낸 경우에만 받으며 답변에만 씁니다. 답변에 필요한 동안만 보관하고, 아래 주소로 요청하면 언제든 삭제합니다."),
            ("데이터 삭제", "마이, 설정, 모두 지우기를 누르거나 앱을 삭제하면 모든 데이터가 지워집니다."),
            ("방침이 바뀔 때", "이 방침을 바꾸면 이 페이지에 올리고 최종 수정일을 고칩니다."),
        ],
        "contact": "문의",
        "home": "소개",
    },
    "ja": {
        "nav": ("サポート", "プライバシーポリシー"),
        "store": "App Storeで見る",
        "home_title": "Moo: 1日の予算で貯める家計簿",
        "home_desc": "1日の予算を決めると、給料日まで、1年後にいくら貯まるかがわかる家計簿。記録はすべてiPhoneの中だけ。",
        "hero": "今日はいくらまで使っていい？",
        "hero_sub": "1日に使う金額を先に決めましょう。給料日まで、1年後、欲しいものまでにいくら貯まるかをMooが見せてくれます。",
        "features": [
            ("1日の予算", "収入、固定費、貯めたい金額から、1日に最大いくらまで使えるかがわかります。"),
            ("かんたん記録", "金額を入力するか、レシートを撮るだけ。レシートはiPhoneの中で読み取ります。"),
            ("固定費", "家賃、サブスク、分割払い、カードの引き落としを日付順に表示します。"),
            ("目標", "欲しいものがいつ買えるか、少し節約するとどれだけ早まるかがわかります。"),
            ("お金の相棒moo", "予算を守るとほめてくれて、使いすぎると心配します。"),
            ("iPhoneの中だけ", "登録もサーバーもありません。記録がiPhoneの外に出ることはありません。"),
        ],
        "support_title": "サポート",
        "support_lead": "Mooは、1日に使う金額を先に決めると、給料日までと1年後にいくら貯まるかがわかる家計簿アプリです。",
        "support_mail": "<a class=\"link\" href=\"mailto:{m}\">{m}</a> までお送りください。通常、数日以内にお返事します。アプリでは、マイ、設定、お問い合わせから送れます。",
        "faq_title": "よくある質問",
        "faq": [
            ("1日の予算はどうやって決まりますか？", "収入から固定費と貯めたい金額を引き、残りの生活費で1日に最大いくらまで使えるかを計算します。ホームのカードの「計算の基準を見る」で、計算の流れをすべて確認できます。"),
            ("使わなかったお金はどうなりますか？", "翌日には繰り越しません。給料日に、残ったお金を貯金に加えます。"),
            ("無料版とMoo Proの違いは？", "無料で、1日の予算、手入力の記録、カレンダーと週間レポート、固定費とサブスクの管理、目標1つ、レシート月3枚が使えます。Moo Proでは、レシートと目標の制限がなくなり、分割払いとカードの引き落とし、自動記録、将来の資産、買い方の比較、支出の分析、AIへの質問づくりが使えます。最初の7日間は無料です。"),
            ("サブスクリプションを解約するには？", "マイ、設定、サブスクリプションを管理、またはiPhoneの設定で自分の名前、サブスクリプションから解約できます。期間が終わる24時間前までに解約すると、次の請求はありません。"),
            ("購入を復元するには？", "マイ、設定、購入を復元を押してください。購入したときと同じAppleアカウントが必要です。"),
            ("支払いを自動で記録するには？", "マイ、Apple Payの支払いを自動記録で、ショートカットをつなぐ手順に従ってください。Moo Proの機能です。"),
            ("ウィジェットの数字が変わりません", "アプリを一度開いてください。ウィジェットもすぐに更新されます。"),
            ("新しいiPhoneに移すには？", "マイ、設定、バックアップファイルを作成でファイルを保存し、新しいiPhoneでバックアップから復元を押してそのファイルを選んでください。iPhone全体のバックアップで移しても、データは一緒に移ります。"),
            ("言語とお金の単位は？", "アプリはiPhoneの言語に合わせます。日本語、英語、韓国語、スペイン語に対応し、それ以外の言語では英語で表示されます。お金の単位は、マイ、設定、お金の単位で変えられます。"),
            ("データはどこにありますか？", "このiPhoneの中だけにあります。アプリを削除すると一緒に消えます。詳しくはプライバシーポリシーをご覧ください。"),
        ],
        "privacy_title": "プライバシーポリシー",
        "updated": "最終更新日：2026年12月20日",
        "privacy_lead": "Mooは個人情報を収集したり、サーバーに保存したり、第三者と共有したり販売したりすることは一切ありません。",
        "privacy": [
            ("データはすべてiPhoneの中だけに", "入力した名前、年齢、職業、お金の使い方、収入、固定費、目標、支出、レシートの写真は、このiPhoneの中だけに保存されます。アカウント、サーバー、分析ツール、広告はなく、開発者がデータを見ることはできません。"),
            ("カメラとレシート", "カメラはレシートを撮るときだけ使います。レシートの文字はiPhoneの中で読み取り、写真はアプリの中だけに保存されます。"),
            ("自動記録", "カードの支払いメッセージやApple Payの支払いは、ユーザーが作成したショートカットがアプリに渡したときだけ受け取ります。金額、お店の名前、カードの名前だけをiPhoneの中で読み取ります。"),
            ("ウィジェット", "ウィジェットに表示するいくつかの数字（今日の残りなど）だけを、同じiPhoneの中のアプリ共有領域に置きます。"),
            ("AIへの質問づくり", "選んだ内容を文章にしてコピーするだけで、MooがAIサービスに送ることはありません。文章には名前、年齢、職業、カード会社の名前を含めず、病院と薬局の名前は伏せます。ほかのアプリに貼り付けた後は、そのアプリのプライバシーポリシーが適用されます。"),
            ("バックアップ", "バックアップファイルとCSVは、ユーザーが作成したときだけ作られ、保存先もユーザーが選びます。iPhoneのバックアップ（iCloudまたはコンピュータ）をオンにしている場合、Mooのデータもそのバックアップに含まれます。"),
            ("通知", "通知はiPhoneの中で予約します。プッシュ通知のサーバーは使いません。"),
            ("お支払い", "Moo ProはApp Storeを通じてAppleが販売します。Mooはサブスクリプションが有効かどうかだけを確認し、支払い情報を見ることはできません。"),
            ("メールでのお問い合わせ", "ユーザーが送った場合にのみ受け取り、返信のためだけに使います。返信に必要な間だけ保管し、下記のアドレスにご依頼いただければいつでも削除します。"),
            ("データの削除", "マイ、設定、すべて削除を押すか、アプリを削除すると、すべてのデータが消去されます。"),
            ("変更について", "この方針を変更する場合は、このページに掲載し、最終更新日を改めます。"),
        ],
        "contact": "お問い合わせ",
        "home": "紹介",
    },
    "es": {
        "nav": ("Soporte", "Privacidad"),
        "store": "Ver en App Store",
        "home_title": "Moo: presupuesto diario y ahorro",
        "home_desc": "Fija un presupuesto diario y mira cuánto ahorrarás el día de pago y en un año. Todo se queda en tu iPhone.",
        "hero": "¿Cuánto puedo gastar hoy?",
        "hero_sub": "Decide primero cuánto gastar al día. Moo te muestra cuánto tendrás el día de pago, en un año y para lo que quieres comprar.",
        "features": [
            ("Presupuesto diario", "Lo máximo que puedes gastar cada día, según tus ingresos, gastos fijos y ahorro."),
            ("Registra en segundos", "Escribe la cantidad o toma una foto del recibo. Los recibos se leen en tu iPhone."),
            ("Gastos fijos", "Vivienda, suscripciones, cuotas y tarjetas, en el orden en que se pagan."),
            ("Metas", "Mira cuándo podrás comprar lo que quieres y cuánto antes si gastas un poco menos."),
            ("Tu compañero de finanzas", "moo te felicita cuando cumples tu presupuesto y se preocupa cuando gastas de más."),
            ("Solo en tu iPhone", "Sin registro ni servidores. Tus datos nunca salen de tu iPhone."),
        ],
        "support_title": "Soporte",
        "support_lead": "Moo es una app de presupuesto: decide primero cuánto gastar al día y mira cuánto tendrás el día de pago y en un año.",
        "support_mail": "Escribe a <a class=\"link\" href=\"mailto:{m}\">{m}</a>. Solemos responder en unos días. En la app: Yo, Ajustes, Contactar.",
        "faq_title": "Preguntas frecuentes",
        "faq": [
            ("¿Cómo se calcula mi presupuesto diario?", "Moo toma tus ingresos, resta tus gastos fijos y lo que quieres ahorrar, y calcula lo máximo que puedes gastar cada día. Toca “Ver base del cálculo” en la tarjeta de Inicio para ver cada paso."),
            ("¿Qué pasa con el dinero que no gasto?", "No pasa al día siguiente. El día de pago, lo que quede se suma a tus ahorros."),
            ("¿Qué diferencia hay entre la versión gratis y Moo Pro?", "Gratis tienes el presupuesto diario, el registro manual, el calendario y el informe semanal, los gastos fijos y suscripciones, 1 meta y 3 recibos al mes. Moo Pro quita los límites de recibos y metas, y añade cuotas y tarjetas, registro automático, ahorros futuros, comparación de formas de compra, análisis de gastos y preguntas para la AI. Los primeros 7 días son gratis."),
            ("¿Cómo cancelo mi suscripción?", "Ve a Yo, Ajustes, Gestionar suscripción, o abre los Ajustes del iPhone, toca tu nombre y luego Suscripciones. Cancela al menos 24 horas antes de que termine el periodo para evitar el siguiente cobro."),
            ("¿Cómo restauro una compra?", "Ve a Yo, Ajustes, Restaurar compras. Usa la misma cuenta de Apple con la que te suscribiste."),
            ("¿Cómo registro pagos automáticamente?", "Ve a Yo, Registro automático de Apple Pay, y sigue los pasos para conectar un atajo. Es una función de Moo Pro."),
            ("El widget no se actualiza", "Abre la app una vez. El widget se actualiza enseguida."),
            ("¿Cómo paso a un iPhone nuevo?", "Ve a Yo, Ajustes, Crear copia de seguridad y guarda el archivo. En el iPhone nuevo, toca Restaurar copia y elige ese archivo. Una copia de seguridad completa del iPhone también traslada los datos de Moo."),
            ("Idiomas y moneda", "Moo usa el idioma de tu iPhone: español, inglés, coreano o japonés, e inglés para otros idiomas. Cambia la moneda en Yo, Ajustes, Moneda."),
            ("¿Dónde están mis datos?", "Solo en este iPhone. Si borras la app, se borran también. Consulta la política de privacidad para más detalles."),
        ],
        "privacy_title": "Política de privacidad",
        "updated": "Última actualización: 20 de diciembre de 2026",
        "privacy_lead": "Moo no recopila ningún dato personal. Nada se guarda en servidores, se comparte con terceros ni se vende.",
        "privacy": [
            ("Todo se queda en tu iPhone", "El nombre, la edad, el trabajo, los hábitos de gasto, los ingresos, los gastos fijos, las metas, los gastos y las fotos de recibos que escribes se guardan solo en este iPhone. No hay cuentas, servidores, herramientas de análisis ni publicidad, y el desarrollador no puede ver tus datos."),
            ("Cámara y recibos", "La cámara solo se usa para fotografiar recibos. El texto de los recibos se lee en tu iPhone y las fotos se guardan solo dentro de la app."),
            ("Registro automático", "Los mensajes de pago con tarjeta o los pagos con Apple Pay solo llegan a Moo cuando un atajo que tú creaste los pasa a la app. Solo se leen la cantidad, el nombre de la tienda y el de la tarjeta, en tu iPhone."),
            ("Widget", "Unos pocos números para el widget, como lo que te queda hoy, se guardan en un espacio compartido de la app en el mismo iPhone."),
            ("Preguntas para la AI", "Moo convierte lo que eliges en texto y lo copia. Moo nunca lo envía a un servicio de AI. El texto no incluye tu nombre, edad, trabajo ni el emisor de tu tarjeta, y oculta los nombres de hospitales y farmacias. Cuando lo pegas en otra app, se aplica la política de privacidad de esa app."),
            ("Copias de seguridad", "Las copias de seguridad y los archivos CSV solo se crean cuando tú los haces, y tú eliges dónde guardarlos. Si la copia de seguridad del iPhone (en iCloud o en tu Mac o PC) está activada, los datos de Moo se incluyen en ella."),
            ("Notificaciones", "Los recordatorios se programan en tu iPhone. Moo no usa servidores de notificaciones push."),
            ("Pagos", "Apple vende Moo Pro a través de App Store. Moo solo comprueba si tu suscripción está activa y no puede ver tus datos de pago."),
            ("Correo electrónico", "Solo recibimos los correos que tú envías y los usamos solo para responder. Los guardamos solo el tiempo necesario para responder y los borramos cuando lo pidas en la dirección de abajo."),
            ("Borrar tus datos", "Ve a Yo, Ajustes, Borrar todo, o elimina la app, para borrar todos los datos."),
            ("Cambios", "Si esta política cambia, publicaremos la nueva versión en esta página con una nueva fecha."),
        ],
        "contact": "Contacto",
        "home": "Inicio",
    },
}


def url(lang, page):
    return f"{SITE}/{'' if lang == 'en' else lang + '/'}{page}"


def href(lang, page):
    return f"/moo/{'' if lang == 'en' else lang + '/'}{page}"


def esc(s):
    return html.escape(s, quote=False)


def layout(lang, page, title, desc, body):
    t = TEXT[lang]
    alternates = "\n".join(f'  <link rel="alternate" hreflang="{l}" href="{url(l, page)}">' for l in LANGS)
    switch = " ".join(
        f'<a href="{href(l, page)}"{" aria-current=\"true\"" if l == lang else ""} lang="{l}">{NAMES[l]}</a>' for l in LANGS)
    app_meta = '\n  <meta name="apple-itunes-app" content="app-id=6849076683">' if page == "" else ""
    return f"""<!doctype html>
<html lang="{lang}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{esc(title)}</title>
  <meta name="description" content="{html.escape(desc)}">
  <link rel="canonical" href="{url(lang, page)}">
{alternates}
  <link rel="alternate" hreflang="x-default" href="{url('en', page)}">
  <link rel="icon" href="/moo/assets/favicon.png">
  <link rel="apple-touch-icon" href="/moo/assets/icon.png">
  <meta property="og:title" content="{html.escape(title)}">
  <meta property="og:description" content="{html.escape(desc)}">
  <meta property="og:image" content="{SITE}/assets/icon.png">{app_meta}
  <link rel="stylesheet" href="/moo/assets/site.css">
</head>
<body>
  <header class="top">
    <a class="brand" href="{href(lang, '')}"><img src="/moo/assets/icon.png" alt="" width="32" height="32">Moo</a>
    <nav><a href="{href(lang, 'support/')}">{esc(t['nav'][0])}</a><a href="{href(lang, 'privacy/')}">{esc(t['nav'][1])}</a></nav>
  </header>
{body}
  <footer class="foot">
    <p class="langs">{switch}</p>
    <p><a class="link" href="mailto:{MAIL}">{MAIL}</a></p>
  </footer>
</body>
</html>
"""


def home(lang):
    t = TEXT[lang]
    tiles = "\n".join(f'      <li><h3>{esc(a)}</h3><p>{esc(b)}</p></li>' for a, b in t["features"])
    body = f"""  <section class="hero">
    <img class="icon" src="/moo/assets/icon.png" alt="Moo" width="112" height="112">
    <h1>{esc(t['hero'])}</h1>
    <p>{esc(t['hero_sub'])}</p>
    <a class="button" href="{STORE}">{esc(t['store'])}</a>
  </section>
  <main class="page">
    <ul class="tiles">
{tiles}
    </ul>
  </main>"""
    return layout(lang, "", t["home_title"], t["home_desc"], body)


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
