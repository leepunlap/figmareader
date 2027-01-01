import SwiftUI

struct FamilyMembersView: View {
    @EnvironmentObject var store: AppStore

    var body: some View {
        VStack(spacing: 0) {
            TopBarPlain(title: "家庭成員")
            ScrollView {
                VStack(spacing: 12) {
                    InfoCard {
                        HStack(spacing: 12) {
                            InitialDisc(text: "A", size: 48, bg: RefColor.peachActionBg, ink: RefColor.accentText)
                            VStack(alignment: .leading, spacing: 4) {
                                Text(store.userName).refFont(.s16, .semibold).foregroundColor(RefColor.ink)
                                StatusPill(text: "家長・本人", bg: RefColor.chipSelectedBg, ink: RefColor.chipSelectedText)
                            }
                            Spacer()
                        }
                    }
                    Text("小朋友（\(store.children.filter { $0.isHousehold }.count)）").refFont(.s16, .semibold).foregroundColor(RefColor.ink).padding(.top, 4)
                    ForEach(store.children.filter { $0.isHousehold }, id: \.id) { c in
                        Button { store.push("/proto/me/children/\(c.id)") } label: {
                            HStack(spacing: 12) {
                                InitialDisc(text: c.name, size: 48, bg: RefColor.tint(named: c.tint), ink: RefColor.tintInk(named: c.tint))
                                VStack(alignment: .leading, spacing: 4) {
                                    Text(c.name).refFont(.s16, .semibold).foregroundColor(RefColor.ink)
                                    Text(c.ageLabel).refFont(.s12).foregroundColor(RefColor.inkSecondary)
                                }
                                Spacer()
                                StatusPill(text: "家庭成員", bg: RefColor.mintSoft, ink: RefColor.liveInk)
                            }
                            .padding(14).cardStyle(radius: RefRadius.card)
                        }
                        .buttonStyle(.plain)
                    }
                    InfoCard {
                        HStack(spacing: 12) {
                            InitialDisc(text: "S", size: 48, bg: RefColor.lavenderCard, ink: RefColor.scriptPurple)
                            VStack(alignment: .leading, spacing: 4) {
                                Text("Siti").refFont(.s16, .semibold).foregroundColor(RefColor.ink)
                                StatusPill(text: "工人姐姐・照顧者", bg: RefColor.lavenderSoft, ink: RefColor.scriptPurple)
                            }
                            Spacer()
                        }
                    }
                    AaPrimaryButton(title: "＋ 邀請家人") { store.push("/proto/me/family/invite") }
                }
                .padding(16)
            }
        }
        .background(RefColor.pageBg)
    }
}

struct FamilyInviteView: View {
    @EnvironmentObject var store: AppStore
    @State private var role = "伴侶"
    @State private var inviteeName = ""
    @State private var phone = ""
    @State private var generatedLink = false

    private let fakeLink = "https://example.invalid/join/demo123"

    var body: some View {
        VStack(spacing: 0) {
            TopBarPlain(title: "邀請家人")
            ScrollView {
                VStack(alignment: .leading, spacing: 14) {
                    InfoCard(title: "邀請家庭照顧者") {
                        Text("邀請角色").refFont(.s14).foregroundColor(RefColor.inkSecondary)
                        FlowLayout(spacing: 8) {
                            ForEach(["伴侶", "爺爺嫲嫲", "工人姐姐", "其他照顧者"], id: \.self) { r in
                                PillChip(title: r, selected: role == r) { role = r }
                            }
                        }
                        Text("稱呼（可選）").refFont(.s13).foregroundColor(RefColor.inkSecondary)
                        TextField("例如：爸爸、陳生", text: $inviteeName).refFont(.s14).padding(12).background(RefColor.inputBg).clipShape(RoundedRectangle(cornerRadius: RefRadius.field))
                        Text("電話號碼（可選，示範用途）").refFont(.s13).foregroundColor(RefColor.inkSecondary)
                        TextField("+852 9XXX XXXX", text: $phone).refFont(.s14).keyboardType(.phonePad).padding(12).background(RefColor.inputBg).clipShape(RoundedRectangle(cornerRadius: RefRadius.field))
                        AaPrimaryButton(title: "產生邀請連結") { generatedLink = true }
                    }
                    if generatedLink {
                        InfoCard(title: "邀請連結已產生（本地假連結）") {
                            Text("\(role)\(inviteeName.isEmpty ? "" : "・" + inviteeName)").refFont(.s14).foregroundColor(RefColor.inkSecondary)
                            Text(fakeLink).refFont(.s14, .medium).foregroundColor(RefColor.accentText).textSelection(.enabled)
                            Button { store.showToast("已複製邀請連結（示範）") } label: {
                                Text("複製連結").refFont(.s14, .semibold).foregroundColor(RefColor.white)
                                    .frame(maxWidth: .infinity).frame(height: 42).background(RefColor.accentText).clipShape(Capsule())
                            }
                        }
                    }
                    Text("呢度係邀請加入家庭檔案嘅連結；米星好友推薦請用 Me 選單嘅「邀請好友」。")
                        .refFont(.s12).foregroundColor(RefColor.inkSecondary)
                }
                .padding(16)
            }
        }
        .background(RefColor.pageBg)
    }
}

