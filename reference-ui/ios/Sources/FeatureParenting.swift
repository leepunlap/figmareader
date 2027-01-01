import SwiftUI

struct PregnancyQuickLink: Identifiable {
    var id: String { route }
    let title: String
    let icon: String
    let route: String
}

let pregnancyQuickLinks: [PregnancyQuickLink] = [
    PregnancyQuickLink(title: "孕吐記錄", icon: "drop.text", route: "/proto/parenting/vomit"),
    PregnancyQuickLink(title: "孕期日曆", icon: "calendar", route: "/proto/parenting/pregcal"),
    PregnancyQuickLink(title: "待產包", icon: "bag", route: "/proto/parenting/prep"),
    PregnancyQuickLink(title: "孕期里程碑", icon: "flag", route: "/proto/parenting/milestones"),
    PregnancyQuickLink(title: "胎動記錄", icon: "waveform.path.ecg", route: "/proto/parenting/kicks"),
    PregnancyQuickLink(title: "孕期待辦", icon: "checklist", route: "/proto/parenting/todo"),
    PregnancyQuickLink(title: "產檢提示", icon: "cross.case", route: "/proto/parenting/notices"),
    PregnancyQuickLink(title: "媽媽日誌", icon: "book", route: "/proto/parenting/mum-log")
]

struct PregnancyQuickGrid: View {
    @EnvironmentObject var store: AppStore
    var body: some View {
        LazyVGrid(columns: [GridItem(.flexible(), spacing: 10), GridItem(.flexible(), spacing: 10), GridItem(.flexible(), spacing: 10), GridItem(.flexible(), spacing: 10)], spacing: 10) {
            ForEach(pregnancyQuickLinks) { item in
                Button { store.push(item.route) } label: {
                    VStack(spacing: 8) {
                        ZStack {
                            RoundedRectangle(cornerRadius: 14).fill(RefColor.peachActionBg).frame(width: 46, height: 46)
                            Image(systemName: item.icon).font(.system(size: 20)).foregroundColor(RefColor.accentText)
                        }
                        Text(item.title).refFont(.s12, .medium).foregroundColor(RefColor.ink).lineLimit(1).minimumScaleFactor(0.85)
                    }
                    .frame(maxWidth: .infinity).padding(.vertical, 10)
                    .background(RefColor.card).clipShape(RoundedRectangle(cornerRadius: RefRadius.card))
                }
                .buttonStyle(.plain)
            }
        }
    }
}

struct ParentingHubView: View {
    @EnvironmentObject var store: AppStore
    @State private var stage = "pregnancy"

