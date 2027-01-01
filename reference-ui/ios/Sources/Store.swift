import Foundation
import SwiftUI

struct RouteItem: Identifiable, Hashable {
    let id: UUID
    var path: String
    var params: [String: String]

    init(path: String, params: [String: String] = [:], id: UUID = UUID()) {
        self.id = id
        self.path = path
        self.params = params
    }
}

struct ToastItem: Identifiable, Equatable {
    let id = UUID()
    let text: String
}

struct VomitLogItem: Identifiable, Equatable {
    var id: String
    var dayOffset: Int
    var timeLabel: String
    var level: String
}

struct ChoreItem: Identifiable {
    var id: String
    var title: String
    var done: Bool
}

struct SimpleListItem: Identifiable {
    var id: String
    var text: String
    var checked: Bool
}

struct MemoryItem: Identifiable {
    var id: String
    var title: String
    var dateLabel: String
    var ageLabel: String
    var note: String
}

struct VaccineItem: Identifiable {
    var id: String
    var stageLabel: String
    var name: String
    var status: String
}

struct LocalMessage: Identifiable {
    var id = UUID()
    var text: String
    var isFromUser: Bool
    var timeLabel: String
}

struct ChatCardLink: Identifiable {
    var id = UUID()
    var title: String
    var subtitle: String
    var route: String
}

struct ChatMessage: Identifiable {
    var id = UUID()
    var isUser: Bool
    var text: String
    var liked: Bool = false
    var card: ChatCardLink? = nil
}

final class AppStore: ObservableObject {
    @Published var stack: [RouteItem]
    @Published var roleId: String = "parent"
    @Published var lang: Lang = .zhHK
    @Published var userTier: String = "free"
    @Published var advisorId: String = FakeData.advisors[0].id
    @Published var aiConsentGiven: Bool = false
    @Published var isLoggedIn: Bool = true
    @Published var userName: String = FakeData.user.name
    @Published var toast: ToastItem?
    @Published var chatMessages: [ChatMessage] = []

    @Published var children: [ChildrenItem] = FakeData.children
    @Published var wishes: [WishesItem] = FakeData.wishes
    @Published var votedIds: Set<String> = []
    @Published var frozenOrder: [String] = []
    @Published var wishDraftTitle: String = ""
    @Published var wishDraftDetail: String = ""
    @Published var wishDraftKind: String = "new_feature"
    @Published var wishDraftAnonymous: Bool = true
    @Published var wishDemoOutcome: String = "added"
    @Published var sentWishOutcome: String? = nil
    @Published var lastSubmittedWishTitle: String = ""

    @Published var taskCompletedDays: Int = 0
    @Published var taskReactions: [Int: Int] = [:]
    @Published var showOutcomeDemoHeading: Bool = false

    @Published var babyLogs: [BabylogsItem] = FakeData.babyLogs
    @Published var selectedChildRecordId: String = "c3"

    @Published var orders: [OrdersItem] = FakeData.orders
    @Published var lastOrderId: String = "ord1"
    @Published var certificates: [CertificatesItem] = FakeData.certificates

    @Published var starBalance: Int = FakeData.starWallet.balance
    @Published var starBalanceNull: Bool = false
    @Published var checkedInToday: Bool = false
    @Published var starLedger: [StarledgerItem] = FakeData.starLedger

    @Published var rewardBalances: [RewardbalancesItem] = FakeData.rewardBalances
    @Published var rewardTasks: [RewardtasksItem] = FakeData.rewardTasks
    @Published var rewardGifts: [RewardgiftsItem] = FakeData.rewardGifts
    @Published var bankEntries: [BankentriesItem] = FakeData.bankEntries

    @Published var calendarEvents: [CalendareventsItem] = FakeData.calendarEvents
    @Published var joinedSisCalendar: Bool = false
    @Published var sisChores: [ChoreItem] = [
        ChoreItem(id: "ch1", title: "執好客廳玩具", done: false),
        ChoreItem(id: "ch2", title: "洗小朋友餐盒", done: true),
        ChoreItem(id: "ch3", title: "摺好晾衫", done: false),
        ChoreItem(id: "ch4", title: "補充尿片架", done: false)
    ]
    @Published var leaveMessages: [LocalMessage] = [
        LocalMessage(text: "姐姐想 1月7日至1月13日 放假返屋企，麻煩你看看可唔可以～", isFromUser: false, timeLabel: "09:10"),
        LocalMessage(text: "收到，日期我核實緊，星期四覆你。", isFromUser: true, timeLabel: "09:25")
    ]
    @Published var holidayNote: String = "固定休息日：逢星期日"