struct InviteView: View {
    @EnvironmentObject var store: AppStore
    @State private var copied = false

    var body: some View {
        VStack(spacing: 0) {
            TopBarPlain(title: "邀請好友")
            ScrollView {
                VStack(spacing: 16) {
                    VStack(spacing: 12) {
                        Text("叫埋朋友一齊玩 Aimeee").refFont(.s22, .bold).foregroundColor(RefColor.white)
                        Text("好友登記後，你同好友各得米星獎勵").refFont(.s14).foregroundColor(RefColor.white)
                        refImage("vip_art").resizable().scaledToFit().frame(width: 140, height: 96)
                    }
                    .padding(20).frame(maxWidth: .infinity)
                    .background(RefColor.heroGradient)
                    .clipShape(RoundedRectangle(cornerRadius: RefRadius.group))

                    InfoCard(title: "你的專屬邀請碼") {
                        Text("DEMO88").refFont(.s34, .bold).foregroundColor(RefColor.accentText).frame(maxWidth: .infinity, alignment: .center)
                        AaPrimaryButton(title: copied ? "已複製 DEMO88 ✓" : "複製邀請碼") {
                            copied = true
                            store.showToast("已複製邀請碼 DEMO88")
                        }
                        Button { store.push("/proto/invite/records") } label: {
                            Text("查看邀請紀錄 ›").refFont(.s14, .semibold).foregroundColor(RefColor.accentText)
                                .frame(maxWidth: .infinity).padding(.top, 6)
                        }
                    }
                }
                .padding(16)
            }
        }
        .background(RefColor.pageBg)
    }
}

struct InviteRecordsView: View {
    private let rows = [("陳小姐", "2026/12/28", "已發放 +100"), ("李先生", "2026/12/20", "已發放 +100"), ("Mandy", "2026/12/12", "已發放 +100")]

    var body: some View {
        VStack(spacing: 0) {
            TopBarPlain(title: "邀請紀錄")
            ScrollView {
                VStack(spacing: 12) {
                    InfoCard(title: "累計邀請獎勵") {
                        Text("+300 米星").refFont(.s28, .bold).foregroundColor(RefColor.accentText)
                    }
                    ForEach(Array(rows.enumerated()), id: \.offset) { _, r in
                        InfoCard {
                            HStack {
                                VStack(alignment: .leading, spacing: 4) {
                                    Text(r.0).refFont(.s16, .semibold).foregroundColor(RefColor.ink)
                                    Text(r.1).refFont(.s12).foregroundColor(RefColor.inkSecondary)
                                }
                                Spacer()
                                StatusPill(text: r.2, bg: RefColor.successSoft, ink: RefColor.successInk)
                            }
                        }
                    }
                }
                .padding(16)
            }
        }
        .background(RefColor.pageBg)
    }
}

struct DocumentsView: View {
    @EnvironmentObject var store: AppStore
    @State private var category = "全部"
    @State private var showAdd = false
    @State private var newTitle = ""
    @State private var newCategory = "證件"