    var body: some View {
        VStack(spacing: 0) {
            TopBarPlain(title: "育兒")
            ScrollView {
                VStack(alignment: .leading, spacing: 16) {
                    SegmentedTabs(options: [("pregnancy", "懷孕中"), ("baby", "BB 出世後")], selected: $stage)

                    if stage == "pregnancy" {
                        Button { store.push("/proto/parenting/pregnancy") } label: {
                            HStack(spacing: 12) {
                                VStack(alignment: .leading, spacing: 8) {
                                    StatusPill(text: "孕中期・16週3天", bg: RefColor.peachActionBg, ink: RefColor.accentText)
                                    Text("孕期日記").refFont(.s22, .bold).foregroundColor(RefColor.ink)
                                    Text("寶寶而家好似一個牛油果咁大").refFont(.s13).foregroundColor(RefColor.inkSecondary)
                                    Text("進入孕期日記 ›").refFont(.s13, .semibold).foregroundColor(RefColor.accentText)
                                }
                                Spacer()
                                Image(systemName: "leaf.fill").font(.system(size: 44)).foregroundColor(RefColor.brandOrange).padding(.trailing, 6)
                            }
                            .padding(18).cardStyle(radius: RefRadius.group)
                        }
                        .buttonStyle(.plain)

                        Text("孕期快捷工具").refFont(.s20, .semibold).foregroundColor(RefColor.ink)
                        PregnancyQuickGrid()

                        InfoCard(title: "孕吐記錄速覽") {
                            let counts = vomitSummaryCounts(dayOffsets: store.vomitLogs.map { $0.dayOffset })
                            KeyValueRow(key: "今日", value: "\(counts.today)次")
                            KeyValueRow(key: "最近 7 日", value: "\(counts.week)次")
                            AaPrimaryButton(title: "去孕吐記錄") { store.push("/proto/parenting/vomit") }
                        }
                    } else {
                        LazyVGrid(columns: [GridItem(.flexible(), spacing: 12), GridItem(.flexible(), spacing: 12)], spacing: 12) {
                            ForEach([("餵奶", "bottle", "cup.and.saucer.fill"), ("睡眠", "sleep", "moon.zzz.fill"), ("尿片", "nappy", "sparkles"), ("生長", "growth", "ruler.fill")], id: \.0) { title, kind, icon in
                                Button { store.push("/proto/parenting/baby-log?kind=\(kind)") } label: {
                                    VStack(alignment: .leading, spacing: 10) {
                                        Image(systemName: icon).font(.system(size: 24)).foregroundColor(RefColor.accentText)
                                        Text(title).refFont(.s18, .semibold).foregroundColor(RefColor.ink)
                                        Text("一撳記低 ›").refFont(.s12).foregroundColor(RefColor.inkSecondary)
                                    }
                                    .padding(16).frame(maxWidth: .infinity, alignment: .leading).cardStyle(radius: RefRadius.card)
                                }.buttonStyle(.plain)
                            }
                        }
                        Button { store.push("/proto/parenting/timeline") } label: {
                            InfoCard(title: "成長旅程") {
                                Text("記低每個「第一次」：第一次笑、第一次翻身…").refFont(.s13).foregroundColor(RefColor.inkSecondary)
                                Text("查看時間線 ›").refFont(.s13, .semibold).foregroundColor(RefColor.accentText)
                            }
                        }.buttonStyle(.plain)
                        Button { store.push("/proto/parenting/vaccines") } label: {
                            InfoCard(title: "下次疫苗／覆診") {
                                Text("2個月：五合一疫苗・輪狀病毒疫苗（已預約）").refFont(.s14).foregroundColor(RefColor.ink)
                                Text("查看免疫接種日程 ›").refFont(.s13, .semibold).foregroundColor(RefColor.accentText)
                            }
                        }.buttonStyle(.plain)
                        HStack(spacing: 12) {
                            Button { store.push("/proto/parenting/mum-log") } label: {
                                Text("媽媽日誌 ›").refFont(.s16, .semibold).foregroundColor(RefColor.ink).frame(maxWidth: .infinity).padding(16).cardStyle(radius: RefRadius.card)
                            }.buttonStyle(.plain)
                            Button { store.push("/proto/parenting/food") } label: {
                                Text("副食記錄 ›").refFont(.s16, .semibold).foregroundColor(RefColor.ink).frame(maxWidth: .infinity).padding(16).cardStyle(radius: RefRadius.card)
                            }.buttonStyle(.plain)
                        }
                    }
                }
                .padding(16)
            }
        }
        .background(RefColor.pageBg)
    }
}

struct PregnancyDiaryView: View {
    @EnvironmentObject var store: AppStore
    @State private var mood = "愉快"
    @State private var showMoodSheet = false

    var body: some View {
        VStack(spacing: 0) {
            TopBarPlain(title: "孕期日記")
            ScrollView {
                VStack(alignment: .leading, spacing: 14) {
                    VStack(alignment: .leading, spacing: 10) {
                        HStack {
                            VStack(alignment: .leading, spacing: 4) {
                                Text("孕中期・16週3天").refFont(.s22, .bold).foregroundColor(RefColor.white)
                                Text("寶寶好似一個牛油果咁大").refFont(.s14).foregroundColor(RefColor.white)
                            }
                            Spacer()
                            Image(systemName: "leaf.fill").font(.system(size: 40)).foregroundColor(RefColor.white)
                        }
                        KeyValueRow(key: "預產期", value: "2027/03/05", valueColor: RefColor.white)
                        Text("距離預產期 63天（示範倒數）").refFont(.s12, .semibold).foregroundColor(RefColor.white)
                    }
                    .padding(18).background(RefColor.heroGradient).clipShape(RoundedRectangle(cornerRadius: RefRadius.group))

                    HStack {
                        Text("今日心情：\(mood)").refFont(.s14, .medium).foregroundColor(RefColor.ink)
                        Spacer()
                        Button { showMoodSheet = true } label: {
                            Text("今日已記錄・修改").refFont(.s12, .semibold).foregroundColor(RefColor.accentText)
                                .padding(.horizontal, 12).padding(.vertical, 7).background(RefColor.peachActionBg).clipShape(Capsule())
                        }
                    }
                    .padding(12).cardStyle(radius: RefRadius.card)

                    Text("孕期快速入口").refFont(.s20, .semibold).foregroundColor(RefColor.ink)
                    PregnancyQuickGrid()
                }
                .padding(16)
            }
        }
        .background(RefColor.pageBg)
        .sheet(isPresented: $showMoodSheet) {
            SheetPanel(title: "今日心情記錄") {
                FlowLayout(spacing: 8) {
                    ForEach(["愉快", "輕鬆", "疲倦", "緊張", "期待"], id: \.self) { m in
                        PillChip(title: m, selected: mood == m) { mood = m }
                    }
                }
                AaPrimaryButton(title: "儲存心情") { showMoodSheet = false; store.showToast("已更新今日心情：\(mood)") }
            }
        }
    }
}

