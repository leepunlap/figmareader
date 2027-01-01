import SwiftUI

func babyKindLabel(_ kind: String, lang: Lang = .zhHK) -> String {
    switch kind {
    case "bottle", "bottlefeed": return L.t("log.bottle", lang: lang)
    case "breastfeed": return "親餵"
    case "pump": return "泵奶"
    case "sleep": return "睡眠"
    case "nappy": return "尿片"
    case "temp": return "體溫"
    case "medicine": return "藥物"
    case "growth": return "生長"
    case "solids": return "輔食"
    default: return kind
    }
}

func babyKindIcon(_ kind: String) -> String {
    switch kind {
    case "bottle", "breastfeed": return "cup.and.saucer.fill"
    case "pump": return "drop.fill"
    case "sleep": return "moon.zzz.fill"
    case "nappy": return "sparkles"
    case "temp": return "thermometer.medium"
    case "medicine": return "pills.fill"
    case "growth": return "ruler.fill"
    default: return "fork.knife"
    }
}

struct ChatPickerView: View {
    @EnvironmentObject var store: AppStore
    @State private var selectedId: String

    init() {
        _selectedId = State(initialValue: FakeData.advisors[0].id)
    }

    var body: some View {
        VStack(spacing: 0) {
            TopBarPlain(title: "選擇AI")
            ScrollView {
                VStack(alignment: .leading, spacing: 12) {
                    Text("揀一位你最想傾計嘅 AI 顧問，按你家庭嘅需要俾建議。").refFont(.s14).foregroundColor(RefColor.inkSecondary)
                    ForEach(FakeData.advisors, id: \.id) { a in
                        let sel = selectedId == a.id
                        Button {
                            selectedId = a.id
                            store.advisorId = a.id
                        } label: {
                            HStack(spacing: 14) {
                                InitialDisc(text: a.nameZh, size: 52, bg: RefColor.tint(named: a.tint), ink: RefColor.tintInk(named: a.tint))
                                VStack(alignment: .leading, spacing: 4) {
                                    Text(a.nameZh).refFont(.s18, .semibold).foregroundColor(RefColor.ink)
                                    Text(a.roleZh).refFont(.s13).foregroundColor(RefColor.inkSecondary)
                                }
                                Spacer()
                                Image(systemName: sel ? "checkmark.circle.fill" : "circle").font(.system(size: 22)).foregroundColor(sel ? RefColor.ctaStart : RefColor.chipPlainBorder)
                            }
                            .padding(16)
                            .background(sel ? RefColor.chipSelectedBg : RefColor.card)
                            .clipShape(RoundedRectangle(cornerRadius: RefRadius.group, style: .continuous))
                            .overlay(RoundedRectangle(cornerRadius: RefRadius.group).stroke(sel ? RefColor.chipSelectedBorder : RefColor.hairlineCool, lineWidth: 1.5))
                        }
                        .buttonStyle(.plain)
                    }
                }
                .padding(16)
            }
            VStack(spacing: 8) {
                AaPrimaryButton(title: "開始傾計") {
                    store.advisorId = selectedId
                    store.push("/proto/chat")
                }
                Button { store.advisorId = FakeData.advisors[0].id; store.push("/proto/chat") } label: {
                    Text("直接同 Aimeee 傾").refFont(.s14, .semibold).foregroundColor(RefColor.accentText).padding(.vertical, 6)
                }
            }
            .padding(.horizontal, 16).padding(.top, 10).padding(.bottom, 8)
            .background(RefColor.card.ignoresSafeArea(edges: .bottom))
        }
        .background(RefColor.pageBg)
    }
}

struct ChatView: View {
    @EnvironmentObject var store: AppStore
    @State private var inputText = ""
    @State private var showConsent = false
    @State private var consentChecked = false
    @State private var showQuota = false
    @State private var showDownvote = false
    @State private var downvoteReason = "內容唔準確"
    @State private var downvoteNote = ""

    private let suggestions = ["點樣陪 2 歲小朋友玩？", "幫我比較課程", "俾個週末親子活動建議"]
    private let downvoteReasons = ["內容唔準確", "太長", "太生硬", "答非所問"]

