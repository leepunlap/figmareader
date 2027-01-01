import SwiftUI

struct MatchesView: View {
    @EnvironmentObject var store: AppStore
    @State private var category = "全部"
    @State private var sortMode = "推薦順序"
    @State private var holiday = "全部日期"
    @State private var sheet: String?

    private var categories: [String] { ["全部"] + FakeData.matches.map { $0.category }.uniqued() }

    private var results: [MatchesItem] {
        var list = FakeData.matches.filter { m in
            let cOK = category == "全部" || m.category == category
            let hOK = holiday == "全部日期" || (holiday == "星期日場次" && m.datesLabel.contains("星期日")) || (holiday == "網上/作品賽" && m.location.contains("網上"))
            return cOK && hOK
        }
        if sortMode == "價格由低至高" { list.sort { $0.priceHkd < $1.priceHkd } }
        if sortMode == "價格由高至低" { list.sort { $0.priceHkd > $1.priceHkd } }
        return list
    }

    var body: some View {
        VStack(spacing: 0) {
            TopBarPlain(title: "比賽")
            ScrollView(.horizontal, showsIndicators: false) {
                HStack(spacing: 8) {
                    ForEach(categories, id: \.self) { c in
                        PillChip(title: c, selected: category == c) { category = c }
                    }
                }
                .padding(.horizontal, 16)
            }
            .padding(.top, 8)
            HStack(spacing: 8) {
                PillChip(title: sortMode == "推薦順序" ? "排序 ▾" : "\(sortMode) ▾", selected: sortMode != "推薦順序") { sheet = "排序" }
                PillChip(title: holiday == "全部日期" ? "節假日 ▾" : "\(holiday) ▾", selected: holiday != "全部日期") { sheet = "節假日" }
                Spacer()
                Button("我的比賽 ›") { store.push("/proto/matches/mine") }.refFont(.s13, .semibold).foregroundColor(RefColor.accentText)
            }
            .padding(.horizontal, 16).padding(.vertical, 8)
            .background(RefColor.pageBg)

            ScrollView {
                VStack(spacing: 12) {
                    if results.isEmpty {
                        EmptyStateCard(title: "空狀態：冇符合篩選嘅比賽", subtitle: "可以清除篩選或者切換類別再睇。", buttonLabel: "清除篩選") {
                            category = "全部"; sortMode = "推薦順序"; holiday = "全部日期"
                        }
                    }
                    ForEach(results, id: \.id) { m in
                        Button { store.push("/proto/matches/\(m.id)") } label: {
                            VStack(alignment: .leading, spacing: 8) {
                                HStack {
                                    StatusPill(text: m.category, bg: RefColor.lavenderSoft, ink: RefColor.scriptPurple)
                                    StatusPill(text: m.isOpen ? "報名中" : "已結束",
                                               bg: m.isOpen ? RefColor.successSoft : RefColor.coolChipBg,
                                               ink: m.isOpen ? RefColor.successInk : RefColor.inkSecondary)
                                    Spacer()
                                    Text(m.priceHkd == 0 ? "免費" : "HK$\(m.priceHkd)").refFont(.s18, .bold).foregroundColor(RefColor.accentText)
                                }
                                Text(m.title).refFont(.s18, .semibold).foregroundColor(RefColor.ink).lineLimit(2)
                                KeyValueRow(key: "日期", value: m.datesLabel)
                                KeyValueRow(key: "地點", value: m.location)
                                KeyValueRow(key: "對象", value: m.ageLabel)
                            }
                            .padding(16).cardStyle(radius: RefRadius.card)
                        }
                        .buttonStyle(.plain)
                    }
                }
                .padding(16)
            }
            .scrollBounceBehavior(.basedOnSize)
        }
        .background(RefColor.pageBg)
        .sheet(item: Binding(get: { sheet.map { SheetId(id: $0) } }, set: { sheet = $0?.id })) { item in
            SheetPanel(title: item.id) {
                if item.id == "排序" {
                    ForEach(["推薦順序", "價格由低至高", "價格由高至低"], id: \.self) { s in
                        FilterOptionRow(label: s, selected: sortMode == s) { sortMode = s; sheet = nil }
                    }
                } else {
                    ForEach(["全部日期", "星期日場次", "網上/作品賽"], id: \.self) { h in
                        FilterOptionRow(label: h, selected: holiday == h) { holiday = h; sheet = nil }
                    }
                }
            }
        }
    }
}

struct MatchDetailView: View {
    @EnvironmentObject var store: AppStore
    let match: MatchesItem
    let route: RouteItem

    private var isOpen: Bool {
        if let s = route.params["state"] {
            return s == "open"
        }
        return match.isOpen
    }