struct VomitLogView: View {
    @EnvironmentObject var store: AppStore
    @State private var selectedDayOffset = 0
    @State private var sheetMode: String? = nil
    @State private var editingId: String = ""
    @State private var formTime = "12:30"
    @State private var formLevel = "中等"

    private let levels = ["輕微", "中等", "嚴重"]
    private let times = ["08:30", "12:30", "16:30", "20:30"]

    private var counts: (today: Int, week: Int) {
        vomitSummaryCounts(dayOffsets: store.vomitLogs.map { $0.dayOffset })
    }

    private func countFor(offset: Int) -> Int {
        store.vomitLogs.filter { $0.dayOffset == offset }.count
    }

    private func levelStyle(_ level: String) -> (Color, Color) {
        switch level {
        case "嚴重": return (RefColor.privacyBoxBg, RefColor.danger)
        case "輕微": return (RefColor.mintSoft, RefColor.liveInk)
        default: return (RefColor.plannedSoft, RefColor.plannedInk)
        }
    }

    private var dayLabel: String {
        switch selectedDayOffset {
        case 0: return "今日（1月1日）"
        case -1: return "昨日（12月31日）"
        default: return "12月\(31 + selectedDayOffset + 1)日"
        }
    }

    var body: some View {
        VStack(spacing: 0) {
            TopBarPlain(title: "孕吐記錄")
            ScrollView {
                VStack(alignment: .leading, spacing: 16) {
                    HStack {
                        Text("過去7天").refFont(.s16, .semibold).foregroundColor(RefColor.inkSecondary)
                        Spacer()
                        Button { openAdd() } label: {
                            Text("＋ 記錄一次").refFont(.s14, .bold).foregroundColor(RefColor.white)
                                .padding(.horizontal, 14).frame(height: 38).background(RefColor.ctaGradient).clipShape(Capsule())
                        }
                    }

                    HStack(spacing: 12) {
                        VStack(alignment: .leading, spacing: 6) {
                            Text("今日").refFont(.s14, .semibold).foregroundColor(RefColor.white)
                            Text("\(counts.today)次").refFont(.s34, .bold).foregroundColor(RefColor.white)
                        }
                        .padding(16).frame(maxWidth: .infinity, alignment: .leading)
                        .background(RefColor.heroGradient).clipShape(RoundedRectangle(cornerRadius: RefRadius.card))
                        VStack(alignment: .leading, spacing: 6) {
                            Text("最近7日").refFont(.s14, .semibold).foregroundColor(RefColor.inkSecondary)
                            Text("\(counts.week)次").refFont(.s34, .bold).foregroundColor(RefColor.accentText)
                        }
                        .padding(16).frame(maxWidth: .infinity, alignment: .leading)
                        .cardStyle(radius: RefRadius.card)
                    }

                    InfoCard(title: "近 7 日次數分佈（撳柱狀圖睇當日記錄）") {
                        HStack(alignment: .bottom, spacing: 8) {
                            ForEach([ -6, -5, -4, -3, -2, -1, 0 ], id: \.self) { off in
                                let c = countFor(offset: off)
                                let maxC = max(1, store.vomitLogs.count == 0 ? 1 : [0, -1, -2, -3, -4, -5, -6].map { countFor(offset: $0) }.max() ?? 1)
                                Button { selectedDayOffset = off } label: {
                                    VStack(spacing: 6) {
                                        Text("\(c)").refFont(.s11, .semibold).foregroundColor(selectedDayOffset == off ? RefColor.accentText : RefColor.inkSecondary)
                                        ZStack(alignment: .bottom) {
                                            Capsule().fill(RefColor.peachSoft).frame(height: 96)
                                            Capsule().fill(selectedDayOffset == off ? RefColor.ctaStart : RefColor.brandOrange.opacity(0.65))
                                                .frame(height: c == 0 ? 0 : max(18, 96 * CGFloat(c) / CGFloat(maxC)))
                                        }
                                        .frame(height: 96)
                                        Text(off == 0 ? "今日" : "\(31 + off + 1)日").refFont(.s11).foregroundColor(RefColor.inkSecondary)
                                    }
                                    .frame(maxWidth: .infinity).contentShape(Rectangle())
                                }
                                .buttonStyle(.plain)
                            }
                        }
                    }

                    HStack {
                        Text("\(dayLabel)嘅記錄").refFont(.s16, .semibold).foregroundColor(RefColor.ink)
                        Spacer()
                        Text("\(countFor(offset: selectedDayOffset)) 筆").refFont(.s12).foregroundColor(RefColor.inkSecondary)
                    }

                    let entries = store.vomitLogs.filter { $0.dayOffset == selectedDayOffset }.sorted { $0.timeLabel > $1.timeLabel }
                    if entries.isEmpty {
                        EmptyStateCard(title: "呢日冇孕吐記錄", subtitle: "撳「＋ 記錄一次」可以新增一筆。")
                    } else {
                        ForEach(entries, id: \.id) { item in
                            let st = levelStyle(item.level)
                            Button { openEdit(item) } label: {
                                HStack(spacing: 12) {
                                    Text(item.timeLabel).refFont(.s18, .semibold).foregroundColor(RefColor.ink).frame(width: 64, alignment: .leading)
                                    StatusPill(text: item.level, bg: st.0, ink: st.1)
                                    Spacer()
                                    Text("編輯 ›").refFont(.s12).foregroundColor(RefColor.inkSecondary)
                                }
                                .padding(14).cardStyle(radius: RefRadius.card).contentShape(Rectangle())
                            }
                            .buttonStyle(.plain)
                        }
                    }
                    Text("記錄只儲存在本機（示範）。").refFont(.s12).foregroundColor(RefColor.inkSecondary).frame(maxWidth: .infinity, alignment: .center)
                }
                .padding(16)
            }
            .scrollBounceBehavior(.basedOnSize)
        }
        .background(RefColor.pageBg)
        .sheet(isPresented: Binding(get: { sheetMode != nil }, set: { if !$0 { sheetMode = nil } })) {
            if sheetMode == "delete" {
                SheetPanel(title: "刪除這筆記錄？") {
                    VStack(spacing: 16) {
                        Image(systemName: "exclamationmark.triangle.fill").font(.system(size: 34)).foregroundColor(RefColor.danger)
                        Text("刪除這筆記錄？").refFont(.s20, .bold).foregroundColor(RefColor.ink)
                        Text("刪除後不能還原").refFont(.s14).foregroundColor(RefColor.inkSecondary)
                        Button {
                            store.vomitLogs.removeAll { $0.id == editingId }
                            sheetMode = nil
                            store.showToast("已刪除記錄")
                        } label: {
                            Text("刪除").refFont(.s16, .bold).foregroundColor(RefColor.white)
                                .frame(maxWidth: .infinity).frame(height: 48).background(RefColor.danger).clipShape(Capsule())
                        }
                        Button { sheetMode = nil } label: {
                            Text("取消").refFont(.s16, .semibold).foregroundColor(RefColor.ink).frame(maxWidth: .infinity).frame(height: 44)
                        }
                    }
                    .frame(maxWidth: .infinity)
                }
            } else {
                let isAdd = sheetMode == "add"
                SheetPanel(title: isAdd ? "記錄一次孕吐" : "編輯孕吐記錄") {
                    Text(isAdd ? "日期：今日・1月1日" : "修改呢筆記錄嘅時間與程度").refFont(.s13).foregroundColor(RefColor.inkSecondary)
                    Text("時間").refFont(.s14, .medium).foregroundColor(RefColor.ink)
                    TextField("例如 14:20", text: $formTime).refFont(.s16).padding(12).background(RefColor.inputBg).clipShape(RoundedRectangle(cornerRadius: RefRadius.field))
                    FlowLayout(spacing: 8) {
                        ForEach(times, id: \.self) { t in PillChip(title: t, selected: formTime == t) { formTime = t } }
                    }
                    Text("程度").refFont(.s14, .medium).foregroundColor(RefColor.ink)
                    HStack(spacing: 8) {
                        ForEach(levels, id: \.self) { lv in PillChip(title: lv, selected: formLevel == lv) { formLevel = lv } }
                    }
                    AaPrimaryButton(title: "儲存", isEnabled: !formTime.trimmingCharacters(in: .whitespaces).isEmpty) {
                        if isAdd {
                            let item = VomitLogItem(id: "v-\(UUID().uuidString.prefix(8))", dayOffset: 0, timeLabel: formTime, level: formLevel)
                            store.vomitLogs.insert(item, at: 0)
                            selectedDayOffset = 0
                            store.showToast("已記錄一次孕吐")
                        } else {
                            if let idx = store.vomitLogs.firstIndex(where: { $0.id == editingId }) {
                                store.vomitLogs[idx].timeLabel = formTime
                                store.vomitLogs[idx].level = formLevel
                            }
                            store.showToast("已更新孕吐記錄")
                        }
                        sheetMode = nil
                    }
                    if !isAdd {
                        Button { sheetMode = "delete" } label: {
                            Text("刪除記錄").refFont(.s14, .semibold).foregroundColor(RefColor.danger).frame(maxWidth: .infinity).padding(.vertical, 10)
                        }
                    }
                    Text("記錄只儲存在本機（示範）。").refFont(.s12).foregroundColor(RefColor.inkSecondary)
                }
            }
        }
    }

