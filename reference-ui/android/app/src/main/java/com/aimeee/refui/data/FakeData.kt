package com.aimeee.refui.data

data class MetaInfo(
    val isFakeData: Boolean,
    val noticeZh: String,
    val todayLabel: String,
    val monthLabel: String
)

data class RolesItem(
    val id: String,
    val labelZh: String,
    val labelEn: String,
    val homeRoute: String,
    val defaultLang: String,
    val isFamilyMode: Boolean
)

data class TabsItem(
    val key: String,
    val labelZh: String,
    val labelEn: String,
    val route: String,
    val iconSymbol: String
)

data class ModulesItem(
    val labelZh: String,
    val labelEn: String,
    val labelKey: String,
    val route: String,
    val icon: String,
    val page: Int
)

data class UserItem(
    val name: String,
    val learnerTagZh: String,
    val tier: String
)

data class ChildrenItem(
    val id: String,
    val name: String,
    val ageLabel: String,
    val gender: String,
    val dobLabel: String,
    val stageLabel: String,
    val isHousehold: Boolean,
    val tint: String
)

data class HelperItem(
    val name: String,
    val initial: String,
    val restDayLabel: String,
    val statusLabel: String,
    val startWeekdayLabel: String,
    val endWeekdayLabel: String,
    val startDateLabel: String,
    val endDateLabel: String,
    val reason: String
)

data class AdvisorsItem(
    val id: String,
    val nameZh: String,
    val nameEn: String,
    val roleZh: String,
    val roleEn: String,
    val tint: String
)

data class MembershipplansItem(
    val tier: String,
    val tierLabel: String,
    val billing: String,
    val priceHkd: Int,
    val monthlyEquivHkd: Int,
    val originalPriceHkd: Int,
    val hasBonusGiftStrip: Boolean,
    val dailyAiQuotaLabel: String
)

data class CoursesItem(
    val id: String,
    val title: String,
    val orgName: String,
    val priceHkd: Int,
    val lessonCount: Int,
    val perLessonHkd: Int,
    val district: String,
    val category: String,
    val scheduleText: String,
    val tag: String
)

data class ActivitiesItem(
    val id: String,
    val title: String,
    val dateRangeLabel: String,
    val location: String,
    val district: String,
    val category: String,
    val ageLabel: String,
    val priceHkd: Int,
    val isRegisterable: Boolean,
    val deadlineLabel: String,
    val orgName: String
)

data class MatchesItem(
    val id: String,
    val title: String,
    val datesLabel: String,
    val location: String,
    val category: String,
    val isOpen: Boolean,
    val priceHkd: Int,
    val orgName: String,
    val ageLabel: String
)

data class EnrolloptionsItem(
    val id: String,
    val label: String,
    val unitPriceHkd: Int
)

data class OrdersItem(
    val id: String,
    val title: String,
    val amountHkd: Int,
    val voucherState: String,
    val dateLabel: String,
    val venue: String,
    val qty: Int,
    val codeLast4: String
)

data class CertificatesItem(
    val id: String,
    val title: String,
    val tierLabel: String,
    val dateLabel: String,
    val claimState: String
)

data class WishesItem(
    val id: String,
    val kind: String,
    val title: String,
    val detail: String,
    val status: String,
    val votes: Int,
    val eta: String,
    val isThisMonth: Boolean
)

data class SiseventsItem(
    val id: String,
    val weekOffset: Int,
    val weekday: Int,
    val start: String,
    val end: String,
    val title: String,
    val subtitle: String,
    val tone: String
)

data class BabylogsItem(
    val id: String,
    val childId: String,
    val kind: String,
    val dayOffset: Int,
    val timeLabel: String,
    val summary: String,
    val byLabel: String
)

data class CalendareventsItem(
    val id: String,
    val day: Int,
    val title: String,
    val timeLabel: String,
    val kind: String,
    val location: String
)

data class StarwalletItem(
    val balance: Int,
    val balanceNullDemo: Boolean
)

data class StarledgerItem(
    val title: String,
    val delta: Int,
    val dateLabel: String
)

data class StarproductsItem(
    val id: String,
    val title: String,
    val costStars: Int,
    val stockStatus: String,
    val tag: String
)

data class RewardbalancesItem(
    val childId: String,
    val stars: Int
)

data class RewardtasksItem(
    val id: String,
    val childId: String,
    val title: String,
    val stars: Int,
    val done: Boolean
)

data class RewardgiftsItem(
    val id: String,
    val title: String,
    val costStars: Int
)

data class BankentriesItem(
    val id: String,
    val childId: String,
    val kind: String,
    val amountHkd: Int,
    val note: String,
    val dateLabel: String,
    val confirmed: Boolean
)