    private var categories: [String] { ["全部"] + store.documents.map { $0.category }.uniqued() }

    private var filtered: [DocumentsItem] {
        category == "全部" ? store.documents : store.documents.filter { $0.category == category }
    }

    var body: some View {
        VStack(spacing: 0) {
            TopBarPlain(title: "我的文件")
            ScrollView(.horizontal, showsIndicators: false) {
                HStack(spacing: 8) {
                    ForEach(categories, id: \.self) { c in PillChip(title: c, selected: category == c) { category = c } }
                }
                .padding(.horizontal, 16)
            }
            .padding(.vertical, 8)

            ScrollView {
                VStack(spacing: 12) {
                    AaPrimaryButton(title: "＋ 新增文件", icon: "plus") { showAdd = true }
                    ForEach(filtered, id: \.id) { d in
                        InfoCard {
                            HStack(spacing: 12) {
                                Image(systemName: "doc.text.fill").font(.system(size: 22)).foregroundColor(RefColor.accentText)
                                VStack(alignment: .leading, spacing: 4) {
                                    Text(d.title).refFont(.s16, .semibold).foregroundColor(RefColor.ink)
                                    Text("\(d.category)・更新於 \(d.updatedLabel)").refFont(.s12).foregroundColor(RefColor.inkSecondary)
                                }
                                Spacer()
                            }
                        }
                    }
                }
                .padding(16)
            }
        }
        .background(RefColor.pageBg)
        .sheet(isPresented: $showAdd) {
            SheetPanel(title: "新增文件") {
                TextField("文件名稱，例如：小朋友護照副本", text: $newTitle).refFont(.s14).padding(12).background(RefColor.inputBg).clipShape(RoundedRectangle(cornerRadius: RefRadius.field))
                HStack(spacing: 8) {
                    ForEach(["證件", "學校文件", "健康記錄"], id: \.self) { c in
                        PillChip(title: c, selected: newCategory == c) { newCategory = c }
                    }
                }
                AaPrimaryButton(title: "儲存文件", isEnabled: !newTitle.trimmingCharacters(in: .whitespaces).isEmpty) {
                    store.documents.append(DocumentsItem(id: "doc-\(store.documents.count + 1)", title: newTitle, category: newCategory, updatedLabel: "2027/01/01"))
                    newTitle = ""
                    showAdd = false
                    store.showToast("已新增文件（示範）")
                }
            }
        }
    }
}

struct ChildrenListView: View {
    @EnvironmentObject var store: AppStore

    var body: some View {
        VStack(spacing: 0) {
            TopBarPlain(title: "孩子檔案")
            ScrollView {
                VStack(spacing: 12) {
                    ForEach(store.children, id: \.id) { c in
                        Button { store.push("/proto/me/children/\(c.id)?tab=basic") } label: {
                            VStack(alignment: .leading, spacing: 8) {
                                HStack {
                                    StatusPill(text: c.isHousehold ? "家庭成員" : "非家庭成員",
                                               bg: c.isHousehold ? RefColor.mintSoft : RefColor.amberBadgeBg,
                                               ink: c.isHousehold ? RefColor.liveInk : RefColor.amberBadgeInk)
                                    Spacer()
                                }
                                HStack(spacing: 12) {
                                    InitialDisc(text: c.name, size: 48, bg: RefColor.tint(named: c.tint), ink: RefColor.tintInk(named: c.tint))
                                    VStack(alignment: .leading, spacing: 4) {
                                        Text(c.name).refFont(.s18, .semibold).foregroundColor(RefColor.ink)
                                        Text(c.ageLabel).refFont(.s13).foregroundColor(RefColor.inkSecondary)
                                        Text(c.stageLabel).refFont(.s12).foregroundColor(RefColor.accentText)
                                    }
                                    Spacer()
                                    Image(systemName: "chevron.right").font(.system(size: 14)).foregroundColor(RefColor.tabInactive)
                                }
                            }
                            .padding(14).cardStyle(radius: RefRadius.card)
                        }
                        .buttonStyle(.plain)
                    }
                    Button { store.push("/proto/me/child") } label: {
                        VStack(spacing: 6) {
                            Text("＋ 添加孩子資料").refFont(.s16, .semibold).foregroundColor(RefColor.accentText)
                            Text("新增生日、階段與基本資料（不會連結外部資料庫）").refFont(.s12).foregroundColor(RefColor.inkSecondary)
                        }
                        .frame(maxWidth: .infinity).padding(20)
                        .background(RefColor.card.opacity(0.5))
                        .clipShape(RoundedRectangle(cornerRadius: RefRadius.card))
                        .overlay(RoundedRectangle(cornerRadius: RefRadius.card).stroke(style: StrokeStyle(lineWidth: 1, dash: [4, 3])).foregroundColor(RefColor.chipSelectedBorder))
                    }
                    .buttonStyle(.plain)
                }
                .padding(16)
            }
        }
        .background(RefColor.pageBg)
    }
}