    private func openAdd() {
        formTime = "12:30"
        formLevel = "中等"
        sheetMode = "add"
    }

    private func openEdit(_ item: VomitLogItem) {
        editingId = item.id
        formTime = item.timeLabel
        formLevel = item.level
        sheetMode = "edit"
    }
}

struct BabyLogView: View {
    @EnvironmentObject var store: AppStore
    let route: RouteItem
    @State private var selectedChildId = "c3"
    @State private var activeTile: String? = nil
    @State private var feedMode = "樽餵"
    @State private var feedAmount = 120
    @State private var sleepMinutes = 60
    @State private var nappyKind = "濕尿片"
    @State private var weightKg: Double = 6.5

    private let tiles: [(title: String, id: String, icon: String, kinds: [String])] = [
        ("餵奶", "bottle", "cup.and.saucer.fill", ["bottle", "breastfeed", "pump", "solids"]),
        ("睡眠", "sleep", "moon.zzz.fill", ["sleep"]),
        ("尿片", "nappy", "sparkles", ["nappy"]),
        ("生長", "growth", "ruler.fill", ["growth", "temp"])
    ]

    private func lastSummary(for tileKinds: [String]) -> String {
        let list = store.babyLogs.filter { $0.childId == selectedChildId && $0.dayOffset == 0 && tileKinds.contains($0.kind) }
        if let first = list.first { return "\(first.timeLabel)・\(first.summary)" }
        return "今日未記錄"
    }