    var body: some View {
        VStack(spacing: 0) {
            HStack(spacing: 8) {
                Button { store.back() } label: {
                    Image(systemName: "chevron.left").font(.system(size: 20, weight: .semibold)).foregroundColor(RefColor.ink)
                        .frame(width: 32, height: 40)
                }
                Button { store.push("/proto/chat/pick") } label: {
                    HStack(spacing: 6) {
                        InitialDisc(text: store.selectedAdvisor.nameZh, size: 26, bg: RefColor.tint(named: store.selectedAdvisor.tint), ink: RefColor.tintInk(named: store.selectedAdvisor.tint))
                        Text(store.selectedAdvisor.nameZh).refFont(.s14, .semibold).foregroundColor(RefColor.ink).lineLimit(1)
                        Text("▾").refFont(.s12).foregroundColor(RefColor.inkSecondary)
                    }
                    .padding(.horizontal, 10).frame(height: 36).background(RefColor.card).clipShape(Capsule())
                    .overlay(Capsule().stroke(RefColor.hairline, lineWidth: 1))
                }
                .buttonStyle(.plain)
                Spacer()
                Button { showQuota = true } label: {
                    Text("模擬配額").refFont(.s12, .semibold).foregroundColor(RefColor.accentText)
                        .padding(.horizontal, 10).padding(.vertical, 8).background(RefColor.peachActionBg).clipShape(Capsule())
                }
            }
            .padding(.horizontal, 12).frame(height: 54).background(RefColor.pageBg)

            ScrollView {
                VStack(alignment: .leading, spacing: 14) {
                    HStack {
                        Spacer()
                        Text("建議話題").refFont(.s11).foregroundColor(RefColor.inkSecondary)
                        Spacer()
                    }
                    FlowLayout(spacing: 8) {
                        ForEach(suggestions, id: \.self) { s in
                            Button { sendMessage(s) } label: {
                                Text(s).refFont(.s12, .medium).foregroundColor(RefColor.accentText)
                                    .padding(.horizontal, 12).padding(.vertical, 10)
                                    .background(RefColor.card).clipShape(Capsule())
                                    .overlay(Capsule().stroke(RefColor.hairline, lineWidth: 1))
                            }.buttonStyle(.plain)
                        }
                    }

                    ForEach(Array(store.chatMessages.enumerated()), id: \.element.id) { idx, msg in
                        VStack(alignment: msg.isUser ? .trailing : .leading, spacing: 6) {
                            HStack {
                                if msg.isUser { Spacer(minLength: 56) }
                                Text(msg.text).refFont(.s14).foregroundColor(RefColor.ink)
                                    .padding(.horizontal, 14).padding(.vertical, 11)
                                    .background(msg.isUser ? RefColor.peachActionBg : RefColor.card)
                                    .clipShape(RoundedRectangle(cornerRadius: 18, style: .continuous))
                                    .overlay(RoundedRectangle(cornerRadius: 18).stroke(msg.isUser ? RefColor.peachActionBg : RefColor.hairlineCool, lineWidth: 1))
                                if !msg.isUser { Spacer(minLength: 32) }
                            }
                            if let card = msg.card {
                                Button { store.push(card.route) } label: {
                                    HStack(spacing: 10) {
                                        Image(systemName: "sparkles.square.filled.on.square").font(.system(size: 20)).foregroundColor(RefColor.accentText)
                                        VStack(alignment: .leading, spacing: 2) {
                                            Text(card.title).refFont(.s14, .semibold).foregroundColor(RefColor.ink)
                                            Text(card.subtitle).refFont(.s12).foregroundColor(RefColor.inkSecondary)
                                        }
                                        Spacer()
                                        Image(systemName: "chevron.right").font(.system(size: 13)).foregroundColor(RefColor.tabInactive)
                                    }
                                    .padding(12).frame(maxWidth: 300, alignment: .leading).cardStyle(radius: RefRadius.inner, border: RefColor.chipSelectedBorder)
                                }
                                .buttonStyle(.plain)
                            }
                            if !msg.isUser {
                                HStack(spacing: 14) {
                                    Button { toggleLike(idx) } label: {
                                        Image(systemName: msg.liked ? "hand.thumbsup.fill" : "hand.thumbsup").font(.system(size: 13)).foregroundColor(msg.liked ? RefColor.ctaStart : RefColor.tabInactive)
                                    }
                                    Button { showDownvote = true } label: {
                                        Image(systemName: "hand.thumbsdown").font(.system(size: 13)).foregroundColor(RefColor.tabInactive)
                                    }
                                }
                                .padding(.leading, 6)
                            }
                        }
                    }
                }
                .padding(16)
            }
            .scrollBounceBehavior(.basedOnSize)

            HStack(spacing: 10) {
                TextField("同顧問講兩句…", text: $inputText)
                    .refFont(.s14)
                    .padding(.horizontal, 14).frame(height: 44)
                    .background(RefColor.inputBg)
                    .clipShape(Capsule())
                    .submitLabel(.send)
                    .onSubmit { sendMessage(inputText) }
                Button { sendMessage(inputText) } label: {
                    Image(systemName: "arrow.up").font(.system(size: 20, weight: .bold)).foregroundColor(RefColor.white)
                        .frame(width: 48, height: 48).background(RefColor.ctaGradient).clipShape(Circle())
                }
                .disabled(inputText.trimmingCharacters(in: .whitespaces).isEmpty)
                .opacity(inputText.trimmingCharacters(in: .whitespaces).isEmpty ? 0.5 : 1)
            }
            .padding(.horizontal, 14).padding(.vertical, 10)
            .background(RefColor.card.ignoresSafeArea(edges: .bottom))
        }
        .background(RefColor.pageBg)
        .onAppear {
            if store.chatMessages.isEmpty {
                store.chatMessages = [ChatMessage(isUser: false, text: "Hello, \(store.userName)！今日想傾啲咩？")]
            }
            if !store.aiConsentGiven {
                showConsent = true
            }
        }
        .sheet(isPresented: $showConsent, onDismiss: {
            if !store.aiConsentGiven {
                store.goTab("/proto/home")
            }
        }) {
            VStack(alignment: .leading, spacing: 14) {
                Text("私隱政策聲明").refFont(.s22, .bold).foregroundColor(RefColor.ink)
                Text("喺開始同 AI 顧問傾計之前，想同你講聲點樣處理對話資料：").refFont(.s14).foregroundColor(RefColor.inkSecondary)
                VStack(alignment: .leading, spacing: 8) {
                    Text("・對話內容只用嚟為你產生即時育兒參考建議。").refFont(.s14).foregroundColor(RefColor.ink)
                    Text("・請避免輸入身份證號碼、銀行資料等敏感個人資料。").refFont(.s14).foregroundColor(RefColor.ink)
                    Text("・AI 建議只供參考，唔取代醫生或專業人士意見。").refFont(.s14).foregroundColor(RefColor.ink)
                }
                .padding(12).background(RefColor.privacyBoxBg).clipShape(RoundedRectangle(cornerRadius: RefRadius.inner))

                Button { consentChecked.toggle() } label: {
                    HStack(spacing: 10) {
                        Image(systemName: consentChecked ? "checkmark.square.fill" : "square").font(.system(size: 22)).foregroundColor(consentChecked ? RefColor.ctaStart : RefColor.tabInactive)
                        Text("我已閱讀並同意私隱政策聲明").refFont(.s14, .medium).foregroundColor(RefColor.ink)
                    }
                    .padding(.vertical, 6).contentShape(Rectangle())
                }
                .buttonStyle(.plain)

                AaPrimaryButton(title: "同意並開始", isEnabled: consentChecked) {
                    store.aiConsentGiven = true
                    showConsent = false
                }
                Button {
                    showConsent = false
                } label: {
                    Text("暫不").refFont(.s14, .semibold).foregroundColor(RefColor.inkSecondary).frame(maxWidth: .infinity).padding(.vertical, 6)
                }
            }
            .padding(20)
            .background(RefColor.card)
            .presentationBackground(RefColor.card)
            .presentationDetents([.fraction(0.62)])
            .presentationDragIndicator(.visible)
            .presentationCornerRadius(24)
            .interactiveDismissDisabled(!store.aiConsentGiven)
        }
        .sheet(isPresented: $showDownvote) {
            SheetPanel(title: "點踩反饋") {
                Text("選擇原因").refFont(.s14, .semibold).foregroundColor(RefColor.ink)
                FlowLayout(spacing: 8) {
                    ForEach(downvoteReasons, id: \.self) { r in
                        PillChip(title: r, selected: downvoteReason == r) { downvoteReason = r }
                    }
                }
                TextField("補充一句（可選）", text: $downvoteNote).refFont(.s14).padding(12).background(RefColor.inputBg).clipShape(RoundedRectangle(cornerRadius: RefRadius.field))
                AaPrimaryButton(title: "提交") {
                    showDownvote = false
                    downvoteNote = ""
                    store.showToast("多謝你嘅意見")
                }
            }
        }
        .sheet(isPresented: $showQuota) {
            if store.userTier == "ssvip" {
                SheetPanel(title: "SSVIP 無限配額") {
                    VStack(spacing: 12) {
                        Image(systemName: "infinity").font(.system(size: 34)).foregroundColor(RefColor.accentText)
                        Text("SSVIP 每日 AI 提問係無限（示範設定）").refFont(.s18, .bold).foregroundColor(RefColor.ink).multilineTextAlignment(.center)
                        Text("你而家係 SSVIP，唔會出現升級推廣或配額上限提示。").refFont(.s14).foregroundColor(RefColor.inkSecondary)
                        AaPrimaryButton(title: "知道啦") { showQuota = false }
                    }.frame(maxWidth: .infinity)
                }
            } else {
                let target = store.userTier == "free" ? "vip" : (store.userTier == "vip" ? "svip" : "ssvip")
                let quotaLabel = FakeData.membershipPlans.first(where: { $0.tier == target })?.dailyAiQuotaLabel ?? "更多"
                SheetPanel(title: "AI 次數用盡（模擬）") {
                    Text("今日免費體驗次數已用完（模擬）").refFont(.s18, .bold).foregroundColor(RefColor.ink)
                    Text("想繼續同 \(store.selectedAdvisor.nameZh) 深入傾計？升級至 \(target.uppercased()) 計劃，每日 AI 提問配額 \(quotaLabel)。")
                        .refFont(.s14).foregroundColor(RefColor.inkSecondary).lineSpacing(4)
                    AaPrimaryButton(title: "去開通 \(target.uppercased())") {
                        showQuota = false
                        store.push("/proto/vip?tier=\(target)")
                    }
                    Button { showQuota = false } label: {
                        Text("知道啦").refFont(.s14, .semibold).foregroundColor(RefColor.inkSecondary).frame(maxWidth: .infinity).padding(.vertical, 8)
                    }
                }
            }
        }
    }