struct ChildFormView: View {
    @EnvironmentObject var store: AppStore
    let existingChild: ChildrenItem?
    @State private var name: String
    @State private var birthYear: Int
    @State private var gender: String
    @State private var stage: String
    @State private var note = ""

    init(route: RouteItem) {
        let id = route.params["child"] ?? ""
        let found = FakeData.children.first(where: { $0.id == id })
        existingChild = found
        _name = State(initialValue: found?.name ?? "")
        _birthYear = State(initialValue: 2024)
        _gender = State(initialValue: found?.gender ?? "女仔")
        _stage = State(initialValue: found?.stageLabel ?? "幼稚園 K3")
    }

    var body: some View {
        VStack(spacing: 0) {
            TopBarPlain(title: existingChild == nil ? "添加孩子資料" : "編輯孩子資料")
            ScrollView {
                VStack(alignment: .leading, spacing: 14) {
                    InfoCard(title: "基本資料") {
                        Text("名字").refFont(.s14).foregroundColor(RefColor.inkSecondary)
                        TextField("小朋友名字", text: $name).refFont(.s16).padding(12).background(RefColor.inputBg).clipShape(RoundedRectangle(cornerRadius: RefRadius.field))
                        Text("出生年份（預設非 1988）").refFont(.s14).foregroundColor(RefColor.inkSecondary)
                        HStack(spacing: 12) {
                            Button { birthYear = max(2015, birthYear - 1) } label: {
                                Text("−").refFont(.s20, .semibold).foregroundColor(RefColor.accentText).frame(width: 40, height: 40).background(RefColor.peachSoft).clipShape(Circle())
                            }
                            Text("\(birthYear)-03-15").refFont(.s18, .semibold).foregroundColor(RefColor.ink).frame(maxWidth: .infinity, alignment: .center)
                            Button { birthYear = min(2026, birthYear + 1) } label: {
                                Text("+").refFont(.s20, .semibold).foregroundColor(RefColor.accentText).frame(width: 40, height: 40).background(RefColor.peachActionBg).clipShape(Circle())
                            }
                        }
                        Text("性別").refFont(.s14).foregroundColor(RefColor.inkSecondary)
                        HStack(spacing: 12) {
                            ForEach(["女仔", "男仔"], id: \.self) { g in
                                let sel = gender == g
                                Button { gender = g } label: {
                                    HStack {
                                        Image(systemName: g == "女仔" ? "heart.circle" : "star.circle").font(.system(size: 22)).foregroundColor(g == "女仔" ? RefColor.brandPurple : RefColor.brandCoral)
                                        Text(g).refFont(.s16, .semibold).foregroundColor(RefColor.ink)
                                        Spacer()
                                        Image(systemName: sel ? "checkmark.circle.fill" : "circle").font(.system(size: 18)).foregroundColor(sel ? RefColor.ctaStart : RefColor.chipPlainBorder)
                                    }
                                    .padding(12)
                                    .background(sel ? RefColor.lavenderSoft : RefColor.lavenderCard.opacity(0.5))
                                    .clipShape(RoundedRectangle(cornerRadius: RefRadius.inner))
                                    .overlay(RoundedRectangle(cornerRadius: RefRadius.inner).stroke(sel ? RefColor.chipSelectedBorder : RefColor.chipPlainBorder, lineWidth: 1))
                                }
                                .buttonStyle(.plain)
                            }
                        }
                        Text("階段").refFont(.s14).foregroundColor(RefColor.inkSecondary)
                        FlowLayout(spacing: 8) {
                            ForEach(["嬰兒", "幼兒班 PN", "幼稚園 K3", "小學一年級", "小學二年級"], id: \.self) { s in
                                PillChip(title: s, selected: stage == s) { stage = s }
                            }
                        }
                        Text("備註（可選）").refFont(.s14).foregroundColor(RefColor.inkSecondary)
                        TextField("興趣或照顧提示", text: $note).refFont(.s14).padding(12).background(RefColor.inputBg).clipShape(RoundedRectangle(cornerRadius: RefRadius.field))
                    }
                    AaPrimaryButton(title: "儲存孩子資料", isEnabled: !name.trimmingCharacters(in: .whitespaces).isEmpty) {
                        let trimmed = name.trimmingCharacters(in: .whitespaces)
                        if let ex = existingChild, let idx = store.children.firstIndex(where: { $0.id == ex.id }) {
                            store.children[idx].name = trimmed
                            store.children[idx].gender = gender
                            store.children[idx].dobLabel = "\(birthYear)-03-15"
                            store.children[idx].stageLabel = stage
                        } else {
                            _ = store.addChild(name: trimmed, dobLabel: "\(birthYear)-03-15", gender: gender, stageLabel: stage)
                        }
                        store.showToast("已儲存孩子資料")
                                        if store.stack.count > 1 && store.stack[store.stack.count - 2].path == "/proto/me/children" {
                            store.back()
                        } else {
                            store.goTab("/proto/me/children")
                        }
                    }
                }
                .padding(16)
            }
        }
        .background(RefColor.pageBg)
    }
}