    var body: some View {
        VStack(spacing: 0) {
            TopBarPlain(title: "日常記錄")
            ScrollView {
                VStack(alignment: .leading, spacing: 14) {
                    ScrollView(.horizontal, showsIndicators: false) {
                        HStack(spacing: 8) {
                            ForEach(Array(store.children.prefix(3)), id: \.id) { c in
                                PillChip(title: c.name, selected: selectedChildId == c.id) { selectedChildId = c.id }
                            }
                        }
                    }
                    LazyVGrid(columns: [GridItem(.flexible(), spacing: 12), GridItem(.flexible(), spacing: 12)], spacing: 12) {
                        ForEach(tiles, id: \.id) { t in
                            Button { openTile(t.id) } label: {
                                VStack(alignment: .leading, spacing: 8) {
                                    HStack {
                                        Image(systemName: t.icon).font(.system(size: 24)).foregroundColor(RefColor.accentText)
                                        Spacer()
                                        Text("＋").refFont(.s18, .bold).foregroundColor(RefColor.accentText)
                                    }
                                    Text(t.title).refFont(.s18, .semibold).foregroundColor(RefColor.ink)
                                    Text(lastSummary(for: t.kinds)).refFont(.s12).foregroundColor(RefColor.inkSecondary).lineLimit(2)
                                }
                                .padding(16).frame(maxWidth: .infinity, alignment: .leading).cardStyle(radius: RefRadius.card)
                            }.buttonStyle(.plain)
                        }
                    }

                    InfoCard(title: "今日摘要") {
                        let todayLogs = store.babyLogs.filter { $0.childId == selectedChildId && $0.dayOffset == 0 }
                        if todayLogs.isEmpty {
                            Text("今日暫時未有紀錄，撳上面 4 張卡開始記低。").refFont(.s13).foregroundColor(RefColor.inkSecondary)
                        } else {
                            ForEach(todayLogs, id: \.id) { log in
                                HStack(spacing: 10) {
                                    Image(systemName: babyKindIcon(log.kind)).font(.system(size: 18)).foregroundColor(RefColor.accentText).frame(width: 24)
                                    VStack(alignment: .leading, spacing: 2) {
                                        Text("\(log.timeLabel)・\(log.summary)").refFont(.s14, .medium).foregroundColor(RefColor.ink)
                                        Text(log.byLabel).refFont(.s11).foregroundColor(RefColor.inkSecondary)
                                    }
                                    Spacer()
                                    Button { store.babyLogs.removeAll { $0.id == log.id } } label: {
                                        Image(systemName: "trash").font(.system(size: 14)).foregroundColor(RefColor.danger)
                                    }
                                }
                                .padding(.vertical, 4)
                            }
                        }
                    }
                }
                .padding(16)
            }
        }
        .background(RefColor.pageBg)
        .onAppear {
            if let k = route.params["kind"], ["bottle", "sleep", "nappy", "growth"].contains(k) {
                activeTile = k
            }
        }
        .sheet(item: Binding(get: { activeTile.map { SheetId(id: $0) } }, set: { activeTile = $0?.id })) { item in
            SheetPanel(title: tileTitle(item.id)) {
                if item.id == "bottle" {
                    HStack(spacing: 8) {
                        ForEach(["埋身", "樽餵"], id: \.self) { m in PillChip(title: m, selected: feedMode == m) { feedMode = m } }
                    }
                    Stepper(feedMode == "樽餵" ? "\(feedAmount) mL" : "\(feedAmount / 4) 分鐘", value: $feedAmount, in: 30...300, step: 10).refFont(.s16, .semibold)
                } else if item.id == "sleep" {
                    Stepper("\(sleepMinutes) 分鐘", value: $sleepMinutes, in: 15...300, step: 15).refFont(.s16, .semibold)
                } else if item.id == "nappy" {
                    HStack(spacing: 8) {
                        ForEach(["濕尿片", "便便"], id: \.self) { n in PillChip(title: n, selected: nappyKind == n) { nappyKind = n } }
                    }
                } else {
                    Stepper("體重 \(String(format: "%.1f", weightKg)) kg", value: $weightKg, in: 2...20, step: 0.1).refFont(.s16, .semibold)
                }
                Text("會直接寫入共享 babyLogs，姐姐日程嘅「小朋友紀錄」亦會同步見到。").refFont(.s12).foregroundColor(RefColor.inkSecondary)
                AaPrimaryButton(title: "儲存紀錄") {
                    let kind: String
                    let summary: String
                    switch item.id {
                    case "bottle":
                        kind = "bottle"
                        summary = feedMode == "樽餵" ? "樽餵 \(feedAmount) mL" : "埋身餵 \(feedAmount / 4) 分鐘"
                    case "sleep":
                        kind = "sleep"; summary = "睡眠 \(sleepMinutes) 分鐘"
                    case "nappy":
                        kind = "nappy"; summary = "尿片・\(nappyKind)"
                    default:
                        kind = "growth"; summary = "體重 \(String(format: "%.1f", weightKg)) kg"
                    }
                    store.addBabyLog(childId: selectedChildId, kind: kind, summary: summary, byLabel: "媽媽")
                    activeTile = nil
                    store.showToast("已儲存今日記錄")
                }
            }
        }
    }