    var body: some View {
        VStack(spacing: 0) {
            TopBarPlain(title: "比賽詳情")
            ScrollView {
                VStack(alignment: .leading, spacing: 14) {
                    InfoCard {
                        HStack(spacing: 8) {
                            StatusPill(text: match.category, bg: RefColor.lavenderSoft, ink: RefColor.scriptPurple)
                            StatusPill(text: match.ageLabel, bg: RefColor.peachActionBg, ink: RefColor.peachActionText)
                            StatusPill(text: isOpen ? "報名中" : "已結束",
                                       bg: isOpen ? RefColor.successSoft : RefColor.coolChipBg,
                                       ink: isOpen ? RefColor.successInk : RefColor.inkSecondary)
                        }
                        Text(match.title).refFont(.s22, .bold).foregroundColor(RefColor.ink)
                        Text(match.orgName).refFont(.s14).foregroundColor(RefColor.inkSecondary)
                    }
                    InfoCard {
                        Text("報名狀態預覽").refFont(.s12).foregroundColor(RefColor.inkSecondary)
                        HStack(spacing: 8) {
                            PillChip(title: "開放報名 (open)", selected: isOpen) { setStateParam("open") }
                            PillChip(title: "已結束 (ended)", selected: !isOpen) { setStateParam("ended") }
                        }
                    }
                    InfoCard(title: "比賽資料") {
                        KeyValueRow(key: "比賽日期", value: match.datesLabel)
                        KeyValueRow(key: "比賽地點", value: match.location)
                        KeyValueRow(key: "報名費", value: match.priceHkd == 0 ? "免費" : "HK$\(match.priceHkd)")
                        KeyValueRow(key: "參賽年齡", value: match.ageLabel)
                    }
                    InfoCard(title: "比賽介紹") {
                        Text("「\(match.title)」由 \(match.orgName) 主辦，鼓勵小朋友喺輕鬆環境下展現所學，享受與同齡伙伴交流嘅過程。（本地示範內容）")
                            .refFont(.s14).foregroundColor(RefColor.ink).lineSpacing(4)
                    }
                    InfoCard(title: "報名須知") {
                        Text("1. 參賽者須由家長或監護人代為報名。").refFont(.s14).foregroundColor(RefColor.inkSecondary)
                        Text("2. 報名成功後可於「我的活動和比賽」查看電子票券。").refFont(.s14).foregroundColor(RefColor.inkSecondary)
                        Text("3. 比賽當日請攜帶有效身份證明文件副本。").refFont(.s14).foregroundColor(RefColor.inkSecondary)
                    }
                    if !isOpen {
                        VStack(spacing: 12) {
                            HStack {
                                Image(systemName: "clock.badge.xmark").font(.system(size: 20)).foregroundColor(RefColor.inkSecondary)
                                Text("報名已結束").refFont(.s16, .semibold).foregroundColor(RefColor.inkSecondary)
                                Spacer()
                            }
                            .padding(14).background(RefColor.coolChipBg).clipShape(RoundedRectangle(cornerRadius: RefRadius.inner))
                            AaPrimaryButton(title: "返回比賽列表") { store.push("/proto/matches") }
                        }
                    }
                }
                .padding(16)
            }
            .scrollBounceBehavior(.basedOnSize)

            if isOpen {
                DetailFooter {
                    Button { store.showToast("示範：致電 \(match.orgName) 查詢") } label: {
                        Text("致電").refFont(.s14, .semibold).foregroundColor(RefColor.accentText)
                            .frame(width: 64, height: 48).background(RefColor.peachSoft).clipShape(Capsule())
                    }
                    Button { store.showToast("已開啟查詢訊息框（示範）") } label: {
                        Text("查詢").refFont(.s14, .semibold).foregroundColor(RefColor.accentText)
                            .frame(width: 64, height: 48).background(RefColor.peachSoft).clipShape(Capsule())
                    }
                    AaPrimaryButton(title: "報名") { store.push("/proto/matches/\(match.id)/enroll") }
                }
            }
        }
        .background(RefColor.pageBg)
    }

    private func setStateParam(_ val: String) {
        var p = route.params
        p["state"] = val
        store.updateCurrentParams(p)
    }
}

struct EnrollmentView: View {
    @EnvironmentObject var store: AppStore
    let route: RouteItem

    @State private var step: Int
    @State private var quantities: [Int] = [1, 0, 0]
    @State private var selectedChildIds: Set<String>
    @State private var extraNames: [String] = []
    @State private var selectedExtras: Set<String> = []
    @State private var payMethod: String = "信用卡（示範）"
    @State private var createdOrderId: String = ""
    @State private var showBreakdown = false
    @State private var showAddParticipant = false
    @State private var newParticipantName = ""

    private var contextKind: String {
        if route.path.hasPrefix("/proto/matches/") { return "match" }
        if route.path.hasPrefix("/proto/courses/") { return "course" }
        return "play"
    }