struct ChildDetailView: View {
    @EnvironmentObject var store: AppStore
    let child: ChildrenItem
    @State private var tab: String

    init(route: RouteItem) {
        let id = route.params["child"] ?? route.path.split(separator: "/").last.map(String.init) ?? "c1"
        let found = FakeData.children.first(where: { $0.id == id }) ?? FakeData.children[0]
        child = found
        _tab = State(initialValue: route.params["tab"] ?? "basic")
    }

    private func currentChild(in list: [ChildrenItem]) -> ChildrenItem {
        list.first(where: { $0.id == child.id }) ?? child
    }

    var body: some View {
        let c = currentChild(in: store.children)
        VStack(spacing: 0) {
            TopBarPlain(title: "孩子檔案")
            ScrollView {
                VStack(alignment: .leading, spacing: 14) {
                    InfoCard {
                        HStack(spacing: 14) {
                            InitialDisc(text: c.name, size: 56, bg: RefColor.tint(named: c.tint), ink: RefColor.tintInk(named: c.tint))
                            VStack(alignment: .leading, spacing: 4) {
                                Text(c.name).refFont(.s22, .bold).foregroundColor(RefColor.ink)
                                Text(c.ageLabel).refFont(.s14).foregroundColor(RefColor.inkSecondary)
                                StatusPill(text: "資料完整", bg: RefColor.mintSoft, ink: RefColor.liveInk)
                            }
                            Spacer()
                        }
                    }
                    SegmentedTabs(options: [("basic", "基本資料"), ("activities", "報名活動"), ("certificates", "證書記錄")], selected: $tab)
                    if tab == "basic" {
                        InfoCard {
                            KeyValueRow(key: "名字", value: c.name)
                            KeyValueRow(key: "出生日期", value: c.dobLabel)
                            KeyValueRow(key: "性別", value: c.gender)
                            KeyValueRow(key: "階段", value: c.stageLabel)
                            KeyValueRow(key: "家庭身份", value: c.isHousehold ? "家庭成員" : "非家庭成員")
                        }
                    } else if tab == "activities" {
                        InfoCard(title: "報名活動") {
                            Text("以下為本地示範訂單，並列標註小朋友 \(c.name)。").refFont(.s12).foregroundColor(RefColor.inkSecondary)
                            ForEach(store.orders, id: \.id) { o in
                                VStack(alignment: .leading, spacing: 4) {
                                    KeyValueRow(key: o.title, value: "HK$\(o.amountHkd)")
                                    Text("報名小朋友：\(c.name)・\(o.dateLabel)").refFont(.s12).foregroundColor(RefColor.inkSecondary)
                                }
                                .padding(10).background(RefColor.peachSoft).clipShape(RoundedRectangle(cornerRadius: RefRadius.small))
                            }
                        }
                    } else {
                        InfoCard(title: "證書記錄") {
                            ForEach(store.certificates, id: \.id) { cert in
                                Button { store.push("/proto/matches/mine/certs/\(cert.id)") } label: {
                                    HStack {
                                        VStack(alignment: .leading, spacing: 4) {
                                            Text(cert.title).refFont(.s14, .semibold).foregroundColor(RefColor.ink)
                                            Text(cert.tierLabel).refFont(.s12).foregroundColor(RefColor.inkSecondary)
                                        }
                                        Spacer()
                                        StatusPill(text: cert.claimState == "claimed" ? "已領取" : "待領取", bg: cert.claimState == "claimed" ? RefColor.successSoft : RefColor.chipSelectedBg, ink: cert.claimState == "claimed" ? RefColor.successInk : RefColor.chipSelectedText)
                                    }
                                    .padding(.vertical, 4)
                                }.buttonStyle(.plain)
                            }
                        }
                    }
                }
                .padding(16)
            }
        }
        .background(RefColor.pageBg)
    }
}