    private func tileTitle(_ id: String) -> String {
        tiles.first(where: { $0.id == id })?.title ?? "記錄"
    }

    private func openTile(_ id: String) {
        activeTile = id
    }
}

struct TimelineView: View {
    @EnvironmentObject var store: AppStore
    @State private var showAdd = false
    @State private var title = "第一次笑"
    @State private var note = ""

    var body: some View {
        VStack(spacing: 0) {
            TopBarPlain(title: "成長時間線")
            ScrollView {
                VStack(alignment: .leading, spacing: 12) {
                    Text("每個小朋友都有自己嘅步伐").refFont(.s13).foregroundColor(RefColor.inkSecondary).frame(maxWidth: .infinity, alignment: .center)
                    AaPrimaryButton(title: "＋ 記低第一次") { showAdd = true }
                    ForEach(store.memories) { m in
                        InfoCard {
                            HStack {
                                Text(m.ageLabel).refFont(.s12, .semibold).foregroundColor(RefColor.accentText)
                                Spacer()
                                Text(m.dateLabel).refFont(.s12).foregroundColor(RefColor.inkSecondary)
                            }
                            Text(m.title).refFont(.s18, .semibold).foregroundColor(RefColor.ink)
                            Text(m.note).refFont(.s14).foregroundColor(RefColor.inkSecondary)
                        }
                    }
                }
                .padding(16)
            }
        }
        .background(RefColor.pageBg)
        .sheet(isPresented: $showAdd) {
            SheetPanel(title: "記低第一次") {
                Text("主題").refFont(.s14).foregroundColor(RefColor.inkSecondary)
                FlowLayout(spacing: 8) {
                    ForEach(["第一次笑", "第一次翻身", "第一次叫媽媽", "第一次扶站"], id: \.self) { t in PillChip(title: t, selected: title == t) { title = t } }
                }
                TextField("當下小感受", text: $note).refFont(.s14).padding(12).background(RefColor.inputBg).clipShape(RoundedRectangle(cornerRadius: RefRadius.field))
                AaPrimaryButton(title: "加入時間線") {
                    store.memories.insert(MemoryItem(id: "m-\(store.memories.count + 1)", title: title, dateLabel: "2027/01/01", ageLabel: "4個月・示範", note: note.isEmpty ? "記低呢個珍貴嘅小時刻。" : note), at: 0)
                    note = ""
                    showAdd = false
                }
            }
        }
    }
}