    private func toggleLike(_ idx: Int) {
        guard store.chatMessages.indices.contains(idx) else { return }
        store.chatMessages[idx].liked.toggle()
        if store.chatMessages[idx].liked { store.showToast("多謝你嘅鼓勵") }
    }

    private func sendMessage(_ raw: String) {
        let trimmed = raw.trimmingCharacters(in: .whitespacesAndNewlines)
        guard !trimmed.isEmpty else { return }
        inputText = ""
        store.chatMessages.append(ChatMessage(isUser: true, text: trimmed))
        let snippet = String(trimmed.prefix(10))
        if trimmed.contains("課程") || trimmed.contains("比較") {
            store.chatMessages.append(ChatMessage(isUser: false, text: "關於「\(snippet)」，我建議你按小朋友年齡、地區同每節單價一齊比較。我幫你揀咗幾個課程，撳下面可以直接睇詳情同比較：",
                card: ChatCardLink(title: "比較精選課程", subtitle: "按節數與每節單價比較", route: "/proto/courses/compare")))
        } else if trimmed.contains("活動") || trimmed.contains("週末") || trimmed.contains("周末") {
            store.chatMessages.append(ChatMessage(isUser: false, text: "週末想帶小朋友放放電？「\(snippet)」呢類活動可以試下陶藝工作坊或者海濱定向，有時間彈性又好玩：",
                card: ChatCardLink(title: "本週親子活動精選", subtitle: "按時間、地區同分類篩選", route: "/proto/play/activities")))
        } else {
            store.chatMessages.append(ChatMessage(isUser: false, text: "你提到「\(snippet)」，不如由 5 分鐘嘅親子小遊戲開始！每天玩一個任務，觀察小朋友嘅反應就得，唔使急：",
                card: ChatCardLink(title: "7 天親子任務包", subtitle: FakeData.taskPack.title, route: "/proto/tasks")))
        }
    }
}