data class SchoolsItem(
    val id: String,
    val name: String,
    val stage: String,
    val district: String,
    val band: String,
    val address: String
)

data class DocumentsItem(
    val id: String,
    val title: String,
    val category: String,
    val updatedLabel: String
)

data class TaskStepItem(
    val heading: String,
    val body: String
)

data class TaskDayItem(
    val day: Int,
    val title: String,
    val durationLabel: String,
    val script: String,
    val needLabel: String,
    val steps: List<TaskStepItem>,
    val reactions: List<String>,
    val responses: List<String>,
    val refusal: String? = null
)

data class TaskPackItem(
    val id: String,
    val title: String,
    val ageLabel: String,
    val outcomesHeading: String? = null,
    val totalDays: Int,
    val days: List<TaskDayItem>
)

object FakeData {
    val meta = MetaInfo(isFakeData = true, noticeZh = "全部為本地示範假資料（不連接任何伺服器）", todayLabel = "2027年1月1日（星期五）", monthLabel = "2027年1月")
    val roles: List<RolesItem> = listOf(
        RolesItem(id = "parent", labelZh = "家長模式", labelEn = "Parent", homeRoute = "/proto/home", defaultLang = "zh-HK", isFamilyMode = true),
        RolesItem(id = "helper", labelZh = "姐姐模式", labelEn = "Helper", homeRoute = "/proto/helper", defaultLang = "en", isFamilyMode = false),
        RolesItem(id = "nanny", labelZh = "陪月模式", labelEn = "Confinement nanny", homeRoute = "/proto/nanny", defaultLang = "zh-HK", isFamilyMode = false),
        RolesItem(id = "grandparent", labelZh = "長輩模式", labelEn = "Grandparent", homeRoute = "/proto/grandparent", defaultLang = "zh-HK", isFamilyMode = false),
        RolesItem(id = "driver", labelZh = "司機模式", labelEn = "Driver", homeRoute = "/proto/driver", defaultLang = "zh-HK", isFamilyMode = false),
        RolesItem(id = "staff", labelZh = "門市核銷模式", labelEn = "Door staff", homeRoute = "/proto/staff", defaultLang = "zh-HK", isFamilyMode = false)
    )
    val tabs: List<TabsItem> = listOf(
        TabsItem(key = "home", labelZh = "首頁", labelEn = "Home", route = "/proto/home", iconSymbol = "home"),
        TabsItem(key = "discover", labelZh = "發現", labelEn = "Discover", route = "/proto/courses", iconSymbol = "compass"),
        TabsItem(key = "eee", labelZh = "", labelEn = "", route = "/proto/chat/pick", iconSymbol = "eee"),
        TabsItem(key = "task", labelZh = "任務", labelEn = "Tasks", route = "/proto/tasks", iconSymbol = "box"),
        TabsItem(key = "me", labelZh = "我的", labelEn = "Me", route = "/proto/me", iconSymbol = "smile")
    )
    val modules: List<ModulesItem> = listOf(
        ModulesItem(labelZh = "機構", labelEn = "Institutions", labelKey = "home.modules.institutions", route = "/proto/courses?tab=org", icon = "icon_org", page = 1),
        ModulesItem(labelZh = "課程", labelEn = "Courses", labelKey = "home.modules.courses", route = "/proto/courses", icon = "icon_course", page = 1),
        ModulesItem(labelZh = "活動", labelEn = "Activities", labelKey = "home.modules.activities", route = "/proto/play/activities", icon = "icon_event", page = 1),
        ModulesItem(labelZh = "育兒", labelEn = "Parenting", labelKey = "home.modules.parenting", route = "/proto/parenting", icon = "icon_parenting", page = 1),
        ModulesItem(labelZh = "姐姐日程", labelEn = "Helper schedule", labelKey = "home.modules.helperSchedule", route = "/proto/calendar/helper", icon = "icon_helper_schedule", page = 1),
        ModulesItem(labelZh = "比賽", labelEn = "Competitions", labelKey = "home.modules.competitions", route = "/proto/matches", icon = "icon_contest", page = 1),
        ModulesItem(labelZh = "專家", labelEn = "Experts", labelKey = "home.modules.experts", route = "/proto/expert-directory", icon = "icon_expert", page = 1),
        ModulesItem(labelZh = "學校", labelEn = "Schools", labelKey = "home.modules.schools", route = "/proto/schools", icon = "icon_school", page = 1),
        ModulesItem(labelZh = "測試", labelEn = "Tests", labelKey = "home.modules.tests", route = "/proto/test", icon = "icon_test", page = 1),
        ModulesItem(labelZh = "專家教學", labelEn = "Expert lessons", labelKey = "home.modules.expertLessons", route = "/proto/experts", icon = "icon_video", page = 1),
        ModulesItem(labelZh = "僱傭", labelEn = "Hiring", labelKey = "home.modules.employment", route = "/proto/employment", icon = "icon_employment", page = 2),
        ModulesItem(labelZh = "旅遊", labelEn = "Travel", labelKey = "home.modules.travel", route = "/proto/travel", icon = "icon_travel", page = 2),
        ModulesItem(labelZh = "工具", labelEn = "Tools", labelKey = "home.modules.tools", route = "/proto/ai-tools", icon = "icon_tools", page = 2),
        ModulesItem(labelZh = "升學", labelEn = "Admissions", labelKey = "home.modules.admissions", route = "/proto/admissions", icon = "icon_admissions", page = 2),
        ModulesItem(labelZh = "盛會", labelEn = "Gala", labelKey = "gala.title", route = "/proto/gala", icon = "icon_gala", page = 2),
        ModulesItem(labelZh = "改善意見", labelEn = "Feedback", labelKey = "wishes.title", route = "/proto/wishes", icon = "icon_wishes", page = 2)
    )
    val user = UserItem(name = "Agnes", learnerTagZh = "探索型 × 試錯型學習者", tier = "free")
    val children: List<ChildrenItem> = listOf(
        ChildrenItem(id = "c1", name = "Ethan", ageLabel = "5歲・男仔", gender = "男仔", dobLabel = "2021-05-12", stageLabel = "幼稚園 K3", isHousehold = true, tint = "coral"),
        ChildrenItem(id = "c2", name = "Mia", ageLabel = "3歲・女仔", gender = "女仔", dobLabel = "2023-08-20", stageLabel = "幼兒班 PN", isHousehold = true, tint = "lavender"),
        ChildrenItem(id = "c3", name = "晴晴", ageLabel = "4個月・女仔", gender = "女仔", dobLabel = "2026-08-13", stageLabel = "嬰兒", isHousehold = true, tint = "mint"),
        ChildrenItem(id = "c4", name = "小明", ageLabel = "8歲・男仔", gender = "男仔", dobLabel = "2018-06-15", stageLabel = "小學二年級", isHousehold = false, tint = "sky")
    )
    val helper = HelperItem(name = "Siti", initial = "S", restDayLabel = "逢星期日", statusLabel = "已同意", startWeekdayLabel = "星期四", endWeekdayLabel = "星期三", startDateLabel = "1月7日", endDateLabel = "1月13日", reason = "返印尼探屋企人")
    val advisors: List<AdvisorsItem> = listOf(
        AdvisorsItem(id = "ad-family", nameZh = "家庭顧問 Aimeee", nameEn = "Aimeee Family Coach", roleZh = "日常教養與家庭節奏", roleEn = "Daily parenting & routines", tint = "coral"),
        AdvisorsItem(id = "ad-learn", nameZh = "升學學習顧問", nameEn = "Learning & School Advisor", roleZh = "選校、課程與學習規劃", roleEn = "Schools, courses & study plans", tint = "lavender"),
        AdvisorsItem(id = "ad-care", nameZh = "嬰幼護理顧問", nameEn = "Baby Care Advisor", roleZh = "餵食、睡眠與日常護理資訊", roleEn = "Feeding, sleep & care info", tint = "mint"),
        AdvisorsItem(id = "ad-mood", nameZh = "情緒支援顧問", nameEn = "Wellbeing Advisor", roleZh = "家長情緒與壓力傾聽", roleEn = "Parent wellbeing support", tint = "sky")
    )
    val membershipPlans: List<MembershipplansItem> = listOf(
        MembershipplansItem(tier = "vip", tierLabel = "VIP", billing = "monthly", priceHkd = 88, monthlyEquivHkd = 88, originalPriceHkd = 108, hasBonusGiftStrip = false, dailyAiQuotaLabel = "40"),
        MembershipplansItem(tier = "vip", tierLabel = "VIP", billing = "yearly", priceHkd = 888, monthlyEquivHkd = 74, originalPriceHkd = 1296, hasBonusGiftStrip = true, dailyAiQuotaLabel = "40"),
        MembershipplansItem(tier = "svip", tierLabel = "SVIP", billing = "monthly", priceHkd = 168, monthlyEquivHkd = 168, originalPriceHkd = 198, hasBonusGiftStrip = false, dailyAiQuotaLabel = "120"),
        MembershipplansItem(tier = "svip", tierLabel = "SVIP", billing = "yearly", priceHkd = 1688, monthlyEquivHkd = 141, originalPriceHkd = 2376, hasBonusGiftStrip = true, dailyAiQuotaLabel = "120"),
        MembershipplansItem(tier = "ssvip", tierLabel = "SSVIP", billing = "monthly", priceHkd = 268, monthlyEquivHkd = 268, originalPriceHkd = 328, hasBonusGiftStrip = true, dailyAiQuotaLabel = "無限"),
        MembershipplansItem(tier = "ssvip", tierLabel = "SSVIP", billing = "yearly", priceHkd = 2688, monthlyEquivHkd = 224, originalPriceHkd = 3936, hasBonusGiftStrip = true, dailyAiQuotaLabel = "無限")
    )
    val courses: List<CoursesItem> = listOf(
        CoursesItem(id = "cs1", title = "兒童創意陶藝班（冬季）", orgName = "彩虹手作工房", priceHkd = 1200, lessonCount = 10, perLessonHkd = 120, district = "central_and_western", category = "藝術", scheduleText = "逢星期六 10:00–11:00", tag = "小班教學"),
        CoursesItem(id = "cs2", title = "幼兒感統音樂律動課", orgName = "樂活親子中心", priceHkd = 1080, lessonCount = 8, perLessonHkd = 135, district = "wan_chai", category = "音樂", scheduleText = "逢星期日 11:30–12:15", tag = "親子同樂"),
        CoursesItem(id = "cs3", title = "小小科學家 STEAM 探索", orgName = "未來實驗室教育", priceHkd = 1500, lessonCount = 10, perLessonHkd = 150, district = "kowloon_city", category = "STEM", scheduleText = "逢星期六 14:00–15:30", tag = "動手實驗"),
        CoursesItem(id = "cs4", title = "兒童體操與平衡基礎班", orgName = "躍動體育學院", priceHkd = 960, lessonCount = 8, perLessonHkd = 120, district = "central_and_western", category = "運動", scheduleText = "逢星期二 17:00–18:00", tag = "體能發展"),
        CoursesItem(id = "cs5", title = "廣東話親子繪本共讀坊", orgName = "故事森林書屋", priceHkd = 640, lessonCount = 4, perLessonHkd = 160, district = "eastern", category = "語言", scheduleText = "逢星期四 18:30–19:30", tag = "閱讀習慣"),
        CoursesItem(id = "cs6", title = "英文戲劇自信表達班", orgName = "星光劇社", priceHkd = 1320, lessonCount = 10, perLessonHkd = 132, district = "southern", category = "語言", scheduleText = "逢星期六 13:00–14:15", tag = "舞台表演")
    )
    val activities: List<ActivitiesItem> = listOf(
        ActivitiesItem(id = "ac1", title = "冬日手捏陶杯親子工作坊", dateRangeLabel = "2027/01/16 – 2027/01/17", location = "上環文娛中心 3 樓", district = "central_and_western", category = "手作", ageLabel = "4–8 歲", priceHkd = 380, isRegisterable = true, deadlineLabel = "2027/01/10 報名截止", orgName = "彩虹手作工房"),
        ActivitiesItem(id = "ac2", title = "維港親子定向尋寶日", dateRangeLabel = "2027/01/23", location = "中環海濱活動空間", district = "central_and_western", category = "戶外", ageLabel = "3–10 歲", priceHkd = 240, isRegisterable = true, deadlineLabel = "2027/01/18 報名截止", orgName = "樂活親子中心"),
        ActivitiesItem(id = "ac3", title = "冬季兒童交響樂欣賞會", dateRangeLabel = "2027/01/24", location = "灣仔藝術廳", district = "wan_chai", category = "音樂", ageLabel = "5 歲或以上", priceHkd = 180, isRegisterable = false, deadlineLabel = "", orgName = "城市樂團"),
        ActivitiesItem(id = "ac4", title = "小小廚師賀年点心班", dateRangeLabel = "2027/01/30 – 2027/01/31", location = "尖沙咀社區廚房", district = "yau_tsim_mong", category = "生活", ageLabel = "4–9 歲", priceHkd = 320, isRegisterable = true, deadlineLabel = "2027/01/25 報名截止", orgName = "親子廚房教室")
    )
    val matches: List<MatchesItem> = listOf(
        MatchesItem(id = "m1", title = "全港幼兒語文故事創作賽 2027", datesLabel = "初賽 2027/02/14・決賽 2027/03/07", location = "九龍灣國際展貿中心", category = "語文", isOpen = true, priceHkd = 180, orgName = "香港語文教育協會", ageLabel = "3–6 歲"),
        MatchesItem(id = "m2", title = "春季兒童游泳挑戰賽", datesLabel = "2027/02/21（星期日）", location = "觀塘游泳池", category = "體育", isOpen = true, priceHkd = 220, orgName = "躍動游泳會", ageLabel = "5–12 歲"),
        MatchesItem(id = "m3", title = "新春親子環保設計比賽", datesLabel = "作品截止 2027/01/20", location = "網上提交作品", category = "藝術", isOpen = true, priceHkd = 0, orgName = "綠色未來基金", ageLabel = "K1–小學"),
        MatchesItem(id = "m4", title = "2026 冬季少兒圍棋公開賽", datesLabel = "2026/12/12 – 2026/12/13（已結束）", location = "北角青年中心", category = "棋藝", isOpen = false, priceHkd = 150, orgName = "棋藝推廣會", ageLabel = "6–12 歲")
    )
    val enrollOptions: List<EnrolloptionsItem> = listOf(
        EnrolloptionsItem(id = "eo1", label = "個人標準組", unitPriceHkd = 180),
        EnrolloptionsItem(id = "eo2", label = "親子雙人同行組", unitPriceHkd = 300),
        EnrolloptionsItem(id = "eo3", label = "三人家庭套票組", unitPriceHkd = 420)
    )
    val orders: List<OrdersItem> = listOf(
        OrdersItem(id = "ord1", title = "冬日手捏陶杯親子工作坊", amountHkd = 380, voucherState = "unused", dateLabel = "2027/01/16 10:30", venue = "上環文娛中心", qty = 2, codeLast4 = "4821"),
        OrdersItem(id = "ord2", title = "聖誕陶瓷親子班", amountHkd = 320, voucherState = "used", dateLabel = "2026/12/20 14:00", venue = "旺角手作館", qty = 2, codeLast4 = "9012"),
        OrdersItem(id = "ord3", title = "秋季親子運動會門票", amountHkd = 200, voucherState = "expired", dateLabel = "2026/11/08 09:00", venue = "灣仔運動場", qty = 3, codeLast4 = "3377")
    )
    val certificates: List<CertificatesItem> = listOf(
        CertificatesItem(id = "cf1", title = "中文朗誦節參賽證書", tierLabel = "金章", dateLabel = "2026-11-20", claimState = "claimed"),
        CertificatesItem(id = "cf2", title = "冬季陶藝體驗完成證", tierLabel = "參與證書", dateLabel = "2026-12-21", claimState = "pending"),
        CertificatesItem(id = "cf3", title = "親子閱讀計劃證書", tierLabel = "銀章", dateLabel = "2026-10-30", claimState = "claimed")
    )
    val wishes: List<WishesItem> = listOf(
        WishesItem(id = "w1", kind = "new_feature", title = "新增家庭儲蓄目標圖表", detail = "一齊記低每個小目標，畀小朋友睇到儲蓄進度。", status = "planned", votes = 28, eta = "", isThisMonth = true),
        WishesItem(id = "w2", kind = "change", title = "日程提醒可以自訂提前時間", detail = "想提早 30 分鐘或 1 小時提醒，方便預留交通時間。", status = "collecting", votes = 16, eta = "", isThisMonth = true),
        WishesItem(id = "w3", kind = "new_feature", title = "親子任務支援收藏清單", detail = "方便之後再一齊做。", status = "live", votes = 42, eta = "已推出", isThisMonth = true),
        WishesItem(id = "w4", kind = "change", title = "學校對比加入交通時間欄位", detail = "希望睇到由屋企出發大約所需時間。", status = "building", votes = 35, eta = "預計一月中", isThisMonth = true),
        WishesItem(id = "w5", kind = "change", title = "字體大小三檔快速切換", detail = "屋企長輩睇細字比較辛苦。", status = "collecting", votes = 9, eta = "", isThisMonth = true),
        WishesItem(id = "w6", kind = "new_feature", title = "離線查看已購票券", detail = "地庫停車場冇訊號都可以開 QR 碼。", status = "planned", votes = 51, eta = "", isThisMonth = true),
        WishesItem(id = "w7", kind = "change", title = "上月舊意見（測試月篩選）", detail = "呢一則 updatedAt 屬於上個月，預設本月概況唔計佢。", status = "collecting", votes = 99, eta = "", isThisMonth = false)
    )
    val sisEvents: List<SiseventsItem> = listOf(
        SiseventsItem(id = "se1", weekOffset = 0, weekday = 1, start = "09:00", end = "09:30", title = "接小朋友放學", subtitle = "到學校正門接 Ethan 同 Mia", tone = "orange"),
        SiseventsItem(id = "se2", weekOffset = 0, weekday = 1, start = "10:30", end = "11:30", title = "準備午餐食材", subtitle = "街市・按購物清單買餸", tone = "green"),
        SiseventsItem(id = "se3", weekOffset = 0, weekday = 5, start = "10:30", end = "11:30", title = "準備手工材料", subtitle = "屋企・同小朋友一齊整理彩紙", tone = "orange"),
        SiseventsItem(id = "se4", weekOffset = 0, weekday = 5, start = "14:00", end = "15:00", title = "買晚飯餸菜", subtitle = "街市・清淡晚餐為主", tone = "orange"),
        SiseventsItem(id = "se5", weekOffset = -1, weekday = 2, start = "09:30", end = "11:00", title = "陪同去健康院", subtitle = "疫苗接種覆診陪同", tone = "green"),
        SiseventsItem(id = "se6", weekOffset = 1, weekday = 0, start = "15:30", end = "16:30", title = "公園戶外時間", subtitle = "樓下公園滑梯與散步", tone = "green")
    )
    val babyLogs: List<BabylogsItem> = listOf(
        BabylogsItem(id = "bl1", childId = "c3", kind = "bottle", dayOffset = 0, timeLabel = "08:15", summary = "樽餵 120 mL", byLabel = "媽媽"),
        BabylogsItem(id = "bl2", childId = "c3", kind = "sleep", dayOffset = 0, timeLabel = "09:30", summary = "睡眠 60 分鐘", byLabel = "姐姐 Siti"),
        BabylogsItem(id = "bl3", childId = "c3", kind = "nappy", dayOffset = 0, timeLabel = "10:20", summary = "尿片・濕尿片", byLabel = "姐姐 Siti"),
        BabylogsItem(id = "bl4", childId = "c3", kind = "bottle", dayOffset = -1, timeLabel = "18:00", summary = "樽餵 150 mL", byLabel = "姐姐 Siti"),
        BabylogsItem(id = "bl5", childId = "c1", kind = "solids", dayOffset = 0, timeLabel = "12:30", summary = "午餐・飯糰蔬菜雞肉", byLabel = "姐姐 Siti")
    )
    val calendarEvents: List<CalendareventsItem> = listOf(
        CalendareventsItem(id = "ev1", day = 1, title = "新一年家庭早餐", timeLabel = "10:00–11:30", kind = "custom", location = "屋企樓下餐廳"),
        CalendareventsItem(id = "ev2", day = 5, title = "Ethan 家長日", timeLabel = "15:00–16:00", kind = "system", location = "學校禮堂"),
        CalendareventsItem(id = "ev3", day = 12, title = "Mia 疫苗接種", timeLabel = "11:00–11:30", kind = "system", location = "母嬰健康院"),
        CalendareventsItem(id = "ev4", day = 18, title = "親子陶藝工作坊", timeLabel = "10:30–12:00", kind = "custom", location = "上環文娛中心"),
        CalendareventsItem(id = "ev5", day = 25, title = "家庭日・海洋公園", timeLabel = "10:00–17:00", kind = "custom", location = "香港仔")
    )
    val starWallet = StarwalletItem(balance = 320, balanceNullDemo = false)
    val starLedger: List<StarledgerItem> = listOf(
        StarledgerItem(title = "每日登入獎勵", delta = 10, dateLabel = "2027/01/01"),
        StarledgerItem(title = "邀請好友獎勵", delta = 100, dateLabel = "2026/12/30"),
        StarledgerItem(title = "兌換免費飲品券", delta = -50, dateLabel = "2026/12/28"),
        StarledgerItem(title = "閱讀計劃完成獎勵", delta = 60, dateLabel = "2026/12/25")
    )
    val starProducts: List<StarproductsItem> = listOf(
        StarproductsItem(id = "sp1", title = "親子咖啡館飲品券", costStars = 50, stockStatus = "available", tag = "熱門兌換"),
        StarproductsItem(id = "sp2", title = "兒童繪本一本", costStars = 180, stockStatus = "available", tag = "閱讀推薦"),
        StarproductsItem(id = "sp3", title = "親子烘焙體驗名額", costStars = 480, stockStatus = "available", tag = "限定活動"),
        StarproductsItem(id = "sp4", title = "已售罄舊款環保袋", costStars = 80, stockStatus = "out-of-stock", tag = "庫存狀態示範"),
        StarproductsItem(id = "sp5", title = "下架中的舊會員掛件", costStars = 60, stockStatus = "delisted", tag = "狀態示範"),
        StarproductsItem(id = "sp6", title = "每月限兌一次課程券", costStars = 120, stockStatus = "limit-reached", tag = "狀態示範"),
        StarproductsItem(id = "sp7", title = "高額星星家庭套票", costStars = 2000, stockStatus = "insufficient-stars", tag = "狀態示範")
    )
    val rewardBalances: List<RewardbalancesItem> = listOf(
        RewardbalancesItem(childId = "c1", stars = 18),
        RewardbalancesItem(childId = "c2", stars = 7),
        RewardbalancesItem(childId = "c3", stars = 3)
    )
    val rewardTasks: List<RewardtasksItem> = listOf(
        RewardtasksItem(id = "rt1", childId = "c1", title = "自己整理玩具入箱", stars = 3, done = false),
        RewardtasksItem(id = "rt2", childId = "c1", title = "自己刷牙洗臉", stars = 2, done = false),
        RewardtasksItem(id = "rt3", childId = "c1", title = "睡前收好第二天校服", stars = 2, done = true),
        RewardtasksItem(id = "rt4", childId = "c2", title = "幫忙擺碗筷", stars = 2, done = false),
        RewardtasksItem(id = "rt5", childId = "c2", title = "收拾畫筆回筆筒", stars = 2, done = false)
    )
    val rewardGifts: List<RewardgiftsItem> = listOf(
        RewardgiftsItem(id = "rg1", title = "選擇週末親子甜點", costStars = 10),
        RewardgiftsItem(id = "rg2", title = "多 30 分鐘公園玩耍", costStars = 8),
        RewardgiftsItem(id = "rg3", title = "挑一本新故事書", costStars = 25)
    )
    val bankEntries: List<BankentriesItem> = listOf(
        BankentriesItem(id = "bk1", childId = "c1", kind = "in", amountHkd = 20, note = "每週零用錢", dateLabel = "2027/01/01", confirmed = true),
        BankentriesItem(id = "bk2", childId = "c1", kind = "out", amountHkd = 8, note = "買鉛筆", dateLabel = "2026/12/30", confirmed = true),
        BankentriesItem(id = "bk3", childId = "c2", kind = "in", amountHkd = 10, note = "姨姨利是", dateLabel = "2026/12/29", confirmed = true)
    )
    val schools: List<SchoolsItem> = listOf(
        SchoolsItem(id = "sc1", name = "聖保羅堂幼稚園（假資料示例）", stage = "幼稚園", district = "central_and_western", band = "非牟利", address = "中環（示例地址）"),
        SchoolsItem(id = "sc2", name = "灣仔兒童幼稚園（假資料示例）", stage = "幼稚園", district = "wan_chai", band = "非牟利", address = "灣仔（示例地址）"),
        SchoolsItem(id = "sc3", name = "九龍城國際幼兒學校（假資料示例）", stage = "國際學校", district = "kowloon_city", band = "私立/國際", address = "九龍城（示例地址）")
    )
    val documents: List<DocumentsItem> = listOf(
        DocumentsItem(id = "doc1", title = "兒童身份證副本", category = "證件", updatedLabel = "2026/12/01"),
        DocumentsItem(id = "doc2", title = "幼稚園入學報告", category = "學校文件", updatedLabel = "2026/11/18"),
        DocumentsItem(id = "doc3", title = "疫苗接種記錄卡", category = "健康記錄", updatedLabel = "2026/10/05")
    )
    val taskPack = TaskPackItem(
        id = "fake-l1-pack", title = "認識自我與個性探索", ageLabel = "適合 18–24 個月",
        outcomesHeading = null, totalDays = 7,
        days = listOf(
        TaskDayItem(day = 1, title = "摸摸我的小臉", durationLabel = "約 3–5 分鐘", script = "我們的臉上有什麼？一起摸摸看。", needLabel = "不需道具", steps = listOf(TaskStepItem(heading = "面對面找鼻子", body = "與孩子面對面坐著，指著自己的鼻子，再邀請孩子看看自己的鼻子。"), TaskStepItem(heading = "輕摸小鼻子", body = "輕輕摸一下鼻尖，等一等讓孩子跟著做，不催促。"), TaskStepItem(heading = "鏡子小發現", body = "如手邊有鏡子可一起照照看，沒有鏡子就直接摸著說「這是鼻子」。")), reactions = listOf("主動跟著摸鼻子", "看著大人但未有動作", "只顧玩手邊玩具"), responses = listOf("真好，你找到小鼻子了！可以換位置再玩一次。", "沒關係，你可以再示範一次慢慢摸，給孩子多一點時間。", "先順著孩子的興趣，把遊戲變成手指點點，再輕輕帶回臉部。"), refusal = null),
        TaskDayItem(day = 2, title = "我的小手拍拍拍", durationLabel = "約 5 分鐘", script = "小手拍拍，拍一拍自己的手。", needLabel = "不需道具", steps = listOf(TaskStepItem(heading = "先拍拍大人的手", body = "輕拍手背發出聲音，吸引孩子注意雙手。"), TaskStepItem(heading = "換孩子的小手", body = "邀請孩子拍拍自己的手掌，跟著節奏一下一下。"), TaskStepItem(heading = "停與走的節奏", body = "大人說「停」就停手，練習聆聽與身體控制。")), reactions = listOf("開心拍手大笑", "只拍一下就走開", "拉著大人的手一起拍"), responses = listOf("跟著孩子的節奏多玩一輪，維持愉快氣氛。", "玩 30 秒已經很好，明日再玩一樣有收穫。", "大人當孩子的玩伴配合他，這也是很好的互動。"), refusal = null),
        TaskDayItem(day = 3, title = "指一指我的眼睛", durationLabel = "約 5 分鐘", script = "眼睛在哪裡？指一指給我看看。", needLabel = "不需道具", steps = listOf(TaskStepItem(heading = "摸摸眼睛周圍", body = "輕觸眉毛與眼周皮膚（不碰眼球），說出「眼睛」。"), TaskStepItem(heading = "眨眼遊戲", body = "大人慢慢眨眼三次，邀請孩子一起眨眼。"), TaskStepItem(heading = "五官小配對", body = "輪流指鼻子、嘴巴、眼睛，看看孩子能否指出其中一個。")), reactions = listOf("能準確指出眼睛", "指到旁邊的頭髮", "不肯讓人靠近臉旁"), responses = listOf("答對了，這裡是亮亮的眼睛！", "指到頭髮也很棒，那是頭髮；我們再找找亮亮的眼睛。", "保持距離只動嘴示範，尊重孩子不想被碰身體的意願。"), refusal = null),
        TaskDayItem(day = 4, title = "腳印走走停停", durationLabel = "約 6 分鐘", script = "小腳走一走，停一停。", needLabel = "不需要道具（在平坦安全地面）", steps = listOf(TaskStepItem(heading = "地板跺腳", body = "坐著或扶站跺跺腳，感受腳底的聲音。"), TaskStepItem(heading = "沿線踏步", body = "沿地板磁磚線慢慢走三步。"), TaskStepItem(heading = "擁抱小腳", body = "輕拍小腿說「這是腳」，結束今天活動。")), reactions = listOf("扶著傢俬走得很穩", "坐下不願走", "一直跳個不停"), responses = listOf("穩穩地走三步已經好厲害。", "坐著也可以玩拍腳掌遊戲，不必勉強站起來。", "精力充沛就多走一個來回，大人陪在旁邊護著安全。"), refusal = null),
        TaskDayItem(day = 5, title = "肚子餓咕咕叫", durationLabel = "約 5 分鐘", script = "肚仔咕咕叫，想吃東西啦。", needLabel = "一張圓形卡紙（可有可無）", steps = listOf(TaskStepItem(heading = "摸摸小肚子", body = "隔著衣服輕輕拍拍肚子，模擬咕咕聲。"), TaskStepItem(heading = "假扮餵食遊戲", body = "用玩具杯或空手做「請你食」的手勢。"), TaskStepItem(heading = "說出肚子飽", body = "學說「飽飽」或做拍拍肚表示飽了的手勢。")), reactions = listOf("笑著模仿咕咕聲", "把假食物放進嘴裡真咬", "跑去拿真零食"), responses = listOf("模仿力真好！再玩一輪請爺爺奶奶「食」。", "提醒孩子這是假扮遊戲，玩具不能放進口裡。", "可以順便認識點心名稱，約定正餐時間再吃。"), refusal = null),
        TaskDayItem(day = 6, title = "鏡子裡的好朋友", durationLabel = "約 5 分鐘", script = "鏡子入面嗰個係邊個呀？", needLabel = "家中安全圓角鏡", steps = listOf(TaskStepItem(heading = "一起照鏡子", body = "抱起或坐在鏡前，指著鏡中人說孩子的名字。"), TaskStepItem(heading = "一起做表情", body = "對鏡子笑一笑、皺眉頭，看看鏡子怎樣變。"), TaskStepItem(heading = "親親鏡中人", body = "隔鏡揮手說「Hello」，把鏡中人當好朋友。")), reactions = listOf("對著鏡子笑並揮手", "想舔鏡面", "看一會就不感興趣"), responses = listOf("你認得鏡裡的朋友了！", "輕聲提醒鏡面要乾淨安全，改用揮手打招呼。", "五分鐘內結束即可，保留新鮮感明日再玩。"), refusal = null),
        TaskDayItem(day = 7, title = "我是獨一無二的我", durationLabel = "約 8 分鐘", script = "你最鍾意自己邊一樣？我樣樣都鍾意！", needLabel = "一張孩子相片（家中現有相片即可）", steps = listOf(TaskStepItem(heading = "看看自己的相片", body = "一起看孩子的日常相片，說出「這是你」。"), TaskStepItem(heading = "身體部位總複習", body = "隨意點一處（頭、手、腳、肚仔）讓孩子指出或摸出。"), TaskStepItem(heading = "大大的擁抱", body = "給孩子一個擁抱，說出一句欣賞他今天的具體行為。")), reactions = listOf("能指出 3 個以上部位", "只記得玩相紙邊角", "主動抱抱大人"), responses = listOf("7 天走完了，你和孩子都好棒！", "相紙邊角也很好玩，把遊戲放慢成撕紙質感探索也可以。", "這個擁抱就是最好的完成禮物，之後隨時再重溫。"), refusal = null)
        )
    )
}
