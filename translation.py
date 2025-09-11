from settings import *

translations = {
    'uzbek': {
        'welcome': "👋Salom! Men BUSA botiman. Qanday yordam bera olaman?",
        'choose_language': "Iltimos, tilni tanlang.🌍",
        'projects_button': "BUSA loyihalari",
        'register_button': "Tadbirga ro'yxatdan o'tish",
        'news_button': "Yangiliklar va voqealar",
        'about_us': "Biz haqimizda",
        'contacts_button': "Aloqalar va ijtimoiy tarmoqlar",
        'partners' : "Hamkorlarimiz",
        'back' : "orqaga",
        'Listed below are the projects:' : "Quyida loyihalar keltirilgan.",
        'news_header': "Yaqinlashayotgan tadbirlar",
        'No upcoming events at this time' : "Hozirda rejalashtirilgan tadbirlar yo'q.",
        'Please select a valid language' : "Iltimos, amal qiladigan tilni tanlang.",
        'main_menu': "Asosiy menyu",
            
    },
    'russian': {
        'welcome': "👋Добро пожаловать! Я бот BUSA. Чем могу помочь?",
        'choose_language': "Пожалуйста, выберите язык.🌍",
        'projects_button': "Проекты BUSA",
        'register_button': "Зарегистрироваться на ивент",
        'news_button': "Новости и события",
        'about_us': "Про нас",
        'contacts_button': "Контакты и соцсети",
        'partners' : "Наши партнеры",
        'back' : "Назад",
        "Listed below are the projects:":"Ниже представлены проекты.",
        'news_header': "Ближайшие мероприятия",
        'No upcoming events at this time' : "В настоящее время предстоящих событий нет.",
        'Please select a valid language' : "Пожалуйста, выберите действительный язык.",  
        'main_menu': "Главное меню",
    },
    'english': {
        'welcome': "👋Welcome! I am the BUSA bot. How can I help you?",
        'choose_language': "Please choose a language. 🌍",
        'projects_button': "BUSA Projects",
        'register_button': "Register for an Event",
        'news_button': "News and Events",
        'about_us': "About us",
        'contacts_button': "Contacts and Social Media",
        'back' : "orqaga",
        'partners' : "Partners",
        "Listed below are the projects:":"Listed below are the projects.",
        'news_header': "Upcoming Events",
        'No upcoming events at this time' : "No upcoming events at this time.",
        'Please select a valid language' : "Please select a valid language",
        'main_menu': "Main Menu",
    },
    'korean': {
        'welcome': "👋안녕하세요! 저는 BUSA 봇입니다. 어떻게 도와드릴까요?",
        'choose_language': "언어를 선택하세요.🌍",
        'projects_button': "BUSA 프로젝트",
        'register_button': "이벤트 등록",
        'news_button': "뉴스 및 이벤트",
        'about_us': " 우리에 대하여",
        'contacts_button': "연락처 및 소셜 미디어",
        'partners' : "파트너들",
        'back' : "뒤로",
        "Listed below are the projects:":"아래에 프로젝트가 나열되어 있습니다.",
        'news_header': "다가오는 이벤트",
        'No upcoming events at this time' : "현재 예정된 이벤트가 없습니다.",
        'Please select a valid language' : "유효한 언어를 선택해 주세요.",
        'main_menu': "메인 메뉴",
    },
}

"""
BUSA Woman (сообщество женщин и девушек )
BUSA Zakovat
BUSA Sports
BUSA book club (thebookmarkclub)
BUSA Speaking club
BUSATrip
WeAreUzbeks social project
Hanlingo.
"""