struct AccountAreaView: View {
    @EnvironmentObject var store: AppStore

    private let steps = [(1, "基本資料與稱呼"), (2, "聯絡方式確認"), (3, "家庭成員名單"), (4, "居住地區與校網偏好"), (5, "育兒關注點標籤")]

    var body: some View {
        VStack(spacing: 0) {
            TopBarPlain(title: "補充家庭信息")
            ScrollView {
                VStack(alignment: .leading, spacing: 14) {
                    InfoCard(title: "家庭信息完成度 \(store.familyCompletionPct)%") {
                        GeometryReader { geo in
                            ZStack(alignment: .leading) {
                                Capsule().fill(RefColor.peachActionBg).frame(height: 10)
                                Capsule().fill(RefColor.ctaGradient).frame(width: max(8, geo.size.width * CGFloat(store.familyCompletionPct) / 100), height: 10)
                            }
                        }.frame(height: 10)
                        Text("完成以下步驟可以解鎖更貼心嘅本地推薦（Me 主頁進度即時同步）。").refFont(.s13).foregroundColor(RefColor.inkSecondary)
                    }
                    InfoCard {
                        ForEach(steps, id: \.0) { n, label in
                            let done = store.familyStepsDone.contains(n)
                            Button {
                                if done { store.familyStepsDone.remove(n) } else { store.familyStepsDone.insert(n) }
                            } label: {
                                HStack {
                                    Image(systemName: done ? "checkmark.circle.fill" : "circle").font(.system(size: 22)).foregroundColor(done ? RefColor.ctaStart : RefColor.tabInactive)
                                    Text("\(n). \(label)").refFont(.s16).foregroundColor(RefColor.ink)
                                    Spacer()
                                    Text(done ? "已完成" : "未完成").refFont(.s12).foregroundColor(RefColor.inkSecondary)
                                }
                                .padding(.vertical, 8).contentShape(Rectangle())
                            }
                            .buttonStyle(.plain)
                        }
                    }
                    if store.familyCompletionPct < 100 {
                        AaPrimaryButton(title: "一鍵補齊剩餘資料（達 100%）") {
                            store.familyStepsDone = Set([1, 2, 3, 4, 5])
                            store.showToast("已補齊家庭信息：100%")
                        }
                    } else {
                        AaPrimaryButton(title: "已完成・返回 Me") { store.back() }
                    }
                }
                .padding(16)
            }
        }
        .background(RefColor.pageBg)
    }
}