    @Published var vomitLogs: [VomitLogItem] = AppStore.seedVomit()
    @Published var kickCount: Int = 3
    @Published var memories: [MemoryItem] = [
        MemoryItem(id: "m1", title: "晴晴出世啦", dateLabel: "2026/08/13", ageLabel: "出世當日", note: "細細隻，第一次抱住你嘅感覺好特別。"),
        MemoryItem(id: "m2", title: "第一次笑", dateLabel: "2026/09/20", ageLabel: "1個月", note: "瞓醒覺對住媽媽笑咗一下。"),
        MemoryItem(id: "m3", title: "第一次抬頭", dateLabel: "2026/11/02", ageLabel: "3個月", note: "俯臥時抬高個頭幾秒鐘。")
    ]
    @Published var vaccines: [VaccineItem] = [
        VaccineItem(id: "v1", stageLabel: "出生", name: "卡介苗・乙型肝炎疫苗（第一劑）", status: "已接種"),
        VaccineItem(id: "v2", stageLabel: "1個月", name: "乙型肝炎疫苗（第二劑）", status: "已接種"),
        VaccineItem(id: "v3", stageLabel: "2個月", name: "五合一疫苗・輪狀病毒疫苗", status: "已預約"),
        VaccineItem(id: "v4", stageLabel: "4個月", name: "五合一疫苗（第二劑）", status: "待安排"),
        VaccineItem(id: "v5", stageLabel: "6個月", name: "六個月預防接種組合", status: "待安排")
    ]
    @Published var simpleLists: [String: [SimpleListItem]] = [
        "pregcal": [SimpleListItem(id: "p1", text: "1月5日 產檢超聲波（示意）", checked: false), SimpleListItem(id: "p2", text: "1月18日 孕中期抽血覆診（示意）", checked: false), SimpleListItem(id: "p3", text: "每日散步 20 分鐘", checked: true)],
        "prep": [SimpleListItem(id: "pp1", text: "BB 連身衣 3 件", checked: true), SimpleListItem(id: "pp2", text: "尿片 NB 碼 1 包", checked: false), SimpleListItem(id: "pp3", text: "產褥墊・個人洗漱包", checked: false)],
        "todo": [SimpleListItem(id: "t1", text: "預約母嬰健康院產前檢查", checked: true), SimpleListItem(id: "t2", text: "同伴侶傾偈分工待產安排", checked: false), SimpleListItem(id: "t3", text: "整理家居嬰兒床位", checked: false)],
        "notices": [SimpleListItem(id: "n1", text: "16週：中期超聲波結構檢查提示（非醫療建議）", checked: false), SimpleListItem(id: "n2", text: "記得帶同孕婦手冊去覆診", checked: true)],
        "milestones": [SimpleListItem(id: "ms1", text: "12週：第一次聽到胎心（示範）", checked: true), SimpleListItem(id: "ms2", text: "16週：開始感覺到輕微胎動（示範）", checked: true), SimpleListItem(id: "ms3", text: "20週：結構超聲波檢查（示範）", checked: false)],
        "food": [SimpleListItem(id: "f1", text: "南瓜蓉米糊（稀身）", checked: true), SimpleListItem(id: "f2", text: "蘋果蓉（少量嘗試）", checked: false), SimpleListItem(id: "f3", text: "西蘭花蓉", checked: false)]
    ]
    @Published var mumLogSavedBanner: String = ""

    @Published var familyStepsDone: Set<Int> = [1, 2, 3]
    @Published var favoriteCourseIds: Set<String> = ["cs1", "cs2"]
    @Published var favoriteActivityIds: Set<String> = ["ac1"]
    @Published var documents: [DocumentsItem] = FakeData.documents
    @Published var notifActivity: Bool = true
    @Published var notifWeekly: Bool = true
    @Published var notifQuiet: Bool = false
    @Published var privacyPersonalised: Bool = true
    @Published var appearanceMode: String = "system"
    @Published var deletePending: Bool = false

    @Published var helperDoneIds: Set<String> = []
    @Published var grandchildHandoff: String = "未回覆"
    @Published var driverTripStates: [String] = ["待出發", "待出發", "已完成"]

    private var toastSeq = 0