struct CalendarView: View {
    @EnvironmentObject var store: AppStore
    @State private var selectedDay = 1
    @State private var viewMode = "全部日曆"
    @State private var detailEvent: CalendareventsItem?
    @State private var showAdd = false
    @State private var showMonth = false
    @State private var newTitle = ""
    @State private var newTime = "15:00–16:00"
    @State private var newDay = 1
    @State private var newLocation = "屋企附近（示範）"

    private let cols = Array(repeating: GridItem(.flexible(), spacing: 0), count: 7)
    private let weekdayNames = ["一", "二", "三", "四", "五", "六", "日"]

    var body: some View {
        VStack(spacing: 0) {
            TopBarPlain(title: "全部日曆")
            ScrollView {
                VStack(alignment: .leading, spacing: 14) {
                    InfoCard {
                        HStack {
                            Button { store.showToast("已係示範月份（2026年12月以純視覺切換）") } label: {
                                Image(systemName: "chevron.left").font(.system(size: 16, weight: .semibold)).foregroundColor(RefColor.inkSecondary).frame(width: 32, height: 32)
                            }
                            Spacer()
                            Button { showMonth = true } label: {
                                Text(FakeData.meta.monthLabel).refFont(.s18, .bold).foregroundColor(RefColor.ink)
                            }
                            Spacer()
                            Button { store.showToast("已係示範月份 2027年1月") } label: {
                                Image(systemName: "chevron.right").font(.system(size: 16, weight: .semibold)).foregroundColor(RefColor.inkSecondary).frame(width: 32, height: 32)
                            }
                        }
                        LazyVGrid(columns: cols, spacing: 10) {
                            ForEach(weekdayNames, id: \.self) { w in
                                Text(w).refFont(.s12, .medium).foregroundColor(RefColor.inkSecondary).frame(maxWidth: .infinity)
                            }
                            ForEach(0..<4, id: \.self) { _ in
                                Color.clear.frame(height: 40)
                            }
                            ForEach(1...31, id: \.self) { d in
                                let hasEvents = store.calendarEvents.contains { $0.day == d }
                                Button { selectedDay = d } label: {
                                    VStack(spacing: 4) {
                                        ZStack {
                                            if selectedDay == d {
                                                Circle().fill(RefColor.ctaStart).frame(width: 34, height: 34)
                                            }
                                            Text("\(d)").refFont(.s14, selectedDay == d ? .bold : .medium).foregroundColor(selectedDay == d ? RefColor.white : RefColor.ink)
                                        }
                                        Circle().fill(hasEvents ? RefColor.brandOrange : Color.clear).frame(width: 5, height: 5)
                                    }
                                    .frame(maxWidth: .infinity, minHeight: 44)
                                    .contentShape(Rectangle())
                                }
                                .buttonStyle(.plain)
                            }
                        }
                    }

                    HStack {
                        Text("1月\(selectedDay)日（星期\(jan2027WeekdayLabel(day: selectedDay))）").refFont(.s18, .semibold).foregroundColor(RefColor.ink)
                        Spacer()
                    }
                    HStack(spacing: 8) {
                        PillChip(title: "全部日曆", selected: viewMode == "全部日曆") { viewMode = "全部日曆" }
                        PillChip(title: "日程列表", selected: viewMode == "日程列表") { viewMode = "日程列表" }
                        Spacer()
                        Button { store.push("/proto/calendar/helper") } label: {
                            Text("姐姐日程 ›").refFont(.s13, .semibold).foregroundColor(RefColor.accentText)
                                .padding(.horizontal, 12).padding(.vertical, 7).background(RefColor.peachActionBg).clipShape(Capsule())
                        }
                    }

                    let dayEvents = store.calendarEvents.filter { $0.day == selectedDay }
                    if dayEvents.isEmpty {
                        EmptyStateCard(title: "當日未有日程", subtitle: "撳下面「新增日程」加一個親子安排。", buttonLabel: nil, onButton: nil)
                    } else {
                        ForEach(dayEvents, id: \.id) { ev in
                            Button { detailEvent = ev } label: {
                                HStack(spacing: 12) {
                                    RoundedRectangle(cornerRadius: 2).fill(ev.kind == "custom" ? RefColor.eventBarOrange : RefColor.eventBarGreen).frame(width: 4, height: 52)
                                    VStack(alignment: .leading, spacing: 4) {
                                        Text(ev.title).refFont(.s16, .semibold).foregroundColor(RefColor.ink)
                                        Text("\(ev.timeLabel)・\(ev.location)").refFont(.s12).foregroundColor(RefColor.inkSecondary)
                                    }
                                    Spacer()
                                    Image(systemName: "chevron.right").font(.system(size: 14)).foregroundColor(RefColor.tabInactive)
                                }
                                .padding(12).cardStyle(radius: RefRadius.card)
                            }
                            .buttonStyle(.plain)
                        }
                    }
                    AaPrimaryButton(title: "＋ 新增日程", icon: "plus") { newDay = selectedDay; showAdd = true }
                }
                .padding(16)
            }
            .scrollBounceBehavior(.basedOnSize)
        }
        .background(RefColor.pageBg)
        .sheet(item: $detailEvent) { ev in
            SheetPanel(title: "日程詳情") {
                Text(ev.title).refFont(.s20, .bold).foregroundColor(RefColor.ink)
                KeyValueRow(key: "日期", value: "1月\(ev.day)日")
                KeyValueRow(key: "時間", value: ev.timeLabel)
                KeyValueRow(key: "地點", value: ev.location)
                KeyValueRow(key: "類型", value: ev.kind == "custom" ? "自訂日程" : "系統日程")
                AaPrimaryButton(title: "查看相關活動") {
                    detailEvent = nil
                    store.push("/proto/play/activities")
                }
            }
        }
        .sheet(isPresented: $showAdd) {
            SheetPanel(title: "新增日程") {
                TextField("日程名稱，例如：親子公園散步", text: $newTitle).refFont(.s14).padding(12).background(RefColor.inputBg).clipShape(RoundedRectangle(cornerRadius: RefRadius.field))
                TextField("時間，例如：15:00–16:00", text: $newTime).refFont(.s14).padding(12).background(RefColor.inputBg).clipShape(RoundedRectangle(cornerRadius: RefRadius.field))
                Stepper("1月 \(newDay) 日", value: $newDay, in: 1...31).refFont(.s16, .semibold)
                TextField("地點", text: $newLocation).refFont(.s14).padding(12).background(RefColor.inputBg).clipShape(RoundedRectangle(cornerRadius: RefRadius.field))
                AaPrimaryButton(title: "儲存", isEnabled: !newTitle.trimmingCharacters(in: .whitespaces).isEmpty) {
                    store.addCalendarEvent(title: newTitle, timeLabel: newTime, day: newDay, location: newLocation)
                    selectedDay = newDay
                    showAdd = false
                    store.showToast("已新增日程")
                }
            }
        }
        .sheet(isPresented: $showMonth) {
            SheetPanel(title: "選擇月份（示範）") {
                ForEach(["2026年11月", "2026年12月", "2027年1月"], id: \.self) { m in
                    FilterOptionRow(label: m, selected: m == "2027年1月") { showMonth = false }
                }
            }
        }
    }
}