struct VaccinesView: View {
    @EnvironmentObject var store: AppStore

    var body: some View {
        VStack(spacing: 0) {
            TopBarPlain(title: "疫苗接種")
            ScrollView {
                VStack(alignment: .leading, spacing: 12) {
                    ForEach(store.vaccines.indices, id: \.self) { idx in
                        let v = store.vaccines[idx]
                        let style: (Color, Color) = v.status == "已接種" ? (RefColor.successSoft, RefColor.successInk) : (v.status == "已預約" ? (RefColor.chipSelectedBg, RefColor.chipSelectedText) : (RefColor.coolChipBg, RefColor.inkSecondary))
                        InfoCard {
                            HStack {
                                StatusPill(text: v.stageLabel, bg: RefColor.peachSoft, ink: RefColor.accentText)
                                Spacer()
                                StatusPill(text: v.status, bg: style.0, ink: style.1)
                            }
                            Text(v.name).refFont(.s16, .semibold).foregroundColor(RefColor.ink)
                            Button {
                                store.vaccines[idx].status = v.status == "待安排" ? "已預約" : (v.status == "已預約" ? "已接種" : "待安排")
                                store.showToast("已更新疫苗狀態（示範）")
                            } label: {
                                Text(v.status == "已接種" ? "重設狀態" : "記低接種日期／更新預約").refFont(.s12, .semibold).foregroundColor(RefColor.accentText)
                            }
                        }
                    }
                    Text("資料來源參考：香港衛生署免疫接種計劃（示範文字）").refFont(.s12).foregroundColor(RefColor.inkSecondary).frame(maxWidth: .infinity, alignment: .center)
                }
                .padding(16)
            }
        }
        .background(RefColor.pageBg)
    }
}

struct KicksView: View {
    @EnvironmentObject var store: AppStore

    var body: some View {
        VStack(spacing: 16) {
            TopBarPlain(title: "胎動記錄")
            VStack(spacing: 12) {
                Text("今日已感覺").refFont(.s16).foregroundColor(RefColor.inkSecondary)
                Text("\(store.kickCount) 次").refFont(.s34, .bold).foregroundColor(RefColor.accentText)
                AaPrimaryButton(title: "記一次胎動") { store.kickCount += 1 }
            }
            .padding(24).frame(maxWidth: .infinity).cardStyle(radius: RefRadius.group)
            Text("呢個數字只係日常感覺記錄，唔係醫療標準；如果感覺胎動明顯有異，請諮詢產前診所醫生。")
                .refFont(.s12).foregroundColor(RefColor.inkSecondary).multilineTextAlignment(.center).padding(.horizontal, 24)
            Spacer()
        }
        .background(RefColor.pageBg)
    }
}

struct MumLogView: View {
    @EnvironmentObject var store: AppStore
    @State private var weight = ""
    @State private var mood = "愉快"
    @State private var symptoms: Set<String> = ["無不適"]