    init() {
        let args = ProcessInfo.processInfo.arguments
        func argValue(_ flag: String) -> String? {
            guard let idx = args.firstIndex(of: flag), idx + 1 < args.count else { return nil }
            return args[idx + 1]
        }
        if argValue("-chatConsent") == "1" {
            aiConsentGiven = true
        }
        var initialHome = "/proto/home"
        if let rid = argValue("-role"), let r = FakeData.roles.first(where: { $0.id == rid }) {
            roleId = r.id
            lang = r.defaultLang == "en" ? .en : .zhHK
            initialHome = r.homeRoute
        }
        if let rawRoute = argValue("-route") {
            var parsed = parseRoute(rawRoute)
            if parsed.path == "/proto/wishes", let wt = argValue("-wishesTab"), parsed.params["tab"] == nil {
                parsed.params["tab"] = wt
            }
            var initialStack: [RouteItem] = initialHome != parsed.path ? [RouteItem(path: initialHome)] : []
            initialStack.append(RouteItem(path: parsed.path, params: parsed.params))
            stack = initialStack
        } else {
            stack = [RouteItem(path: initialHome)]
        }
    }

    var currentRoute: RouteItem {
        stack.last ?? RouteItem(path: homeRouteForRole)
    }

    var roleIsFamily: Bool {
        FakeData.roles.first(where: { $0.id == roleId })?.isFamilyMode ?? (roleId == "parent")
    }

    var homeRouteForRole: String {
        FakeData.roles.first(where: { $0.id == roleId })?.homeRoute ?? "/proto/home"
    }

    var selectedAdvisor: AdvisorsItem {
        FakeData.advisors.first(where: { $0.id == advisorId }) ?? FakeData.advisors[0]
    }

    var familyCompletionPct: Int {
        familyStepsDone.count * 20
    }

    var taskPackOutcomesHeading: String? {
        showOutcomeDemoHeading ? "觀察孩子日常感官與互動反應（示範標題）" : FakeData.taskPack.outcomesHeading
    }

    func t(_ key: String) -> String { L.t(key, lang: lang) }

    func showToast(_ text: String) {
        toastSeq += 1
        let seq = toastSeq
        toast = ToastItem(text: text)
        DispatchQueue.main.asyncAfter(deadline: .now() + 2.4) { [weak self] in
            guard let self = self, self.toastSeq == seq else { return }
            self.toast = nil
        }
    }

    func push(_ raw: String, params extra: [String: String] = [:]) {
        let parsed = parseRoute(raw)
        var merged = parsed.params
        for (k, v) in extra { merged[k] = v }
        let item = RouteItem(path: parsed.path, params: merged)
        if stack.last?.path == item.path && stack.last?.params == item.params {
            return
        }
        var newStack = stack + [item]
        if newStack.count > 30 { newStack.removeFirst(newStack.count - 30) }
        stack = newStack
    }

    func back() {
        if stack.count > 1 {
            stack.removeLast()
        } else {
            stack = [RouteItem(path: homeRouteForRole)]
        }
    }

    func goTab(_ raw: String) {
        let parsed = parseRoute(raw)
        stack = [RouteItem(path: parsed.path, params: parsed.params)]
    }

    func goHome() {
        stack = [RouteItem(path: homeRouteForRole)]
    }

    func switchRole(_ newRoleId: String) {
        guard let role = FakeData.roles.first(where: { $0.id == newRoleId }) else { return }
        roleId = role.id
        lang = role.defaultLang == "en" ? .en : .zhHK
        stack = [RouteItem(path: role.homeRoute)]
    }

    func setLanguage(_ newLang: Lang) {
        lang = newLang
    }

    func updateCurrentParams(_ newParams: [String: String]) {
        guard !stack.isEmpty else { return }
        stack[stack.count - 1].params = newParams
    }

    func reset() {
        roleId = "parent"
        lang = .zhHK
        userTier = "free"
        advisorId = FakeData.advisors[0].id
        aiConsentGiven = false
        isLoggedIn = true
        userName = FakeData.user.name
        children = FakeData.children
        wishes = FakeData.wishes
        votedIds = []
        frozenOrder = []
        wishDraftTitle = ""
        wishDraftDetail = ""
        wishDraftKind = "new_feature"
        wishDraftAnonymous = true
        sentWishOutcome = nil
        taskCompletedDays = 0
        taskReactions = [:]
        showOutcomeDemoHeading = false
        babyLogs = FakeData.babyLogs
        selectedChildRecordId = "c3"
        orders = FakeData.orders
        lastOrderId = "ord1"
        certificates = FakeData.certificates
        starBalance = FakeData.starWallet.balance
        starBalanceNull = false
        checkedInToday = false
        starLedger = FakeData.starLedger
        rewardBalances = FakeData.rewardBalances
        rewardTasks = FakeData.rewardTasks
        rewardGifts = FakeData.rewardGifts
        bankEntries = FakeData.bankEntries
        calendarEvents = FakeData.calendarEvents
        joinedSisCalendar = false
        vomitLogs = AppStore.seedVomit()
        kickCount = 3
        familyStepsDone = [1, 2, 3]
        favoriteCourseIds = ["cs1", "cs2"]
        favoriteActivityIds = ["ac1"]
        documents = FakeData.documents
        deletePending = false
        stack = [RouteItem(path: "/proto/home")]
        showToast("已重置示範資料")
    }