struct CalendarHelperView: View {
    @EnvironmentObject var store: AppStore
    @State private var tab: String
    @State private var weekOffset = 0
    @State private var selectedWeekday = 5
    @State private var selectedChildId: String
    @State private var dayOffset = 0
    @State private var sheet: String?
    @State private var chatDraft = ""
    @State private var pickedHolidayDay = "星期日"
    @State private var pickedHolidayName = "農曆年初一（示例）"

    init(route: RouteItem) {
        let t = route.params["tab"] ?? "schedule"
        let mapped: String
        switch t {
        case "child-records", "小朋友紀錄", "logs": mapped = "child-records"
        case "leave", "放假": mapped = "leave"
        case "chores", "家務": mapped = "chores"
        default: mapped = "schedule"
        }
        _tab = State(initialValue: mapped)
        _selectedChildId = State(initialValue: route.params["child"] ?? (mapped == "child-records" ? "c3" : "c3"))
    }

    var body: some View {
        VStack(spacing: 0) {
            TopBarPlain(title: "姐姐日程", rightLabel: "姐姐視角") {
                store.switchRole("helper")
            }
            VStack(spacing: 8) {
                SegmentedTabs(options: [("schedule", "日程"), ("leave", "放假"), ("chores", "家務"), ("child-records", "小朋友紀錄")], selected: $tab)
            }
            .padding(.horizontal, 16).padding(.vertical, 8)
            .background(RefColor.pageBg)

            ScrollView {
                VStack(alignment: .leading, spacing: 12) {
                    if tab == "schedule" { scheduleTab }
                    else if tab == "leave" { leaveTab }
                    else if tab == "chores" { choresTab }
                    else { childRecordsTab }
                }
                .padding(16)
            }
            .scrollBounceBehavior(.basedOnSize)
        }
        .background(RefColor.pageBg)
        .sheet(item: Binding(get: { sheet.map { SheetId(id: $0) } }, set: { sheet = $0?.id })) { item in
            switch item.id {
            case "chat":
                SheetPanel(title: "與 Siti 對話") {
                    VStack(alignment: .leading, spacing: 8) {
                        ForEach(store.leaveMessages) { m in
                            HStack {
                                if m.isFromUser { Spacer() }
                                VStack(alignment: m.isFromUser ? .trailing : .leading, spacing: 2) {
                                    Text(m.text).refFont(.s14).foregroundColor(RefColor.ink)
                                        .padding(10).background(m.isFromUser ? RefColor.peachActionBg : RefColor.peachSoft).clipShape(RoundedRectangle(cornerRadius: 14))
                                    Text(m.timeLabel).refFont(.s11).foregroundColor(RefColor.inkSecondary)
                                }
                                if !m.isFromUser { Spacer() }
                            }
                        }
                    }
                    HStack(spacing: 8) {
                        TextField("輸入訊息…", text: $chatDraft).refFont(.s14).padding(10).background(RefColor.inputBg).clipShape(Capsule())
                        Button {
                            let t = chatDraft.trimmingCharacters(in: .whitespaces)
                            guard !t.isEmpty else { return }
                            store.leaveMessages.append(LocalMessage(text: t, isFromUser: true, timeLabel: "剛剛"))
                            chatDraft = ""
                        } label: {
                            Image(systemName: "arrow.up.circle.fill").font(.system(size: 28)).foregroundColor(RefColor.ctaStart)
                        }
                    }
                }
            case "restday":
                SheetPanel(title: "調動休息日") {
                    ForEach(["星期日", "星期一", "星期二"], id: \.self) { d in
                        FilterOptionRow(label: "每週固定休息：逢\(d)", selected: pickedHolidayDay == d) {
                            pickedHolidayDay = d
                            store.holidayNote = "固定休息日已調動至逢\(d)（示範）"
                            sheet = nil
                            store.showToast(store.holidayNote)
                        }
                    }
                }
            default:
                SheetPanel(title: "記錄法定假日") {
                    ForEach(["農曆年初一（示例）", "復活節假期（示例）", "聖誕節（示例）"], id: \.self) { h in
                        FilterOptionRow(label: h, selected: pickedHolidayName == h) {
                            pickedHolidayName = h
                            store.holidayNote = "已記錄假期：\(h)"
                            sheet = nil
                            store.showToast(store.holidayNote)
                        }
                    }
                }
            }
        }
    }