projects = {
    'uzbek': {
    "BUSA Woman 👩‍👩‍👧‍👧": {
        "description": "Ayollarning ijtimoiy va kasbiy rivojlanishini qo‘llab-quvvatlovchi loyiha. Motivatsion uchrashuvlar va mahorat darslari orqali ayollar o‘z imkoniyatlarini kengaytirishadi va hamjamiyatda faol ishtirok etadilar.",
        "link": f"{main_telegram_channel_link}"
    },
    "BUSA Zakovat 🧠": {
        "description": "Zakovat o‘yinlari orqali jamoa a’zolarining bilim darajasini oshirish va jamoaviy muloqotni kuchaytirish maqsad qilingan. Loyiha ishtirokchilarga qiziqarli savollar va musobaqalar orqali o‘z salohiyatlarini sinab ko‘rish imkonini beradi.",
        "link": f"{main_telegram_channel_link}"
    },
    "BUSA Sports ⚽️": {
        "description": "Sportga qiziqqanlar uchun sog‘lom turmush tarzini rag‘batlantirishga qaratilgan loyiha. Musobaqalar va jamoaviy sport o‘yinlari orqali ishtirokchilar do‘stlik va raqobat muhitida birlashadilar.",
        "link": f"{main_telegram_channel_link}"
    },
    "BUSA Book club 📚": {
        "description": "Kitobxonlar uchun ma’rifat va muloqot maydoni bo‘lib, unda ishtirokchilar asarlarni tahlil qilib, turli mavzularni muhokama qiladilar. Bu loyiha orqali fikr almashish va tanqidiy fikrlash ko‘nikmalari rivojlantiriladi.",
        "link": f"{bookclub_telegram_channel_link}"
    },
    "BUSA Speaking club 🗣️": {
        "description": "BUSA Speaking Club — bu ingliz tilida erkin va ishonchli muloqot qilishni istovchilar uchun yaratilgan loyiha. Klubda ishtirokchilar turli mavzularda suhbatlashadilar, nutq ko‘nikmalarini rivojlantiradilar. Do‘stona muhit, interaktiv mashg‘ulotlar va foydali muloqotlar orqali ishtirokchilar o‘z fikrini bemalol ifoda etishni o‘rganadilar.",
        "link": f"{speaking_telegram_channel_link}"
    },
    "BUSA Trip 🌍": {
        "description": "BUSA Trip – bu tabiat bag‘rida o‘zaro muloqot, dam olish va ma’naviy o‘sish uchun yaratilgan loyiha. Ishtirokchilar Koreyaning go‘zal maskanlariga sayohat qilib, o‘zaro tanishadilar, tafakkur qiladilar va turli faoliyatlar orqali yangi taassurotlar orttiradilar. Loyiha orqali jamoaviylik, sog‘lom hordiq va yangi bilimlarga ega bo‘lish imkoniyati yaratiladi.",
        "link": f"{main_telegram_channel_link}"
    },
    "BUSA Business Club":{
        "description" : "Biznesga oid ko‘nikmalarni rivojlantirish va kelajak tadbirkorlari uchun platforma yaratishga qaratilgan loyiha. Mashg‘ulotlar, mahorat darslari va biznes tahlillari orqali ishtirokchilarning kasbiy salohiyati oshiriladi.",
        "link": f"{main_telegram_channel_link}"
    },
    "WeAreUzbeks 🕌": {
        "description": "O‘zbekiston madaniyatini kreativ usulda targ‘ib qiluvchi loyiha. Turli millat vakillari bilan intervyular, tez aytishlar va savol-javoblar orqali xalqimiz tarixi, tili va urf-odatlari haqida ijobiy taassurot qoldiradi. Loyiha milliy g‘urur va madaniyatga qiziqishni oshirishga xizmat qiladi.",
        "link": f"{main_telegram_channel_link}"
    },
    "Hanlingo 📖": {
        "description": "Hanlingo –Hanlingo — koreys tilini o‘rganishda qiynalayotgan o‘zbek talabalar uchun koreys tili kurslari. Loyiha orqali ishtirokchilar muloqot ko‘nikmalarini rivojlantirib, koreys tilida erkin so‘zlashishga qadam qo‘yadilar.",
        "link": f"{hanlingo_telegram_channel_link}"
    }
    
},


    'russian' : {
        "BUSA Woman 👩‍👩‍👧‍👧": {
            "description": "Проект, поддерживающий социальное и профессиональное развитие женщин. Через мотивационные встречи и мастер-классы женщины расширяют свои возможности и активно участвуют в сообществе.",
            "link": f"{main_telegram_channel_link}"
        },
        "BUSA Zakovat 🧠": {
            "description": "Проект, направленный на повышение уровня знаний членов команды через игры Заковат и укрепление командного общения. Участники проекта могут проверить свои способности через интересные вопросы и соревнования.",
            "link": f"{main_telegram_channel_link}"
        },
        "BUSA Sports ⚽️": {
            "description": "Проект, направленный на продвижение здорового образа жизни для любителей спорта. Участники объединяются в дружеской и соревновательной атмосфере через соревнования и командные игры.",
            "link": f"{main_telegram_channel_link}"
        },
        "BUSA Book club 📚": {
            "description": "Место для просвещения и общения для любителей книг, где участники анализируют произведения и обсуждают различные темы. Проект развивает навыки обмена мнениями и критического мышления.",
            "link": f"{bookclub_telegram_channel_link}"
        },
        "BUSA Speaking club 🗣️": {
            "description": "Russian: BUSA Speaking Club — это проект для тех, кто хочет свободно и уверенно общаться на английском языке. Участники обсуждают различные темы, развивают навыки речи. Дружеская атмосфера, интерактивные занятия и полезные общения помогают участникам свободно выражать свои мысли.",
            "link": f"{speaking_telegram_channel_link}"
        },
        "BUSA Trip 🌍": {
            "description": "BUSA Trip — это проект, созданный для общения, отдыха и духовного роста на лоне природы. Участники посещают красивые места Кореи, знакомятся друг с другом, размышляют и получают новые впечатления через различные мероприятия. Проект создает возможность для командной работы, здорового отдыха и приобретения новых знаний.",
            "link": f"{main_telegram_channel_link}"
        },
        "BUSA Business Club":{
        "description" : "Проект, направленный на развитие бизнес-навыков и создание платформы для будущих предпринимателей. Участники повышают свою профессиональную квалификацию через занятия, мастер-классы и бизнес-анализы.",
        "link": f"{main_telegram_channel_link}"
        },
        "WeAreUzbeks 🕌": {
            "description": "Проект, креативно продвигающий культуру Узбекистана. Интервью, скороговорки и вопросы-ответы с представителями различных национальностей создают положительное впечатление о нашей истории, языке и традициях. Проект способствует повышению национальной гордости и интереса к культуре.",
            "link": f"{main_telegram_channel_link}"
        },
        "Hanlingo 📖": {
            "description": "Hanlingo — это курсы корейского языка для узбекских студентов, испытывающих трудности в изучении корейского. Проект помогает участникам развивать навыки общения и уверенно говорить на корейском языке.",
            "link": f"{hanlingo_telegram_channel_link}"
        }
    },


    'english': {
        'BUSA Woman 👩‍👩‍👧‍👧': {
            'description': 'A project supporting the social and professional development of women. Through motivational meetings and workshops, women expand their opportunities and actively participate in the community.',
            'link': f"{main_telegram_channel_link}"
        },
        'BUSA Zakovat 🧠': {
            'description': 'A project aimed at increasing the knowledge level of team members through Zakovat games and enhancing team communication. Participants can test their potential through interesting questions and competitions.',
            'link': f"{main_telegram_channel_link}"
        },
        'BUSA Sports ⚽️': {
            'description': 'A project aimed at promoting a healthy lifestyle for sports enthusiasts. Participants unite in a friendly and competitive atmosphere through competitions and team games.',
            'link': f"{main_telegram_channel_link}"
        },
        'BUSA Book club 📚': {
            'description': 'A place for enlightenment and communication for book lovers, where participants analyze works and discuss various topics. This project develops skills in exchanging opinions and critical thinking.',
            'link': f"{bookclub_telegram_channel_link}"
        },
        'BUSA Speaking club 🗣️': {
            'description': 'BUSA Speaking Club is a project for those who want to communicate freely and confidently in English. Participants discuss various topics and develop their speaking skills. A friendly atmosphere, interactive sessions, and useful conversations help participants express their thoughts freely.',
            'link': f"{speaking_telegram_channel_link}"
        },
        'BUSA Trip 🌍': {
            'description': 'BUSA Trip is a project designed for communication, relaxation, and spiritual growth in nature. Participants visit beautiful places in Korea, get to know each other, reflect, and gain new experiences through various activities. The project creates opportunities for teamwork, healthy leisure, and acquiring new knowledge.',
            'link': f"{main_telegram_channel_link}"
        },
        "BUSA Business Club":{
        "description" : "A project aimed at developing business skills and creating a platform for future entrepreneurs. Participants enhance their professional qualifications through workshops, master classes, and business analyses.",
        "link": f"{main_telegram_channel_link}"
        },
        'WeAreUzbeks 🕌': {
            'description': 'A project creatively promoting the culture of Uzbekistan. Interviews, tongue twisters, and Q&A sessions with representatives of various nationalities leave a positive impression of our history, language, and traditions. The project enhances national pride and interest in culture.',
            'link': f"{main_telegram_channel_link}"
        },
        'Hanlingo 📖': {
            'description': 'Hanlingo is a course for Uzbek students struggling to learn Korean. The project helps participants develop communication skills and confidently speak in Korean.',
            'link': f"{hanlingo_telegram_channel_link}"
        }
    },


    'korean' : {
    "BUSA Woman 👩‍👩‍👧‍👧": {
        "description": "여성의 사회적 및 직업적 발전을 지원하는 프로젝트입니다. 동기 부여 회의와 워크숍을 통해 여성들은 자신의 기회를 확장하고 커뮤니티에 적극적으로 참여합니다.",
        "link": f"{main_telegram_channel_link}"
    },
    "BUSA Zakovat 🧠": {
        "description": "Zakovat 게임을 통해 팀원들의 지식 수준을 높이고 팀 소통을 강화하는 프로젝트입니다. 참가자들은 흥미로운 질문과 경쟁을 통해 자신의 잠재력을 시험해 볼 수 있습니다.",
        "link": f"{main_telegram_channel_link}"
    },
    "BUSA Sports ⚽️": {
        "description": "스포츠 애호가를 위한 건강한 라이프스타일을 촉진하는 프로젝트입니다. 참가자들은 경쟁과 팀 게임을 통해 친근하고 경쟁적인 분위기에서 단합합니다.",
        "link": f"{main_telegram_channel_link}"
    },
    "BUSA Book club 📚": {
        "description": "독서 애호가를 위한 계몽과 소통의 공간으로, 참가자들은 작품을 분석하고 다양한 주제에 대해 토론합니다. 이 프로젝트는 의견 교환 및 비판적 사고 능력을 발전시킵니다.",
        "link": f"{bookclub_telegram_channel_link}"
    },
    "BUSA Speaking club 🗣️": {
        "description": "BUSA Speaking Club은 영어로 자유롭고 자신감 있게 소통하고자 하는 사람들을 위한 프로젝트입니다. 참가자들은 다양한 주제에 대해 토론하며 말하기 능력을 개발합니다. 친근한 분위기와 인터랙티브한 활동을 통해 참가자들은 자신의 생각을 자유롭게 표현하는 법을 배웁니다.",
        "link": f"{speaking_telegram_channel_link}"
    },
    "BUSA Trip 🌍": {
        "description": "BUSA Trip은 자연 속에서 소통하고 휴식하며 정신적으로 성장하기 위해 만들어진 프로젝트입니다. 참가자들은 한국의 아름다운 장소를 방문하며 서로를 알아가고, 사색하고, 다양한 활동을 통해 새로운 경험을 얻습니다. 이 프로젝트는 팀워크, 건강한 여가 및 새로운 지식을 습득할 기회를 제공합니다.",
        "link": f"{main_telegram_channel_link}"
    },
    "BUSA Business Club":{
        "description" : "비즈니스 기술 개발과 미래 기업가를 위한 플랫폼을 만드는 것을 목표로 하는 프로젝트입니다. 참가자들은 교육, 워크숍 및 비즈니스 분석을 통해 전문 자격을 향상시킵니다.",
        "link": f"{main_telegram_channel_link}"
        },
    "WeAreUzbeks 🕌": {
        "description": "우즈베키스탄 문화를 창의적으로 홍보하는 프로젝트입니다. 다양한 민족의 대표들과의 인터뷰, 혀 꼬부라기 및 Q&A 세션은 우리 역사, 언어 및 전통에 대한 긍정적인 인상을 남깁니다. 이 프로젝트는 국가적 자부심과 문화에 대한 관심을 높이는 데 기여합니다.",
        "link": f"{main_telegram_channel_link}"
    },
    "Hanlingo 📖": {
        "description": "Hanlingo는 한국어 학습에 어려움을 겪고 있는 우즈베크 학생들을 위한 한국어 과정입니다. 이 프로젝트는 참가자들이 소통 능력을 개발하고 한국어로 자신 있게 말할 수 있도록 돕습니다.",
        "link": f"{hanlingo_telegram_channel_link}"
    },
},

}