    static func seedVomit() -> [VomitLogItem] {
        [
            VomitLogItem(id: "v1", dayOffset: 0, timeLabel: "14:20", level: "中等"),
            VomitLogItem(id: "v2", dayOffset: 0, timeLabel: "08:30", level: "中等"),
            VomitLogItem(id: "v3", dayOffset: -1, timeLabel: "09:10", level: "輕微"),
            VomitLogItem(id: "v4", dayOffset: -2, timeLabel: "08:40", level: "嚴重"),
            VomitLogItem(id: "v5", dayOffset: -2, timeLabel: "19:15", level: "中等"),
            VomitLogItem(id: "v6", dayOffset: -3, timeLabel: "07:50", level: "中等"),
            VomitLogItem(id: "v7", dayOffset: -4, timeLabel: "09:00", level: "輕微"),
            VomitLogItem(id: "v8", dayOffset: -4, timeLabel: "13:30", level: "輕微"),
            VomitLogItem(id: "v9", dayOffset: -5, timeLabel: "08:20", level: "中等"),
            VomitLogItem(id: "v10", dayOffset: -6, timeLabel: "16:40", level: "輕微")
        ]
    }

    // MARK: - Wishes

    func voteWish(_ id: String, visibleOrderedIds: [String]) {
        var counts: [String: Int] = [:]
        for w in wishes { counts[w.id] = w.votes }
        var vs = WishVoteState(votedIds: votedIds, frozenOrder: frozenOrder, voteCounts: counts)
        vs = applyVote(wishId: id, visibleOrderedIds: visibleOrderedIds, state: vs)
        votedIds = vs.votedIds
        frozenOrder = vs.frozenOrder
        if let idx = wishes.firstIndex(where: { $0.id == id }), let c = vs.voteCounts[id] {
            wishes[idx].votes = c
        }
    }

    var canSubmitWish: Bool {
        wishDraftTitle.trimmingCharacters(in: .whitespacesAndNewlines).count >= 2
    }

    func submitWish() -> String? {
        guard canSubmitWish else { return nil }
        let title = wishDraftTitle.trimmingCharacters(in: .whitespacesAndNewlines)
        let outcome = wishDemoOutcome
        lastSubmittedWishTitle = title
        if outcome == "added" {
            let newId = "w-u\(Int(Date().timeIntervalSince1970 * 1000) % 1000000)"
            let item = WishesItem(id: newId, kind: wishDraftKind, title: title, detail: wishDraftDetail, status: "collecting", votes: 1, eta: "", isThisMonth: true)
            wishes.insert(item, at: 0)
        } else if outcome == "merged" {
            let targetIdx = wishes.firstIndex(where: { $0.kind == wishDraftKind && $0.isThisMonth }) ?? 0
            if wishes.indices.contains(targetIdx) {
                wishes[targetIdx].votes += 1
            }
        }
        wishDraftTitle = ""
        wishDraftDetail = ""
        sentWishOutcome = outcome
        return outcome
    }

    func resetWishForAnother() {
        wishDraftTitle = ""
        wishDraftDetail = ""
        sentWishOutcome = nil
    }

    // MARK: - Tasks

    func completeTaskDay(_ day: Int) {
        if day <= taskCompletedDays + 1 {
            taskCompletedDays = min(FakeData.taskPack.totalDays, max(taskCompletedDays, day))
        }
    }

    // MARK: - Baby logs & children

    func addBabyLog(childId: String, kind: String, summary: String, timeLabel: String? = nil, byLabel: String = "媽媽", dayOffset: Int = 0) {
        let label: String
        if let timeLabel = timeLabel {
            label = timeLabel
        } else {
            let f = DateFormatter()
            f.dateFormat = "HH:mm"
            label = f.string(from: Date())
        }
        let item = BabylogsItem(id: "bl-\(UUID().uuidString.prefix(8))", childId: childId, kind: kind, dayOffset: dayOffset, timeLabel: label, summary: summary, byLabel: byLabel)
        babyLogs.insert(item, at: 0)
    }