struct FamilyReportView: View {
    @EnvironmentObject var store: AppStore
    @State private var hasResult = true
    @State private var isGenerating = false

    var body: some View {
        VStack(spacing: 0) {
            TopBarPlain(title: "家庭天賦報告")
            HStack(spacing: 8) {
                PillChip(title: "報告結果", selected: hasResult) { hasResult = true }
                PillChip(title: "未有測試結果（空狀態）", selected: !hasResult) { hasResult = false }
                Spacer()
            }
            .padding(16)
            ScrollView {
                VStack(alignment: .leading, spacing: 14) {
                    if !hasResult {
                        VStack(spacing: 12) {
                            Image(systemName: "sparkles.rectangle.stack").font(.system(size: 34)).foregroundColor(RefColor.accentText).padding(.top, 8)
                            Text("未有測試結果").refFont(.s20, .bold).foregroundColor(RefColor.ink)
                            Text("完成簡單家庭觀察問卷後，就可以生成一份側重優勢與陪伴方向嘅報告。")
                                .refFont(.s14).foregroundColor(RefColor.inkSecondary).multilineTextAlignment(.center)
                            if isGenerating {
                                Text("產生緊報告…").refFont(.s14).foregroundColor(RefColor.accentText)
                            } else {
                                AaPrimaryButton(title: "創建專屬天賦報告") {
                                    isGenerating = true
                                    DispatchQueue.main.asyncAfter(deadline: .now() + 0.9) {
                                        isGenerating = false
                                        hasResult = true
                                    }
                                }
                            }
                        }
                        .padding(20).cardStyle(radius: RefRadius.group)
                    } else {
                        InfoCard(title: "Agnes 家庭觀察總覽（示範）") {
                            Text("以下內容以日常觀察同強項描述呈現，重點係欣賞每個小朋友獨特嘅節奏。")
                                .refFont(.s14).foregroundColor(RefColor.inkSecondary)
                        }
                        strengthCard(title: "探索力與好奇心", pct: 86, note: "鍾意問「點解」，對新玩具同環境變化反應快；可以多帶去博物館或戶外觀察。")
                        strengthCard(title: "表達與創造力", pct: 78, note: "鐘意用圖畫、講故事同角色扮演表達想法，適合親子共讀後一齊畫畫。")
                        strengthCard(title: "專注與觀察力", pct: 82, note: "對細節好敏銳，砌拼圖或睇繪本細節時可以安靜投入一段時間。")
                    }
                }
                .padding(16)
            }
        }
        .background(RefColor.pageBg)
    }

    private func strengthCard(title: String, pct: Int, note: String) -> some View {
        InfoCard(title: title) {
            HStack {
                GeometryReader { geo in
                    ZStack(alignment: .leading) {
                        Capsule().fill(RefColor.progressTrack).frame(height: 10)
                        Capsule().fill(RefColor.ctaGradient).frame(width: geo.size.width * CGFloat(pct) / 100, height: 10)
                    }
                }.frame(height: 10)
                Text("\(pct)").refFont(.s16, .bold).foregroundColor(RefColor.accentText).frame(width: 30, alignment: .trailing)
            }
            Text(note).refFont(.s13).foregroundColor(RefColor.inkSecondary).lineSpacing(3)
        }
    }
}

struct MeContactView: View {
    @EnvironmentObject var store: AppStore