    private var scheduleTab: some View {
        let weekDays = helperWeekDays(weekOffset: weekOffset)
        let selectedCell = weekDays[selectedWeekday]
        let weekdayText = ["一", "二", "三", "四", "五", "六", "日"][selectedWeekday]
        let events = FakeData.sisEvents.filter { $0.weekOffset == weekOffset && $0.weekday == selectedWeekday }

        return Group {
            InfoCard {
                HStack {
                    Button { withAnimation { weekOffset = max(-1, weekOffset - 1) } } label: {
                        Image(systemName: "chevron.left").font(.system(size: 18, weight: .semibold)).foregroundColor(weekOffset > -1 ? RefColor.accentText : RefColor.chipPlainBorder)
                            .frame(width: 36, height: 36).background(RefColor.peachSoft).clipShape(Circle())
                    }
                    .disabled(weekOffset <= -1)
                    Spacer()
                    Text(helperWeekRangeLabel(weekOffset: weekOffset)).refFont(.s16, .bold).foregroundColor(RefColor.ink)
                    Spacer()
                    Button { withAnimation { weekOffset = min(1, weekOffset + 1) } } label: {
                        Image(systemName: "chevron.right").font(.system(size: 18, weight: .semibold)).foregroundColor(weekOffset < 1 ? RefColor.accentText : RefColor.chipPlainBorder)
                            .frame(width: 36, height: 36).background(RefColor.peachSoft).clipShape(Circle())
                    }
                    .disabled(weekOffset >= 1)
                }
                HStack(spacing: 0) {
                    ForEach(weekDays, id: \.weekdayIndex) { cell in
                        Button { selectedWeekday = cell.weekdayIndex } label: {
                            VStack(spacing: 6) {
                                Text(["一", "二", "三", "四", "五", "六", "日"][cell.weekdayIndex]).refFont(.s12).foregroundColor(RefColor.inkSecondary)
                                ZStack {
                                    if selectedWeekday == cell.weekdayIndex {
                                        RoundedRectangle(cornerRadius: 18).fill(RefColor.dateBlobPeach).frame(width: 38, height: 38)
                                    }
                                    Text("\(cell.day)").refFont(.s16, selectedWeekday == cell.weekdayIndex ? .bold : .medium)
                                        .foregroundColor(selectedWeekday == cell.weekdayIndex ? RefColor.accentText : RefColor.ink)
                                }
                            }
                            .frame(maxWidth: .infinity).padding(.vertical, 4).contentShape(Rectangle())
                        }
                        .buttonStyle(.plain)
                    }
                }
            }

            if store.joinedSisCalendar {
                HStack {
                    Image(systemName: "checkmark.circle.fill").font(.system(size: 16)).foregroundColor(RefColor.joinedInk)
                    Text("✓ 已加入姐姐日程").refFont(.s14, .semibold).foregroundColor(RefColor.joinedInk)
                    Spacer()
                }
                .padding(12).background(RefColor.joinedBg).clipShape(RoundedRectangle(cornerRadius: RefRadius.inner))
            } else {
                Button {
                    store.joinedSisCalendar = true
                    store.showToast("已加入姐姐日程")
                } label: {
                    Text("＋ 加入姐姐日程").refFont(.s14, .semibold).foregroundColor(RefColor.accentText)
                        .frame(maxWidth: .infinity).padding(.vertical, 12).cardStyle(radius: RefRadius.pill)
                }
                .buttonStyle(.plain)
            }

            HStack {
                Text("\(selectedCell.month)月\(selectedCell.day)日（星期\(weekdayText)）").refFont(.s16, .semibold).foregroundColor(RefColor.ink)
                Spacer()
                Text("\(events.count) 項安排").refFont(.s13).foregroundColor(RefColor.inkSecondary)
            }

            if events.isEmpty {
                EmptyStateCard(title: "當日未有安排", subtitle: "切換其他星期幾或者上星期／下星期睇吓。")
            } else {
                ForEach(events, id: \.id) { ev in
                    HStack(spacing: 12) {
                        RoundedRectangle(cornerRadius: 2).fill(ev.tone == "green" ? RefColor.eventBarGreen : RefColor.eventBarOrange).frame(width: 4)
                        VStack(spacing: 2) {
                            Text(ev.start).refFont(.s14, .bold).foregroundColor(RefColor.ink)
                            Text(ev.end).refFont(.s12).foregroundColor(RefColor.inkSecondary)
                        }
                        .frame(width: 50, alignment: .leading)
                        VStack(alignment: .leading, spacing: 6) {
                            Text(ev.title).refFont(.s16, .semibold).foregroundColor(RefColor.ink)
                            Text(ev.subtitle).refFont(.s13).foregroundColor(RefColor.inkSecondary).lineLimit(2)
                        }
                        Spacer(minLength: 4)
                    }
                    .padding(14)
                    .cardStyle(radius: RefRadius.inner)
                }
            }

            AaPrimaryButton(title: "開啟日曆") { store.push("/proto/calendar") }
        }
    }