    func addChild(name: String, dobLabel: String, gender: String, stageLabel: String) -> ChildrenItem {
        let item = ChildrenItem(
            id: "c-\(UUID().uuidString.prefix(6))",
            name: name,
            ageLabel: "新加入家庭成員",
            gender: gender,
            dobLabel: dobLabel,
            stageLabel: stageLabel,
            isHousehold: true,
            tint: gender == "女仔" ? "lavender" : "coral"
        )
        children.append(item)
        return item
    }

    // MARK: - Orders & certs

    func createOrder(title: String, amountHkd: Int, qty: Int, venue: String = "參賽/活動場地（示範）", dateLabel: String = "2027/01 活動日期") -> OrdersItem {
        let last4 = String(format: "%04d", 6000 + orders.count * 13 % 3000)
        let order = OrdersItem(id: "ord\(orders.count + 1)", title: title, amountHkd: amountHkd, voucherState: "unused", dateLabel: dateLabel, venue: venue, qty: qty, codeLast4: last4)
        orders.insert(order, at: 0)
        lastOrderId = order.id
        return order
    }

    func redeemCertificate(_ id: String) {
        if let idx = certificates.firstIndex(where: { $0.id == id }) {
            certificates[idx].claimState = "claimed"
        }
    }

    // MARK: - Stars, rewards, bank

    func checkInStars() {
        if checkedInToday { return }
        checkedInToday = true
        starBalance += 10
        starLedger.insert(StarledgerItem(title: "每日簽到獎勵", delta: 10, dateLabel: "2027/01/01"), at: 0)
        showToast("簽到成功 +10 米星")
    }

    func redeemStarProduct(_ product: StarproductsItem) -> Bool {
        guard starBalance >= product.costStars else { return false }
        starBalance -= product.costStars
        starLedger.insert(StarledgerItem(title: "兌換：\(product.title)", delta: -product.costStars, dateLabel: "2027/01/01"), at: 0)
        return true
    }

    func rewardBalance(for childId: String) -> Int {
        rewardBalances.first(where: { $0.childId == childId })?.stars ?? 0
    }

    func confirmRewardTask(_ taskId: String) {
        guard let idx = rewardTasks.firstIndex(where: { $0.id == taskId }), !rewardTasks[idx].done else { return }
        rewardTasks[idx].done = true
        let childId = rewardTasks[idx].childId
        let stars = rewardTasks[idx].stars
        if let bIdx = rewardBalances.firstIndex(where: { $0.childId == childId }) {
            rewardBalances[bIdx].stars += stars
        } else {
            rewardBalances.append(RewardbalancesItem(childId: childId, stars: stars))
        }
    }

    func exchangeGift(_ gift: RewardgiftsItem, childId: String) -> Bool {
        guard rewardBalance(for: childId) >= gift.costStars else { return false }
        if let bIdx = rewardBalances.firstIndex(where: { $0.childId == childId }) {
            rewardBalances[bIdx].stars -= gift.costStars
        }
        return true
    }

    func bankBalance(for childId: String) -> Int {
        bankEntries.filter { $0.childId == childId && $0.confirmed }.reduce(0) { acc, e in
            acc + (e.kind == "in" ? e.amountHkd : -e.amountHkd)
        }
    }

    func addBankEntry(childId: String, kind: String, amount: Int, note: String) {
        let entry = BankentriesItem(id: "bk-\(UUID().uuidString.prefix(6))", childId: childId, kind: kind, amountHkd: amount, note: note, dateLabel: "2027/01/01", confirmed: true)
        bankEntries.insert(entry, at: 0)
    }

    // MARK: - Calendar, staff

    func addCalendarEvent(title: String, timeLabel: String, day: Int, location: String) {
        let ev = CalendareventsItem(id: "ev-\(UUID().uuidString.prefix(6))", day: max(1, min(31, day)), title: title, timeLabel: timeLabel, kind: "custom", location: location)
        calendarEvents.append(ev)
    }

    func verifyOrder(code: String) -> OrdersItem? {
        let trimmed = code.trimmingCharacters(in: .whitespacesAndNewlines)
        return orders.first(where: { $0.codeLast4.hasSuffix(trimmed) && trimmed.count >= 3 })
    }

    func markOrderUsed(_ orderId: String) {
        if let idx = orders.firstIndex(where: { $0.id == orderId }) {
            orders[idx].voucherState = "used"
        }
    }

    func exportPrivacyJSON() -> String {
        let childrenNames = children.map { $0.name }.joined(separator: ", ")
        return "{\n  \"user\": \"\(userName)\",\n  \"tier\": \"\(userTier)\",\n  \"lang\": \"\(lang.rawValue)\",\n  \"children\": [\(childrenNames)],\n  \"starBalance\": \(starBalance),\n  \"note\": \"本地示範 JSON，不會上傳\"\n}"
    }
}