    private var hostTitle: String {
        if contextKind == "match" {
            let id = routeSegment(after: "/proto/matches/")
            return FakeData.matches.first(where: { $0.id == id })?.title ?? FakeData.matches[0].title
        }
        if contextKind == "course" {
            let parts = route.path.split(separator: "/").map(String.init)
            let id = parts.count >= 4 ? parts[3] : "cs1"
            let c = FakeData.courses.first(where: { $0.id == id }) ?? FakeData.courses[0]
            return c.title
        }
        let id = routeSegment(after: "/proto/play/")
        return FakeData.activities.first(where: { $0.id == id })?.title ?? FakeData.activities[0].title
    }

    private var options: [EnrolloptionsItem] {
        if contextKind == "course" {
            let parts = route.path.split(separator: "/").map(String.init)
            let id = parts.count >= 4 ? parts[3] : "cs1"
            let c = FakeData.courses.first(where: { $0.id == id }) ?? FakeData.courses[0]
            return [
                EnrolloptionsItem(id: "c1", label: "正價課程（\(c.lessonCount)節）", unitPriceHkd: c.priceHkd),
                EnrolloptionsItem(id: "c2", label: "二人同行優惠", unitPriceHkd: max(c.priceHkd - 80, 100)),
                EnrolloptionsItem(id: "c3", label: "三人同行優惠", unitPriceHkd: max(c.priceHkd - 120, 100))
            ]
        }
        return FakeData.enrollOptions
    }

    private func routeSegment(after prefix: String) -> String {
        route.path.replacingOccurrences(of: prefix, with: "").split(separator: "/").first.map(String.init) ?? ""
    }

    init(route: RouteItem) {
        self.route = route
        switch route.params["step"] {
        case "participants": _step = State(initialValue: 1)
        case "pay": _step = State(initialValue: 2)
        case "done": _step = State(initialValue: 3)
        default: _step = State(initialValue: 0)
        }
        _selectedChildIds = State(initialValue: [FakeData.children.first?.id ?? "c1"])
    }

    private var totalQty: Int { zip(options.indices, quantities).reduce(0) { $0 + $1.0 } }

    private var totalAmount: Int {
        zip(options, quantities).reduce(0) { $0 + $1.0.unitPriceHkd * $1.1 }
    }

    private var selectedParticipantNames: [String] {
        let childNames = store.children.filter { selectedChildIds.contains($0.id) }.map { $0.name }
        return childNames + extraNames.filter { selectedExtras.contains($0) }
    }

    private var participantCount: Int { selectedParticipantNames.count }

    private var effectiveOrderId: String {
        createdOrderId.isEmpty ? (store.orders.first?.id ?? "ord1") : createdOrderId
    }

    private var effectiveOrder: OrdersItem {
        store.orders.first(where: { $0.id == effectiveOrderId }) ?? store.orders[0]
    }

    var body: some View {
        VStack(spacing: 0) {
            TopBarPlain(title: "活動／比賽報名")
            if step < 3 {
                HStack(spacing: 0) {
                    stepBadge(0, "1 項目")
                    stepLine(done: step > 0)
                    stepBadge(1, "2 參賽者")
                    stepLine(done: step > 1)
                    stepBadge(2, "3 支付")
                }
                .padding(.horizontal, 28).padding(.vertical, 10)
            }

            ScrollView {
                VStack(alignment: .leading, spacing: 14) {
                    if step == 3 {
                        doneView
                    } else if step == 0 {
                        itemsStepView
                    } else if step == 1 {
                        participantsStepView
                    } else {
                        payStepView
                    }
                }
                .padding(16)
            }
            .scrollBounceBehavior(.basedOnSize)

            if step < 3 {
                DetailFooter {
                    if step == 0 {
                        VStack(alignment: .leading, spacing: 2) {
                            Text("合共").refFont(.s11).foregroundColor(RefColor.inkSecondary)
                            Text("HK$\(totalAmount)").refFont(.s20, .bold).foregroundColor(RefColor.accentText)
                        }
                        Spacer()
                        AaPrimaryButton(title: "下一步", isEnabled: totalQty > 0) { step = 1 }.frame(maxWidth: 200)
                    } else if step == 1 {
                        Button { showBreakdown = true } label: {
                            Text("明細").refFont(.s16, .semibold).foregroundColor(RefColor.accentText)
                                .frame(width: 88, height: 48).background(RefColor.peachActionBg).clipShape(Capsule())
                        }
                        AaPrimaryButton(title: "前往支付", isEnabled: participantCount > 0) { step = 2 }
                    } else {
                        Button { step = 1 } label: {
                            Text("上一步").refFont(.s14, .semibold).foregroundColor(RefColor.accentText)
                                .frame(width: 88, height: 48).background(RefColor.peachSoft).clipShape(Capsule())
                        }
                        AaPrimaryButton(title: "確認支付 HK$\(totalAmount)") { confirmPayment() }
                    }
                }
            }
        }
        .background(RefColor.pageBg)
        .sheet(isPresented: $showBreakdown) {
            SheetPanel(title: "報名明細") {
                Text(hostTitle).refFont(.s14, .semibold).foregroundColor(RefColor.ink)
                ForEach(Array(options.enumerated()), id: \.offset) { idx, opt in
                    if idx < quantities.count && quantities[idx] > 0 {
                        HStack {
                            Text("\(opt.label) × \(quantities[idx])").refFont(.s14).foregroundColor(RefColor.ink)
                            Spacer()
                            Text("HK$\(opt.unitPriceHkd * quantities[idx])").refFont(.s14, .medium).foregroundColor(RefColor.ink)
                        }
                    }
                }
                DashedLine(color: RefColor.hairlineCool)
                KeyValueRow(key: "參賽者人數", value: "\(participantCount) 位（\(selectedParticipantNames.joined(separator: "、"))）")
                KeyValueRow(key: "總金額", value: "HK$\(totalAmount)", valueColor: RefColor.accentText)
            }
        }
        .sheet(isPresented: $showAddParticipant) {
            SheetPanel(title: "新增參賽者（本場報名）") {
                Text("輸入參賽者稱呼，會即時加入今次選擇名單：").refFont(.s14).foregroundColor(RefColor.inkSecondary)
                TextField("例如：表妹彤彤", text: $newParticipantName)
                    .refFont(.s16).padding(12).background(RefColor.inputBg)
                    .clipShape(RoundedRectangle(cornerRadius: RefRadius.field))
                AaPrimaryButton(title: "加入參賽者", isEnabled: !newParticipantName.trimmingCharacters(in: .whitespaces).isEmpty) {
                    let n = newParticipantName.trimmingCharacters(in: .whitespaces)
                    extraNames.append(n)
                    selectedExtras.insert(n)
                    newParticipantName = ""
                    showAddParticipant = false
                }
            }
        }
    }