about = {
    'uzbek': {
        'info': "BUSA (Busan O‘zbek Talabalari Assotsiatsiyasi) 🇺🇿 — Koreyada tahsil olayotgan o‘zbek talabalarining ijtimoiy 🤝, madaniy 🎎 va intellektual 📚 rivojlanishini qo‘llab-quvvatlovchi hamjamiyatdir. \nUshbu assotsiatsiya 2022-yil avgust oyida tashkil etilgan bo‘lib, asosiy maqsadi — talabalar Koreyaga tezroq moslashishi, o‘zaro aloqalarni mustahkamlashi 💞 va turli sohalarda rivojlanishiga ko‘maklashishdir 🌱. \nBUSA o‘z a’zolari uchun madaniy tadbirlar 🎭, sport musobaqalari ⚽, intellektual o‘yinlar 🧠, biznes 📊 va til kurslari 🗣️ kabi loyihalarni tashkil etadi. \nBu loyihalar orqali talabalar o‘z salohiyatlarini ro‘yobga chiqarish 🌟, yangi do‘stlar orttirish 👥 va Koreyadagi hayotga tezroq moslashish imkoniga ega bo‘ladilar. \nAgar siz ham Koreyada tahsil olayotgan o‘zbek talabasi bo‘lsangiz, BUSA — imkoniyatlaringizni kengaytirish va yangi tajribalar orttirish uchun ayni muddao bo‘lgan hamjamiyatdir! 🌍💫",
    },
    'russian': {
        'info': "BUSA (Ассоциация узбекских студентов Пусана) 🇺🇿 — это дружное сообщество, поддерживающее социальное 🤝, культурное 🎎 и интеллектуальное 📚 развитие узбекских студентов, обучающихся в Южной Корее. \nОснованная в августе 2022 года, ассоциация стремится облегчить процесс адаптации студентов к жизни в Корее 🇰🇷, укрепить дружеские связи 💞 и содействовать их развитию в разных сферах 🌱. \nBUSA организует увлекательные проекты: культурные мероприятия 🎭, спортивные соревнования ⚽, интеллектуальные игры 🧠, деловые семинары 💼 и языковые курсы 🗣️. \nБлагодаря этим мероприятиям студенты могут раскрыть свой потенциал 🌟, найти новых друзей 👥 и быстрее адаптироваться к жизни в Корее. \nЕсли вы узбекский студент в Корее, BUSA — это именно то сообщество, которое поможет вам расширить горизонты и получить яркий, ценный опыт! 🌍💫",
    },
    'english': {
        'info': "BUSA (Busan Uzbek Students Association) 🇺🇿 is a vibrant community that supports the social 🤝, cultural 🎎, and intellectual 📚 development of Uzbek students studying in Korea. \nFounded in August 2022, BUSA’s main mission is to help Uzbek students adapt smoothly to life in Korea 🇰🇷, build lasting friendships 💞, and grow in diverse fields 🌱. \nWe organize exciting projects such as cultural events 🎭, sports competitions ⚽, intellectual games 🧠, business seminars 💼, and language courses 🗣️. \nThrough these activities, students can unlock their potential 🌟, make new friends 👥, and enjoy a faster and richer adaptation to Korean life. \nIf you're an Uzbek student in Korea, BUSA is your perfect community to expand your opportunities and create unforgettable experiences! 🌍💫",
    },
    'korean': {
        'info': "물론이죠! 아래는 더 매끄럽고 매력적인 스타일로 이모지도 추가한 멋진 리라이팅입니다: \n\n\n 🇺🇿✨ **BUSA (부산우즈베키스탄학생회)** \n **BUSA**는 한국에서 유학 중인 우즈베키스탄 학생들의 **사회적 🤝, 문화적 🎎, 지적 📚 성장**을 응원하는 따뜻한 커뮤니티입니다. \n 2022년 8월에 설립된 이 협회는, 낯선 한국 땅에서 학생들이 더 빠르게 적응하고, 서로의 유대감을 다지며, 다양한 분야에서 꿈을 키워나갈 수 있도록 지원합니다. 🌱 \n\nBUSA는 다음과 같은 다양한 활동들을 통해 회원들의 성장을 돕고 있습니다: \n\n 🎭 **문화 행사** – 전통과 현대가 어우러진 흥미로운 프로그램  \n ⚽ **스포츠 대회** – 함께 뛰고 웃으며 건강과 팀워크까지! \n 🧠 **지적 게임** – 두뇌를 자극하는 창의적 챌린지  \n 💼 **비즈니스 강좌** – 미래를 위한 실전 지식  \n 🗣️ **언어 수업** – 소통의 벽을 넘는 힘! \n 이러한 활동을 통해 학생들은 **자신의 가능성을 발견하고 🌟**,  \n **소중한 인연을 만들며 💞**,  \n **한국 생활에 보다 빠르게 적응할 수 있는 💡 기회를 얻게 됩니다.** \n\n --- \n\n 한국에서 유학 중인 우즈베키스탄 학생이라면, \n **BUSA는 당신의 가능성을 넓혀주는 최고의 커뮤니티가 되어줄 거예요! 🌍💫** \n ---\n 필요하다면 이 텍스트를 홍보용 이미지나 웹사이트 소개 글로도 변환해드릴 수 있어요! 😄",
    },
}