    var body: some View {
        VStack(spacing: 0) {
            TopBarPlain(title: "媽媽日誌")
            ScrollView {
                VStack(alignment: .leading, spacing: 14) {
                    InfoCard(title: "今日身體記錄") {
                        TextField("體重（kg，可選）", text: $weight).refFont(.s14).padding(12).background(RefColor.inputBg).clipShape(RoundedRectangle(cornerRadius: RefRadius.field))
                        Text("心情").refFont(.s14).foregroundColor(RefColor.inkSecondary)
                        FlowLayout(spacing: 8) { ForEach(["愉快", "平靜", "疲倦", "緊張"], id: \.self) { m in PillChip(title: m, selected: mood == m) { mood = m } } }
                        Text("症狀感受").refFont(.s14).foregroundColor(RefColor.inkSecondary)
                        FlowLayout(spacing: 8) {
                            ForEach(["無不適", "噁心", "腰背酸", "水腫"], id: \.self) { s in
                                PillChip(title: s, selected: symptoms.contains(s)) {
                                    if symptoms.contains(s) { symptoms.remove(s) } else { symptoms.insert(s) }
                                }
                            }
                        }
                    }
                    if !store.mumLogSavedBanner.isEmpty {
                        Text(store.mumLogSavedBanner).refFont(.s13, .semibold).foregroundColor(RefColor.successInk)
                            .padding(12).frame(maxWidth: .infinity, alignment: .leading).background(RefColor.successSoft).clipShape(RoundedRectangle(cornerRadius: 14))
                    }
                    AaPrimaryButton(title: "儲存今日記錄") {
                        store.mumLogSavedBanner = "已儲存今日記錄：\(mood)・\(weight.isEmpty ? "未填體重" : weight + " kg")（示範）"
                        store.showToast("已儲存媽媽日誌")
                    }
                }
                .padding(16)
            }
        }
        .background(RefColor.pageBg)
    }
}

struct ParentingSimpleListView: View {
    @EnvironmentObject var store: AppStore
    let kind: String
    @State private var newText = ""

    private var config: (title: String, subtitle: String, placeholder: String) {
        switch kind {
        case "pregcal": return ("孕期日曆", "預產期 2027/03/05・記錄產檢同孕期重要日子", "新增孕期日程提示")
        case "prep": return ("待產包清單", "提早準備入院同 BB 用品，完成一項剔一項", "新增待產用品")
        case "todo": return ("孕期待辦", "將產檢預約、文書同家庭安排一一清單化", "新增孕期待辦事項")
        case "notices": return ("產檢提示", "每期產檢小提醒（只作示範，具體安排請跟從醫生）", "新增自訂提醒")
        case "milestones": return ("孕期里程碑", "記錄每個階段嘅小進步同紀念時刻", "新增里程碑")
        default: return ("副食記錄", "記低小朋友試過嘅食材同反應（示範清單）", "新增食物項目")
        }
    }

    var body: some View {
        let items = store.simpleLists[kind] ?? []
        let cfg = config
        VStack(spacing: 0) {
            TopBarPlain(title: cfg.title)
            ScrollView {
                VStack(alignment: .leading, spacing: 12) {
                    InfoCard(title: cfg.title) {
                        Text(cfg.subtitle).refFont(.s13).foregroundColor(RefColor.inkSecondary)
                    }
                    ForEach(items.indices, id: \.self) { idx in
                        Button {
                            store.simpleLists[kind]?[idx].checked.toggle()
                        } label: {
                            HStack(spacing: 12) {
                                Image(systemName: items[idx].checked ? "checkmark.circle.fill" : "circle").font(.system(size: 22)).foregroundColor(items[idx].checked ? RefColor.ctaStart : RefColor.tabInactive)
                                Text(items[idx].text).refFont(.s16).foregroundColor(RefColor.ink).multilineTextAlignment(.leading)
                                Spacer()
                            }
                            .padding(14).cardStyle(radius: RefRadius.card).contentShape(Rectangle())
                        }.buttonStyle(.plain)
                    }
                    InfoCard {
                        TextField(cfg.placeholder, text: $newText).refFont(.s14).padding(10).background(RefColor.inputBg).clipShape(RoundedRectangle(cornerRadius: RefRadius.field))
                        AaPrimaryButton(title: "加入清單", isEnabled: !newText.trimmingCharacters(in: .whitespaces).isEmpty) {
                            let item = SimpleListItem(id: "s-\(items.count + 1)", text: newText, checked: false)
                            if store.simpleLists[kind] == nil { store.simpleLists[kind] = [item] } else { store.simpleLists[kind]?.append(item) }
                            newText = ""
                        }
                    }
                }
                .padding(16)
            }
        }
        .background(RefColor.pageBg)
    }
}