    private func stepBadge(_ idx: Int, _ label: String) -> some View {
        VStack(spacing: 4) {
            ZStack {
                Circle().fill(step >= idx ? RefColor.ctaStart : RefColor.coolChipBg).frame(width: 28, height: 28)
                Text("\(idx + 1)").refFont(.s14, .bold).foregroundColor(step >= idx ? RefColor.white : RefColor.inkSecondary)
            }
            Text(label).refFont(.s11, step == idx ? .semibold : .regular).foregroundColor(step == idx ? RefColor.accentText : RefColor.inkSecondary)
        }
        .frame(width: 76)
    }

    private func stepLine(done: Bool) -> some View {
        Rectangle().fill(done ? RefColor.ctaStart : RefColor.hairlineCool).frame(height: 2).frame(maxWidth: .infinity).padding(.bottom, 20)
    }

    private var itemsStepView: some View {
        VStack(alignment: .leading, spacing: 14) {
            InfoCard(title: hostTitle) {
                Text("請選擇報名項目數量（第 1 步：報名項目）").refFont(.s13).foregroundColor(RefColor.inkSecondary)
            }
            ForEach(Array(options.enumerated()), id: \.offset) { idx, opt in
                InfoCard {
                    HStack(spacing: 12) {
                        VStack(alignment: .leading, spacing: 4) {
                            Text(opt.label).refFont(.s16, .semibold).foregroundColor(RefColor.ink)
                            Text("HK$\(opt.unitPriceHkd) / 份").refFont(.s13).foregroundColor(RefColor.inkSecondary)
                        }
                        Spacer()
                        HStack(spacing: 12) {
                            Button {
                                if idx < quantities.count { quantities[idx] = max(0, quantities[idx] - 1) }
                            } label: {
                                Text("−").refFont(.s20, .semibold).foregroundColor(quantities[idx] > 0 ? RefColor.accentText : RefColor.tabInactive)
                                    .frame(width: 32, height: 32).background(RefColor.peachSoft).clipShape(Circle())
                            }
                            Text("\(idx < quantities.count ? quantities[idx] : 0)").refFont(.s18, .semibold).foregroundColor(RefColor.ink).frame(minWidth: 22)
                            Button {
                                if idx < quantities.count { quantities[idx] = min(10, quantities[idx] + 1) }
                            } label: {
                                Text("+").refFont(.s20, .semibold).foregroundColor(RefColor.accentText)
                                    .frame(width: 32, height: 32).background(RefColor.peachActionBg).clipShape(Circle())
                            }
                        }
                    }
                }
            }
        }
    }