    private var leaveTab: some View {
        Group {
            Text("休息日與假期").refFont(.s20, .semibold).foregroundColor(RefColor.ink)
            InfoCard {
                HStack(spacing: 12) {
                    InitialDisc(text: FakeData.helper.initial, size: 48, bg: RefColor.peachActionBg, ink: RefColor.accentText)
                    VStack(alignment: .leading, spacing: 4) {
                        Text(FakeData.helper.name).refFont(.s18, .semibold).foregroundColor(RefColor.ink)
                        Text("固定休息日").refFont(.s13).foregroundColor(RefColor.inkSecondary)
                    }
                    Spacer()
                    StatusPill(text: FakeData.helper.restDayLabel, bg: RefColor.peachSoft, ink: RefColor.peachActionText)
                }
                if !store.holidayNote.isEmpty {
                    Text(store.holidayNote).refFont(.s12).foregroundColor(RefColor.accentText)
                }
            }
            InfoCard {
                HStack {
                    Text("放假申請").refFont(.s16, .semibold).foregroundColor(RefColor.ink)
                    Spacer()
                    StatusPill(text: "✓已同意", bg: RefColor.successSoft, ink: RefColor.successInk)
                }
                HStack(spacing: 8) {
                    VStack(alignment: .leading, spacing: 4) {
                        Text("開始").refFont(.s11).foregroundColor(RefColor.inkSecondary)
                        Text("\(FakeData.helper.startWeekdayLabel)").refFont(.s12).foregroundColor(RefColor.ink)
                        Text(FakeData.helper.startDateLabel).refFont(.s18, .bold).foregroundColor(RefColor.ink)
                    }
                    .frame(maxWidth: .infinity, alignment: .leading)
                    Image(systemName: "arrow.right").font(.system(size: 16)).foregroundColor(RefColor.accentText)
                    VStack(alignment: .leading, spacing: 4) {
                        Text("結束").refFont(.s11).foregroundColor(RefColor.inkSecondary)
                        Text("\(FakeData.helper.endWeekdayLabel)").refFont(.s12).foregroundColor(RefColor.ink)
                        Text(FakeData.helper.endDateLabel).refFont(.s18, .bold).foregroundColor(RefColor.ink)
                    }
                    .frame(maxWidth: .infinity, alignment: .leading)
                }
                .padding(12).background(RefColor.peachSoft).clipShape(RoundedRectangle(cornerRadius: RefRadius.inner))
                Text("原因：\(FakeData.helper.reason)").refFont(.s14).foregroundColor(RefColor.ink)
                Button { sheet = "chat" } label: {
                    Text("對話").refFont(.s14, .semibold).foregroundColor(RefColor.peachActionText)
                        .frame(maxWidth: .infinity).frame(height: 40).background(RefColor.peachActionBg).clipShape(Capsule())
                }
            }
            Text("管理假期").refFont(.s18, .semibold).foregroundColor(RefColor.ink)
            HStack(spacing: 12) {
                Button { sheet = "restday" } label: {
                    VStack(alignment: .leading, spacing: 8) {
                        Image(systemName: "calendar.badge.clock").font(.system(size: 22)).foregroundColor(RefColor.accentText)
                        Text("調動休息日").refFont(.s16, .semibold).foregroundColor(RefColor.ink)
                        Text("揀每週固定休息日").refFont(.s12).foregroundColor(RefColor.inkSecondary)
                    }
                    .padding(16).frame(maxWidth: .infinity, alignment: .leading).cardStyle(radius: RefRadius.card)
                }.buttonStyle(.plain)
                Button { sheet = "holiday" } label: {
                    VStack(alignment: .leading, spacing: 8) {
                        Image(systemName: "sun.max.fill").font(.system(size: 22)).foregroundColor(RefColor.brandOrange)
                        Text("記錄法定假日").refFont(.s16, .semibold).foregroundColor(RefColor.ink)
                        Text("新增公眾假期日期").refFont(.s12).foregroundColor(RefColor.inkSecondary)
                    }
                    .padding(16).frame(maxWidth: .infinity, alignment: .leading).cardStyle(radius: RefRadius.card)
                }.buttonStyle(.plain)
            }
        }
    }

    private var choresTab: some View {
        Group {
            Text("家務清單").refFont(.s20, .semibold).foregroundColor(RefColor.ink)
            Text("此分頁 Figma 未有畫面，以簡潔示範清單補足導航").refFont(.s12).foregroundColor(RefColor.inkSecondary)
            ForEach(store.sisChores.indices, id: \.self) { idx in
                Button {
                    store.sisChores[idx].done.toggle()
                } label: {
                    HStack(spacing: 12) {
                        Image(systemName: store.sisChores[idx].done ? "checkmark.circle.fill" : "circle").font(.system(size: 22)).foregroundColor(store.sisChores[idx].done ? RefColor.ctaStart : RefColor.tabInactive)
                        Text(store.sisChores[idx].title).refFont(.s16).foregroundColor(RefColor.ink)
                        Spacer()
                    }
                    .padding(14).cardStyle(radius: RefRadius.card).contentShape(Rectangle())
                }.buttonStyle(.plain)
            }
        }
    }