    var body: some View {
        VStack(spacing: 0) {
            TopBarPlain(title: "聯繫我們")
            ScrollView {
                VStack(spacing: 14) {
                    VStack(alignment: .leading, spacing: 10) {
                        Text("我們很在意你的想法").refFont(.s22, .bold).foregroundColor(RefColor.ink)
                        Text("無論係功能建議、合作查詢定使用問題，都歡迎聯絡我哋。").refFont(.s14).foregroundColor(RefColor.inkSecondary)
                        Button { store.showToast("示範：將開啟 WhatsApp") } label: {
                            HStack {
                                Image(systemName: "message.fill").font(.system(size: 16)).foregroundColor(RefColor.white)
                                Text("聯繫我們（WhatsApp）").refFont(.s16, .bold).foregroundColor(RefColor.white)
                            }
                            .frame(maxWidth: .infinity).frame(height: 48).background(RefColor.whatsappGreen).clipShape(Capsule())
                        }
                    }
                    .padding(18).background(RefColor.meContactGradient).clipShape(RoundedRectangle(cornerRadius: RefRadius.group))

                    InfoCard(title: "意見回饋") {
                        Text("想提功能建議？可以直接去「改善意見」投票同留言。").refFont(.s14).foregroundColor(RefColor.inkSecondary)
                        AaPrimaryButton(title: "前往改善意見") { store.push("/proto/wishes") }
                    }
                }
                .padding(16)
            }
        }
        .background(RefColor.pageBg)
    }
}

struct MeAboutView: View {
    var body: some View {
        VStack(spacing: 0) {
            TopBarPlain(title: "關於Aimeee")
            VStack(spacing: 16) {
                VStack(spacing: 8) {
                    Text("Aimeee").refFont(.s34, .bold).foregroundColor(RefColor.ctaStart)
                    Text("Version 1.0（Reference UI 示範版）").refFont(.s14).foregroundColor(RefColor.inkSecondary)
                }
                .frame(maxWidth: .infinity).padding(28).cardStyle(radius: RefRadius.group)
                InfoCard {
                    Text("此 App 為 Aimeee iOS SwiftUI 參考介面，所有資料均來自本地 FakeData，不連接任何伺服器、不收集個人資料。")
                        .refFont(.s14).foregroundColor(RefColor.ink).lineSpacing(4)
                    Text(FakeData.meta.todayLabel).refFont(.s12).foregroundColor(RefColor.inkSecondary)
                }
            }
            .padding(16)
            Spacer()
        }
        .background(RefColor.pageBg)
    }
}

struct PartnerView: View {
    @EnvironmentObject var store: AppStore

    var body: some View {
        VStack(spacing: 0) {
            TopBarPlain(title: "合作與夥伴")
            VStack(alignment: .leading, spacing: 14) {
                InfoCard(title: "教育機構・品牌合作") {
                    Text("如果你係教育機構、興趣班或者親子品牌，想同 Aimeee 一齊合作推出活動，可以留下資料。").refFont(.s14).foregroundColor(RefColor.inkSecondary)
                    AaPrimaryButton(title: "提交合作查詢（示範）") { store.showToast("已收到合作查詢（示範）") }
                }
            }
            .padding(16)
            Spacer()
        }
        .background(RefColor.pageBg)
    }
}

struct NotificationsView: View {
    @EnvironmentObject var store: AppStore
    @State private var readAll = false

    var body: some View {
        VStack(spacing: 0) {
            TopBarPlain(title: "訊息通知")
            ScrollView {
                VStack(spacing: 12) {
                    HStack {
                        Text(readAll ? "全部已讀" : "2 則未讀").refFont(.s12).foregroundColor(RefColor.inkSecondary)
                        Spacer()
                        Button("全部標記已讀") { readAll = true }.refFont(.s12, .semibold).foregroundColor(RefColor.accentText)
                    }
                    let items = [("課程提醒", "Ethan 星期六 10:00 陶藝班記得準備圍裙", "10 分鐘前"), ("活動優惠", "冬日親子工作坊名額尚餘少量", "2 小時前"), ("系統通知", "7 天親子任務包已更新第 1 天素材", "昨日")]
                    ForEach(Array(items.enumerated()), id: \.offset) { idx, n in
                        InfoCard {
                            HStack {
                                Text(n.0).refFont(.s16, .semibold).foregroundColor(RefColor.ink)
                                if !readAll && idx < 2 { Circle().fill(RefColor.ctaStart).frame(width: 8, height: 8) }
                                Spacer()
                                Text(n.2).refFont(.s11).foregroundColor(RefColor.inkSecondary)
                            }
                            Text(n.1).refFont(.s14).foregroundColor(RefColor.inkSecondary)
                        }
                    }
                }
                .padding(16)
            }
        }
        .background(RefColor.pageBg)
    }
}