    private var participantsStepView: some View {
        VStack(alignment: .leading, spacing: 14) {
            InfoCard(title: "選擇參賽者（已選 \(participantCount) 位參賽者）") {
                Text("請核對參賽者名單，必須至少選擇 1 位才可前往支付。").refFont(.s13).foregroundColor(RefColor.inkSecondary)
            }
            ForEach(store.children, id: \.id) { c in
                let isSel = selectedChildIds.contains(c.id)
                Button {
                    if isSel { selectedChildIds.remove(c.id) } else { selectedChildIds.insert(c.id) }
                } label: {
                    HStack(spacing: 12) {
                        InitialDisc(text: c.name, size: 44, bg: RefColor.tint(named: c.tint), ink: RefColor.tintInk(named: c.tint))
                        VStack(alignment: .leading, spacing: 3) {
                            Text(c.name).refFont(.s16, .semibold).foregroundColor(RefColor.ink)
                            Text(c.ageLabel).refFont(.s12).foregroundColor(RefColor.inkSecondary)
                        }
                        Spacer()
                        Image(systemName: isSel ? "checkmark.circle.fill" : "circle").font(.system(size: 22)).foregroundColor(isSel ? RefColor.ctaStart : RefColor.chipPlainBorder)
                    }
                    .padding(14).cardStyle(radius: RefRadius.card, border: isSel ? RefColor.chipSelectedBorder : RefColor.hairlineCool)
                }
                .buttonStyle(.plain)
            }
            ForEach(extraNames, id: \.self) { name in
                let isSel = selectedExtras.contains(name)
                Button {
                    if isSel { selectedExtras.remove(name) } else { selectedExtras.insert(name) }
                } label: {
                    HStack {
                        Text(name).refFont(.s16, .semibold).foregroundColor(RefColor.ink)
                        Spacer()
                        Image(systemName: isSel ? "checkmark.circle.fill" : "circle").font(.system(size: 22)).foregroundColor(isSel ? RefColor.ctaStart : RefColor.chipPlainBorder)
                    }
                    .padding(14).cardStyle(radius: RefRadius.card)
                }
                .buttonStyle(.plain)
            }
            Button { showAddParticipant = true } label: {
                Text("＋ 新增參賽者").refFont(.s14, .semibold).foregroundColor(RefColor.accentText)
                    .frame(maxWidth: .infinity).padding(.vertical, 14)
                    .overlay(RoundedRectangle(cornerRadius: RefRadius.card).stroke(style: StrokeStyle(lineWidth: 1, dash: [4, 3])).foregroundColor(RefColor.chipSelectedBorder))
            }
            .buttonStyle(.plain)
            Button { showBreakdown = true } label: {
                Text("查看費用明細").refFont(.s14, .semibold).foregroundColor(RefColor.accentText).frame(maxWidth: .infinity, alignment: .center)
            }
        }
    }

    private var payStepView: some View {
        VStack(alignment: .leading, spacing: 14) {
            InfoCard(title: "確認訂單") {
                Text(hostTitle).refFont(.s16, .semibold).foregroundColor(RefColor.ink)
                ForEach(Array(options.enumerated()), id: \.offset) { idx, opt in
                    if idx < quantities.count && quantities[idx] > 0 {
                        KeyValueRow(key: "\(opt.label) × \(quantities[idx])", value: "HK$\(opt.unitPriceHkd * quantities[idx])")
                    }
                }
                KeyValueRow(key: "參賽者（\(participantCount) 位）", value: selectedParticipantNames.joined(separator: "、"))
                DashedLine(color: RefColor.hairlineCool)
                KeyValueRow(key: "應付金額", value: "HK$\(totalAmount)", valueColor: RefColor.accentText)
            }
            InfoCard(title: "支付方式（模擬，不會扣款）") {
                ForEach(["信用卡（示範）", "PayMe（示範）", "八達通（示範）"], id: \.self) { m in
                    FilterOptionRow(label: m, selected: payMethod == m) { payMethod = m }
                }
            }
        }
    }

    private var doneView: some View {
        VStack(alignment: .leading, spacing: 16) {
            VStack(spacing: 10) {
                Image(systemName: "checkmark.circle.fill").font(.system(size: 56)).foregroundColor(RefColor.liveRing)
                Text("支付成功").refFont(.s28, .bold).foregroundColor(RefColor.ink)
                Text("已建立示範訂單，唔會產生任何真實扣款").refFont(.s14).foregroundColor(RefColor.inkSecondary)
            }
            .frame(maxWidth: .infinity).padding(.vertical, 24).cardStyle(radius: RefRadius.group)

            InfoCard(title: "訂單摘要") {
                KeyValueRow(key: "項目", value: hostTitle)
                KeyValueRow(key: "訂單編號", value: effectiveOrder.id)
                KeyValueRow(key: "金額", value: "HK$\(effectiveOrder.amountHkd)")
                KeyValueRow(key: "票券狀態", value: "待使用（示範 QR 已生成）", valueColor: RefColor.successInk)
            }

            VStack(spacing: 12) {
                AaPrimaryButton(title: "查看訂單") { store.push("/proto/matches/orders/\(effectiveOrder.id)") }
                Button { store.goTab("/proto/home") } label: {
                    Text("返回首頁").refFont(.s16, .bold).foregroundColor(RefColor.accentText)
                        .frame(maxWidth: .infinity).frame(height: 48).background(RefColor.peachActionBg).clipShape(Capsule())
                }
            }
        }
    }