contacts = {
    'uzbek': {
        'info'                   : "🇺🇿 BUSA — Busan O’zbek Talabalar Assotsiatsiyasi\nBusandagi o’zbek talabalarni birlashtirish va qo’llab-quvvatlash hamjamiyati 🤝 \n",
        'group'                  : f"📣 Muhokama uchun:\n  {telegram_group_link} \n",
        'ijtimoiy tarmoqlarimiz' : "📱Ijtimoiy tarmoqlarimiz:",
        'instagram'              : "🔗 Instagram: instagram.com/busa_uzb",
        'telegram'               : "📢 Telegram kanali: t.me/busa_uzb",
        'youtube'                : "▶️ YouTube: youtube.com/@busa_uzb",
        'partners'               : "🤝 Hamkorlarimiz: \nRT Holdings | Barakabook | Nahlshop | Book Store",
        'manager'                : f"Menejerga bog'lanish uchun: {manager_contacts}",
        'hr_men'                 : f"Erkak HR bilan bog'lanish uchun: {hr_men}",
        'hr_women'               : f"Ayol HR bilan bog'lanish uchun: {hr_women}"
    },
    'russian': {
        'info'                   : "🇺🇿 BUSA — Ассоциация узбекских студентов в Пусане\nСообщество для объединения и поддержки узбекских студентов в Пусане 🤝 \n",
        'group'                  : f"📣 Для обсуждения:\n {telegram_group_link} \n",
        'ijtimoiy tarmoqlarimiz' : "📱Наши социальные сети:",
        'instagram'              : "🔗 Instagram: instagram.com/busa_uzb",
        'telegram'               : "📢 Telegram канал: t.me/busa_uzb",
        'youtube'                : "▶️ YouTube: youtube.com/@busa_uzb",
        'partners'               : "🤝 Наши партнеры: \nRT Holdings | Barakabook | Nahlshop | Book Store",
        'manager'                : f"Для связи с менеджером: {manager_contacts}",
        'hr_men'                 : f"Чтобы связаться с HR-менеджером: {hr_men}",
        'hr_women'               : f"Чтобы связаться с женским отделом кадров: {hr_women}"
    },
    'english': {
        'info'                   : "🇺🇿 BUSA — Busan Uzbek Students Association\nA community to unite and support Uzbek students in Busan 🤝 \n",
        'group'                  : f"📣 For Discussion:\n {telegram_group_link} \n",
        'ijtimoiy tarmoqlarimiz' : "📱Our Social Networks:",
        'instagram'              : "🔗 Instagram: instagram.com/busa_uzb",
        'telegram'               : "📢 Telegram channel: t.me/busa_uzb",
        'youtube'                : "▶️ YouTube: youtube.com/@busa_uzb",
        'partners'               : "🤝 Our Partners: \nRT Holdings | Barakabook | Nahlshop | Book Store",
        'manager'                : f"To contact the manager: {manager_contacts}",
        'hr_men'                 : f"To contact the male HR: {hr_men}",
        'hr_women'               : f"To contact the female HR: {hr_women}"
    },
    'korean': {
        'info'                   : "🇺🇿 BUSA — 부산 우즈벡 학생 협회\n부산의 우즈벡 학생들을 통합하고 지원하는 커뮤니티 🤝 \n",
        'group'                  : f"📣 토론을 위해:\n  {telegram_group_link} \n",
        'ijtimoiy tarmoqlarimiz' : "📱우리의 소셜 네트워크:",
        'instagram'              : "🔗 Instagram: instagram.com/busa_uzb",
        'telegram'               : "📢 텔레그램 채널: t.me/busa_uzb",
        'youtube'                : "▶️ YouTube: youtube.com/@busa_uzb",
        'partners'               : "🤝 우리의 파트너: \nRT Holdings | Barakabook | Nahlshop | Book Store",
        'manager'                : f"관리자에게 연락하려면: {manager_contacts}",
        'hr_men'                 : f"남성 HR에 연락하려면: {hr_men}",
        'hr_women'               : f"여성 HR에 연락하려면: {hr_women}"
    }
}