    private var childRecordsTab: some View {
        let currentChild = store.children.first(where: { $0.id == selectedChildId }) ?? store.children[2]
        let logs = store.babyLogs.filter { $0.childId == selectedChildId && $0.dayOffset == dayOffset }
        return Group {
            Text("小朋友紀錄").refFont(.s20, .semibold).foregroundColor(RefColor.ink)
            Text("睇返飲食、瞓覺同用藥紀錄。").refFont(.s13).foregroundColor(RefColor.inkSecondary)
            HStack(spacing: 8) {
                ForEach(Array(store.children.prefix(3)), id: \.id) { c in
                    let sel = selectedChildId == c.id
                    Button {
                        selectedChildId = c.id
                        store.selectedChildRecordId = c.id
                    } label: {
                        HStack(spacing: 6) {
                            InitialDisc(text: c.name, size: 28, bg: sel ? RefColor.white : RefColor.peachSoft, ink: RefColor.accentText)
                            Text(c.name).refFont(.s14, sel ? .semibold : .medium).foregroundColor(sel ? RefColor.accentText : RefColor.ink)
                        }
                        .padding(.horizontal, 12).frame(height: 44)
                        .background(sel ? RefColor.peachActionBg : RefColor.card)
                        .clipShape(Capsule())
                        .overlay(Capsule().stroke(sel ? RefColor.chipChildBorder : RefColor.chipPlainBorder, lineWidth: 1))
                    }
                    .buttonStyle(.plain)
                }
            }
            HStack {
                Button { dayOffset = max(-2, dayOffset - 1) } label: {
                    Image(systemName: "chevron.left").font(.system(size: 18, weight: .semibold)).foregroundColor(dayOffset > -2 ? RefColor.accentText : RefColor.chipPlainBorder)
                        .frame(width: 40, height: 40)
                }.disabled(dayOffset <= -2)
                Spacer()
                Text(relativeDayLabel(dayOffset: dayOffset)).refFont(.s16, .bold).foregroundColor(RefColor.ink)
                Spacer()
                Button { dayOffset = min(0, dayOffset + 1) } label: {
                    Image(systemName: "chevron.right").font(.system(size: 18, weight: .semibold)).foregroundColor(dayOffset < 0 ? RefColor.accentText : RefColor.chipPlainBorder)
                        .frame(width: 40, height: 40)
                }.disabled(dayOffset >= 0)
            }
            .padding(8).cardStyle(radius: RefRadius.card)

            if logs.isEmpty {
                VStack(spacing: 10) {
                    refImage("eee_fab").resizable().scaledToFit().frame(width: 72, height: 72)
                    Text("\(currentChild.name) 今日未有紀錄").refFont(.s16, .semibold).foregroundColor(RefColor.ink)
                    Text("姐姐用手機嘅「Log」記低之後，呢度就會見到。").refFont(.s13).foregroundColor(RefColor.inkSecondary).multilineTextAlignment(.center)
                }
                .frame(maxWidth: .infinity).padding(20).cardStyle(radius: RefRadius.card)
            } else {
                ForEach(logs, id: \.id) { log in
                    InfoCard {
                        HStack(spacing: 12) {
                            ZStack {
                                RoundedRectangle(cornerRadius: 12).fill(RefColor.peachActionBg).frame(width: 44, height: 44)
                                Image(systemName: babyKindIcon(log.kind)).font(.system(size: 20)).foregroundColor(RefColor.accentText)
                            }
                            VStack(alignment: .leading, spacing: 4) {
                                HStack(spacing: 8) {
                                    Text(babyKindLabel(log.kind)).refFont(.s12, .semibold).foregroundColor(RefColor.accentText)
                                    Text(log.timeLabel).refFont(.s12).foregroundColor(RefColor.inkSecondary)
                                }
                                Text(log.summary).refFont(.s14, .medium).foregroundColor(RefColor.ink)
                                Text("記錄人：\(log.byLabel)").refFont(.s11).foregroundColor(RefColor.inkSecondary)
                            }
                            Spacer()
                        }
                    }
                }
            }

            HStack(spacing: 10) {
                Button {
                    store.addBabyLog(childId: selectedChildId, kind: "bottle", summary: "樽餵 120 mL（預覽新增）", timeLabel: "剛剛", byLabel: "姐姐 Siti", dayOffset: dayOffset)
                    store.showToast("已模擬姐姐記一筆")
                } label: {
                    Text("模擬姐姐記一筆").refFont(.s13, .semibold).foregroundColor(RefColor.accentText)
                        .frame(maxWidth: .infinity).padding(.vertical, 12).background(RefColor.peachActionBg).clipShape(Capsule())
                }
                Button {
                    store.selectedChildRecordId = selectedChildId
                    store.switchRole("helper")
                    store.push("/proto/helper/log")
                } label: {
                    Text("去姐姐 Log 頁").refFont(.s13, .semibold).foregroundColor(RefColor.accentText)
                        .frame(maxWidth: .infinity).padding(.vertical, 12).cardStyle(radius: RefRadius.pill)
                }
            }
        }
    }
}

extension CalendareventsItem: Identifiable {}