    private func confirmPayment() {
        let qty = max(totalQty, 1)
        let venue = contextKind == "match" ? (FakeData.matches.first(where: { hostTitle == $0.title })?.location ?? "比賽場地") : "活動場地（示範）"
        let order = store.createOrder(title: hostTitle, amountHkd: max(totalAmount, 1), qty: qty, venue: venue)
        createdOrderId = order.id
        step = 3
    }
}

struct MockQRView: View {
    let seedCode: String
    let isValid: Bool

    private let n = 21

    private func cellFilled(_ r: Int, _ c: Int) -> Bool {
        // 3 finder patterns
        let corners = [(0, 0), (0, 14), (14, 0)]
        for (cr, cc) in corners {
            if r >= cr && r < cr + 7 && c >= cc && c < cc + 7 {
                let dr = r - cr, dc = c - cc
                let border = dr == 0 || dr == 6 || dc == 0 || dc == 6
                let inner = (2...4).contains(dr) && (2...4).contains(dc)
                return border || inner
            }
        }
        if (8..<13).contains(r) && (8..<13).contains(c) {
            return r == 10 || c == 10
        }
        var h = UInt64(abs((seedCode as NSString).hash)) &+ UInt64(r * 31 + c * 17 + 101)
        h = h &* 6364136223846793005 &+ 1442695040888963407
        return ((h >> 33) & 1) == 1
    }

    var body: some View {
        VStack(spacing: 8) {
            ZStack {
                RoundedRectangle(cornerRadius: 16).fill(RefColor.white).frame(width: 204, height: 204)
                Canvas { context, size in
                    let cell: CGFloat = 176 / CGFloat(n)
                    let originX = (size.width - cell * CGFloat(n)) / 2
                    let originY = (size.height - cell * CGFloat(n)) / 2
                    let color: GraphicsContext.Shading = .color(isValid ? RefColor.ink : RefColor.tabInactive.opacity(0.45))
                    for r in 0..<n {
                        for c in 0..<n where cellFilled(r, c) {
                            let rect = CGRect(x: originX + CGFloat(c) * cell + 0.4, y: originY + CGFloat(r) * cell + 0.4, width: cell - 0.8, height: cell - 0.8)
                            context.fill(Path(roundedRect: rect, cornerRadius: 1), with: color)
                        }
                    }
                }
                .frame(width: 204, height: 204)
                if !isValid {
                    Text(isValid ? "" : "已失效")
                        .refFont(.s22, .bold).foregroundColor(RefColor.danger)
                        .padding(.horizontal, 14).padding(.vertical, 6)
                        .background(RefColor.white.opacity(0.92))
                        .clipShape(RoundedRectangle(cornerRadius: 8))
                        .rotationEffect(.degrees(-14))
                }
            }
            Text("示範 QR").refFont(.s12).foregroundColor(RefColor.inkSecondary)
        }
    }
}

struct OrderDetailView: View {
    @EnvironmentObject var store: AppStore
    let orderId: String
    @State private var previewState: String

    init(orderId: String) {
        self.orderId = orderId
        let found = FakeData.orders.first(where: { $0.id == orderId }) ?? FakeData.orders[0]
        _previewState = State(initialValue: found.voucherState)
    }

    private var order: OrdersItem {
        store.orders.first(where: { $0.id == orderId }) ?? store.orders[0]
    }

    private func statusLookFor(_ s: String) -> (String, Color, Color) {
        switch s {
        case "used": return ("已核銷", RefColor.successSoft, RefColor.successInk)
        case "expired": return ("已過期", RefColor.coolChipBg, RefColor.inkSecondary)
        default: return ("待使用", RefColor.chipSelectedBg, RefColor.chipSelectedText)
        }
    }