partners = {
    'uzbek': {
        'name': "RT Holdings | Barakabook | Nahlshop | Book Store",
        'info': "Some info about partners",
        'contacts': "contacts of parnters if needed",
    },
    'russian': {
        'name': "RT Holdings | Barakabook | Nahlshop | Book Store",
        'info': "Some info about partners",
        'contacts': "contacts of parnters if needed",
    },
    'english': {
        'name': "RT Holdings | Barakabook | Nahlshop | Book Store",
        'info': "Some info about partners",
        'contacts': "contacts of parnters if needed",
    },
    'korean': {
        'name': "RT Holdings | Barakabook | Nahlshop | Book Store",
        'info': "Some info about partners",
        'contacts': "contacts of parnters if needed",
    },
}

registration = {
    'uzbek': {
        'text1' : "Ro'yxatdan o'tish uchun hech qanday tadbirlar mavjud emas.",
        'text2' : "Roʻyxatdan oʻtish uchun tadbirni tanlang:",
        'text3' : "Iltimos, ismingizni kiriting:",
        'text4' : "Iltimos, telefon raqamingizni kiriting:"
    },
    'russian': {
        'text1' : "Нет мероприятий, доступных для регистрации.",
        'text2' : "Выберите мероприятие для регистрации:",
        'text3' : "Пожалуйста, введите Ваше имя:",
        'text4' : "Пожалуйста, введите ваш номер телефона:"
    },
    'english': {
        'text1' : "No events available for registration.",
        'text2' : "Please select an event to register:",
        'text3' : "Please enter your name:",
        'text4' : "Please enter your phone number:"
    },
    'korean': {
        'text1' : "등록 가능한 이벤트가 없습니다.",
        'text2' : "등록할 이벤트를 선택하세요:",
        'text3' : "이름을 입력하세요:",
        'text4' : "전화번호를 입력하세요:"
    }
}