    var body: some View {
        let look = statusLookFor(previewState)
        VStack(spacing: 0) {
            TopBarPlain(title: "訂單詳情")
            ScrollView {
                VStack(alignment: .leading, spacing: 14) {
                    InfoCard {
                        Text("狀態預覽（只改變預覽顯示，不改變訂單資料）").refFont(.s12).foregroundColor(RefColor.inkSecondary)
                        HStack(spacing: 8) {
                            PillChip(title: "待使用", selected: previewState == "unused") { previewState = "unused" }
                            PillChip(title: "已核銷", selected: previewState == "used", selectedBg: RefColor.successSoft, selectedInk: RefColor.successInk, selectedBorder: RefColor.liveRing) { previewState = "used" }
                            PillChip(title: "已過期", selected: previewState == "expired", selectedBg: RefColor.coolChipBg, selectedInk: RefColor.ink, selectedBorder: RefColor.tabInactive) { previewState = "expired" }
                        }
                    }

                    VStack(spacing: 14) {
                        HStack {
                            Text(order.title).refFont(.s16, .semibold).foregroundColor(RefColor.ink).lineLimit(1)
                            Spacer()
                            StatusPill(text: look.0, bg: look.1, ink: look.2)
                        }
                        MockQRView(seedCode: order.codeLast4, isValid: previewState == "unused")
                            .frame(maxWidth: .infinity)
                        Text("券碼：**** \(order.codeLast4)").refFont(.s18, .bold).foregroundColor(RefColor.ink)
                    }
                    .padding(20)
                    .frame(maxWidth: .infinity)
                    .cardStyle(radius: RefRadius.group)

                    InfoCard(title: "訂單資料") {
                        KeyValueRow(key: "訂單編號", value: order.id)
                        KeyValueRow(key: "日期時間", value: order.dateLabel)
                        KeyValueRow(key: "地點", value: order.venue)
                        KeyValueRow(key: "數量", value: "\(order.qty) 張")
                        KeyValueRow(key: "金額", value: "HK$\(order.amountHkd)", valueColor: RefColor.accentText)
                    }

                    HStack(spacing: 12) {
                        Button { store.showToast("示範：已通知客服查詢訂單 \(order.id)") } label: {
                            Text("聯絡客服").refFont(.s16, .semibold).foregroundColor(RefColor.accentText)
                                .frame(maxWidth: .infinity).frame(height: 48).background(RefColor.peachActionBg).clipShape(Capsule())
                        }
                        Button { store.push("/proto/matches/mine") } label: {
                            Text("我的活動和比賽").refFont(.s16, .semibold).foregroundColor(RefColor.accentText)
                                .frame(maxWidth: .infinity).frame(height: 48).cardStyle(radius: RefRadius.pill)
                        }
                    }
                }
                .padding(16)
            }
            .scrollBounceBehavior(.basedOnSize)
        }
        .background(RefColor.pageBg)
    }
}

struct MineOrdersView: View {
    @EnvironmentObject var store: AppStore
    @State private var tab = "全部"

    private let tabs = ["全部", "待使用", "已完成", "已失效", "售後中"]

    private func statusOf(_ o: OrdersItem) -> String {
        switch o.voucherState {
        case "unused": return "待使用"
        case "used": return "已完成"
        default: return "已失效"
        }
    }

    private var filtered: [OrdersItem] {
        if tab == "全部" { return store.orders }
        if tab == "售後中" { return [] }
        return store.orders.filter { statusOf($0) == tab }
    }

    var body: some View {
        VStack(spacing: 0) {
            TopBarPlain(title: "我的活動和比賽")
            ScrollView(.horizontal, showsIndicators: false) {
                HStack(spacing: 8) {
                    ForEach(tabs, id: \.self) { t in PillChip(title: t, selected: tab == t) { tab = t } }
                }
                .padding(.horizontal, 16)
            }
            .padding(.vertical, 8).background(RefColor.pageBg)

            ScrollView {
                VStack(spacing: 12) {
                    Button { store.push("/proto/matches/mine/certs") } label: {
                        HStack {
                            Image(systemName: "star.circle.fill").font(.system(size: 20)).foregroundColor(RefColor.accentText)
                            Text("查看我的證書記錄").refFont(.s14, .semibold).foregroundColor(RefColor.ink)
                            Spacer()
                            Image(systemName: "chevron.right").font(.system(size: 13)).foregroundColor(RefColor.tabInactive)
                        }
                        .padding(14).cardStyle(radius: RefRadius.card)
                    }
                    .buttonStyle(.plain)

                    if filtered.isEmpty {
                        EmptyStateCard(title: "「\(tab)」暫無記錄", subtitle: "完成報名或核銷後，訂單會按狀態分類顯示。")
                    }
                    ForEach(filtered, id: \.id) { o in
                        let st = statusOf(o)
                        Button { store.push("/proto/matches/orders/\(o.id)") } label: {
                            VStack(alignment: .leading, spacing: 8) {
                                HStack {
                                    Text(o.dateLabel).refFont(.s12).foregroundColor(RefColor.inkSecondary)
                                    Spacer()
                                    Group {
                                        switch st {
                                        case "待使用": StatusPill(text: st, bg: RefColor.chipSelectedBg, ink: RefColor.chipSelectedText)
                                        case "已完成": StatusPill(text: st, bg: RefColor.successSoft, ink: RefColor.successInk)
                                        case "已失效": StatusPill(text: st, bg: RefColor.coolChipBg, ink: RefColor.inkSecondary)
                                        default: StatusPill(text: st, bg: RefColor.lavenderSoft, ink: RefColor.scriptPurple)
                                        }
                                    }
                                }
                                Text(o.title).refFont(.s16, .semibold).foregroundColor(RefColor.ink).lineLimit(2)
                                HStack {
                                    Text("HK$\(o.amountHkd)・\(o.qty) 張").refFont(.s14, .semibold).foregroundColor(RefColor.accentText)
                                    Spacer()
                                    Text("查看票券 ›").refFont(.s12, .medium).foregroundColor(RefColor.inkSecondary)
                                }
                            }
                            .padding(14).cardStyle(radius: RefRadius.card)
                        }
                        .buttonStyle(.plain)
                    }
                }
                .padding(16)
            }
            .scrollBounceBehavior(.basedOnSize)
        }
        .background(RefColor.pageBg)
    }
}

struct CertsListView: View {
    @EnvironmentObject var store: AppStore

    var body: some View {
        VStack(spacing: 0) {
            TopBarPlain(title: "證書記錄")
            ScrollView {
                VStack(spacing: 12) {
                    ForEach(store.certificates, id: \.id) { c in
                        Button { store.push("/proto/matches/mine/certs/\(c.id)") } label: {
                            HStack(spacing: 12) {
                                ZStack {
                                    Circle().fill(RefColor.plannedSoft).frame(width: 44, height: 44)
                                    Image(systemName: "star.fill").font(.system(size: 20)).foregroundColor(RefColor.plannedRing)
                                }
                                VStack(alignment: .leading, spacing: 4) {
                                    Text(c.title).refFont(.s16, .semibold).foregroundColor(RefColor.ink).lineLimit(2)
                                    Text("\(c.tierLabel)・\(c.dateLabel)").refFont(.s12).foregroundColor(RefColor.inkSecondary)
                                }
                                Spacer()
                                StatusPill(text: c.claimState == "claimed" ? "已領取" : "待領取",
                                           bg: c.claimState == "claimed" ? RefColor.successSoft : RefColor.chipSelectedBg,
                                           ink: c.claimState == "claimed" ? RefColor.successInk : RefColor.chipSelectedText)
                            }
                            .padding(14).cardStyle(radius: RefRadius.card)
                        }
                        .buttonStyle(.plain)
                    }
                }
                .padding(16)
            }
            .scrollBounceBehavior(.basedOnSize)
        }
        .background(RefColor.pageBg)
    }
}

struct CertDetailView: View {
    @EnvironmentObject var store: AppStore
    let certId: String

    private var cert: CertificatesItem {
        store.certificates.first(where: { $0.id == certId }) ?? store.certificates[0]
    }

    var body: some View {
        VStack(spacing: 0) {
            TopBarPlain(title: "證書詳情")
            ScrollView {
                VStack(alignment: .leading, spacing: 16) {
                    VStack(spacing: 12) {
                        ZStack {
                            Circle().stroke(RefColor.plannedRing, lineWidth: 3).frame(width: 76, height: 76)
                            Image(systemName: "star.fill").font(.system(size: 32)).foregroundColor(RefColor.plannedRing)
                        }
                        .padding(.top, 8)
                        Text("Aimeee 成就證書").refFont(.s14, .semibold).foregroundColor(RefColor.inkSecondary)
                        Text(cert.title).refFont(.s22, .bold).foregroundColor(RefColor.ink).multilineTextAlignment(.center)
                        Text(cert.tierLabel).refFont(.s18, .semibold).foregroundColor(RefColor.accentText)
                        Text("頒發日期：\(cert.dateLabel)").refFont(.s13).foregroundColor(RefColor.inkSecondary)
                        StatusPill(text: cert.claimState == "claimed" ? "已領取" : "待領取",
                                   bg: cert.claimState == "claimed" ? RefColor.successSoft : RefColor.chipSelectedBg,
                                   ink: cert.claimState == "claimed" ? RefColor.successInk : RefColor.chipSelectedText)
                    }
                    .padding(24)
                    .frame(maxWidth: .infinity)
                    .background(RefColor.card)
                    .clipShape(RoundedRectangle(cornerRadius: RefRadius.group, style: .continuous))
                    .overlay(RoundedRectangle(cornerRadius: RefRadius.group).stroke(RefColor.plannedRing.opacity(0.5), lineWidth: 2))
                    .padding(6)
                    .background(RefColor.peachSoft)
                    .clipShape(RoundedRectangle(cornerRadius: 30))

                    VStack(spacing: 12) {
                        if cert.claimState != "claimed" {
                            AaPrimaryButton(title: "領取證書") {
                                store.redeemCertificate(cert.id)
                                store.showToast("已領取證書（已更新狀態）")
                            }
                        }
                        Button { store.showToast("已準備儲存（示範）") } label: {
                            Text("保存證書").refFont(.s16, .bold).foregroundColor(RefColor.accentText)
                                .frame(maxWidth: .infinity).frame(height: 48).background(RefColor.peachActionBg).clipShape(Capsule())
                        }
                    }
                }
                .padding(16)
            }
        }
        .background(RefColor.pageBg)
    }
}
