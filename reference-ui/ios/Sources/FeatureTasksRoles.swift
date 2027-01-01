import SwiftUI

struct TasksHomeView: View {
    @EnvironmentObject var store: AppStore
    private var pack: TaskPackItem { FakeData.taskPack }

    var body: some View {
        VStack(spacing: 0) {
            TopBarPlain(title: "任務")
            ScrollView {
                VStack(alignment: .leading, spacing: 14) {
                    InfoCard {
                        HStack {
                            StatusPill(text: pack.ageLabel, bg: RefColor.peachActionBg, ink: RefColor.accentText)
                            Spacer()
                            Text("7 天任務包").refFont(.s12).foregroundColor(RefColor.inkSecondary)
                        }
                        Text(pack.title).refFont(.s22, .bold).foregroundColor(RefColor.ink)
                        Text(taskProgressLabel(completedDays: store.taskCompletedDays, totalDays: pack.totalDays)).refFont(.s14, .semibold).foregroundColor(RefColor.accentText)
                        GeometryReader { geo in
                            ZStack(alignment: .leading) {
                                Capsule().fill(RefColor.progressTrack).frame(height: 10)
                                Capsule().fill(RefColor.ctaGradient).frame(width: max(6, geo.size.width * CGFloat(store.taskCompletedDays) / CGFloat(pack.totalDays)), height: 10)
                            }
                        }.frame(height: 10)
                        if shouldShowOutcomesBadge(outcomesHeading: store.taskPackOutcomesHeading), let heading = store.taskPackOutcomesHeading {
                            HStack(spacing: 6) {
                                Image(systemName: "star.fill").font(.system(size: 12)).foregroundColor(RefColor.plannedRing)
                                Text(heading).refFont(.s12, .medium).foregroundColor(RefColor.plannedInk)
                            }
                            .padding(8).background(RefColor.plannedSoft).clipShape(RoundedRectangle(cornerRadius: RefRadius.tag))
                        }
                        AaPrimaryButton(title: nextDayLabel(completedDays: store.taskCompletedDays, totalDays: pack.totalDays)) {
                            let next = min(pack.totalDays, max(1, store.taskCompletedDays + 1))
                            store.push("/proto/tasks/day/\(next)")
                        }
                        Toggle("預覽 outcomesHeading 非空時顯示徽章（預設 nil 隱藏）", isOn: $store.showOutcomeDemoHeading).refFont(.s12).tint(RefColor.ctaStart)
                    }

                    Text("7 天日程").refFont(.s20, .semibold).foregroundColor(RefColor.ink)
                    ForEach(pack.days, id: \.day) { d in
                        let unlocked = taskDayUnlocked(day: d.day, completedDays: store.taskCompletedDays)
                        let done = d.day <= store.taskCompletedDays
                        Button {
                            if unlocked { store.push("/proto/tasks/day/\(d.day)") } else { store.showToast("完成前一日任務後就會解鎖第 \(d.day) 天") }
                        } label: {
                            HStack(spacing: 12) {
                                ZStack {
                                    Circle().fill(done ? RefColor.successSoft : (unlocked ? RefColor.peachActionBg : RefColor.coolChipBg)).frame(width: 40, height: 40)
                                    if done {
                                        Image(systemName: "checkmark").font(.system(size: 16, weight: .bold)).foregroundColor(RefColor.successInk)
                                    } else if unlocked {
                                        Text("\(d.day)").refFont(.s16, .bold).foregroundColor(RefColor.accentText)
                                    } else {
                                        Image(systemName: "lock.fill").font(.system(size: 14)).foregroundColor(RefColor.tabInactive)
                                    }
                                }
                                VStack(alignment: .leading, spacing: 4) {
                                    Text("第 \(d.day) 天・\(d.title)").refFont(.s16, .semibold).foregroundColor(RefColor.ink)
                                    Text("\(d.durationLabel)・\(d.needLabel)").refFont(.s12).foregroundColor(RefColor.inkSecondary)
                                }
                                Spacer()
                                Image(systemName: "chevron.right").font(.system(size: 14)).foregroundColor(RefColor.tabInactive)
                            }
                            .padding(14).cardStyle(radius: RefRadius.card).contentShape(Rectangle())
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

struct TaskDayView: View {
    @EnvironmentObject var store: AppStore
    let dayNumber: Int
    @State private var supportExpanded = false

    private var dayItem: TaskDayItem {
        FakeData.taskPack.days.first(where: { $0.day == dayNumber }) ?? FakeData.taskPack.days[0]
    }

    private var isCompleted: Bool { store.taskCompletedDays >= dayItem.day }

    var body: some View {
        let item = dayItem
        let unlocked = taskDayUnlocked(day: item.day, completedDays: store.taskCompletedDays) || isCompleted
        VStack(spacing: 0) {
            TopBarPlain(title: "第 \(item.day) 天")
            ScrollView {
                VStack(alignment: .leading, spacing: 14) {
                    if !unlocked {
                        EmptyStateCard(title: "第 \(item.day) 天未解鎖", subtitle: "先完成之前嘅日子就可以打開呢一日。", buttonLabel: "返回任務包") { store.goTab("/proto/tasks") }
                    } else {
                        InfoCard(title: item.title) {
                            Text(item.durationLabel).refFont(.s13).foregroundColor(RefColor.inkSecondary)
                            HStack(spacing: 8) {
                                Text(item.script).refFont(.s16, .semibold).foregroundColor(RefColor.scriptPurple).padding(12)
                                    .frame(maxWidth: .infinity, alignment: .leading).background(RefColor.lavenderSoft).clipShape(RoundedRectangle(cornerRadius: 12))
                            }
                            Text(item.needLabel).refFont(.s12, .medium).foregroundColor(RefColor.ink)
                                .padding(.horizontal, 10).padding(.vertical, 6).background(RefColor.white)
                                .clipShape(RoundedRectangle(cornerRadius: RefRadius.tag)).overlay(RoundedRectangle(cornerRadius: RefRadius.tag).stroke(RefColor.hairline, lineWidth: 1))
                        }
                        InfoCard(title: "遊戲步驟") {
                            ForEach(Array(item.steps.enumerated()), id: \.offset) { idx, s in
                                VStack(alignment: .leading, spacing: 4) {
                                    Text("\(idx + 1). \(s.heading)").refFont(.s16, .semibold).foregroundColor(RefColor.ink)
                                    Text(s.body).refFont(.s14).foregroundColor(RefColor.inkSecondary).lineSpacing(3)
                                }
                                .padding(.bottom, 6)
                            }
                        }
                        InfoCard(title: "小朋友嘅反應") {
                            Text("揀一個最接近嘅反應，睇下建議回應：").refFont(.s13).foregroundColor(RefColor.inkSecondary)
                            ForEach(Array(item.reactions.enumerated()), id: \.offset) { idx, r in
                                FilterOptionRow(label: r, selected: store.taskReactions[item.day] == idx) {
                                    store.taskReactions[item.day] = idx
                                }
                            }
                            if let selectedIdx = store.taskReactions[item.day], item.responses.indices.contains(selectedIdx) {
                                Text(item.responses[selectedIdx]).refFont(.s14, .medium).foregroundColor(RefColor.accentText)
                                    .padding(12).frame(maxWidth: .infinity, alignment: .leading).background(RefColor.peachActionBg).clipShape(RoundedRectangle(cornerRadius: RefRadius.inner))
                            }
                            PillChip(title: supportExpanded ? "收起「孩子還不想做？」" : "孩子還不想做？", selected: supportExpanded) {
                                supportExpanded.toggle()
                            }
                            if supportExpanded {
                                Text(reluctanceBodyText(refusal: item.refusal)).refFont(.s14).foregroundColor(RefColor.ink)
                                    .padding(12).frame(maxWidth: .infinity, alignment: .leading).background(RefColor.peachSoft).clipShape(RoundedRectangle(cornerRadius: RefRadius.inner))
                            }
                        }

                        if isCompleted {
                            VStack(alignment: .leading, spacing: 12) {
                                Text("第 \(item.day) 天完成！").refFont(.s20, .bold).foregroundColor(RefColor.successInk)
                                Text(taskProgressLabel(completedDays: store.taskCompletedDays, totalDays: FakeData.taskPack.totalDays)).refFont(.s16, .semibold).foregroundColor(RefColor.ink)
                                AaPrimaryButton(title: nextDayLabel(completedDays: store.taskCompletedDays, totalDays: FakeData.taskPack.totalDays)) {
                                    if store.taskCompletedDays < FakeData.taskPack.totalDays {
                                        store.push("/proto/tasks/day/\(store.taskCompletedDays + 1)")
                                    } else {
                                        store.goTab("/proto/tasks")
                                    }
                                }
                                Button { store.goTab("/proto/tasks") } label: {
                                    Text("返回任務包").refFont(.s14, .semibold).foregroundColor(RefColor.accentText).frame(maxWidth: .infinity)
                                }
                            }
                            .padding(16).cardStyle(radius: RefRadius.card, border: RefColor.liveRing)
                        } else {
                            AaPrimaryButton(title: "完成今日任務") {
                                store.completeTaskDay(item.day)
                                store.showToast("完成第 \(item.day) 天！")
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

struct TasksMineView: View {
    @EnvironmentObject var store: AppStore

    var body: some View {
        VStack(spacing: 0) {
            TopBarPlain(title: "我的任務包")
            ScrollView {
                VStack(spacing: 14) {
                    InfoCard(title: FakeData.taskPack.title) {
                        KeyValueRow(key: FakeData.taskPack.ageLabel, value: taskProgressLabel(completedDays: store.taskCompletedDays, totalDays: 7))
                        AaPrimaryButton(title: "繼續任務包") { store.push("/proto/tasks") }
                    }
                }
                .padding(16)
            }
        }
        .background(RefColor.pageBg)
    }
}

struct ModeShellHeader: View {
    @EnvironmentObject var store: AppStore
    let roleId: String
    let personName: String
    let subtitle: String

    private var roleItem: RolesItem {
        FakeData.roles.first(where: { $0.id == roleId }) ?? FakeData.roles[0]
    }

    var body: some View {
        VStack(alignment: .leading, spacing: 12) {
            HStack {
                StatusPill(text: store.lang == .en ? roleItem.labelEn : roleItem.labelZh, bg: RefColor.white, ink: RefColor.accentText)
                Spacer()
                if roleId == "helper" {
                    Button { store.setLanguage(store.lang == .en ? .zhHK : .en) } label: {
                        Text(store.lang == .en ? "中文" : "EN").refFont(.s12, .semibold).foregroundColor(RefColor.accentText)
                            .padding(.horizontal, 10).padding(.vertical, 6).background(RefColor.white).clipShape(Capsule())
                    }
                }
                Button { store.push("/proto/hub") } label: {
                    Text("切換角色").refFont(.s12, .semibold).foregroundColor(RefColor.accentText)
                        .padding(.horizontal, 10).padding(.vertical, 6).background(RefColor.white).clipShape(Capsule())
                }
            }
            HStack {
                InitialDisc(text: personName, size: 52, bg: RefColor.white, ink: RefColor.accentText)
                VStack(alignment: .leading, spacing: 4) {
                    Text("你好，\(personName)").refFont(.s22, .bold).foregroundColor(RefColor.ink)
                    Text(subtitle).refFont(.s13).foregroundColor(RefColor.inkSecondary)
                }
                Spacer()
            }
            Button { store.switchRole("parent") } label: {
                Text("切回家長模式 Home").refFont(.s12, .semibold).foregroundColor(RefColor.accentText)
            }
        }
        .padding(.horizontal, 16).padding(.vertical, 14)
        .background(RefColor.meBandGradient)
    }
}

struct HelperView: View {
    @EnvironmentObject var store: AppStore
    @State private var range = "today"
    @State private var showLeaveSheet = false
    @State private var leaveReason = "返屋企（示範）"

    private let planRows = [
        ("p1", "09:00", "準備早餐同小朋友餐具", "today"),
        ("p2", "11:00", "陪晴晴去公園行一圈", "today"),
        ("p3", "15:00", "接 Ethan 放學", "week"),
        ("p4", "星期五", "大掃除同換床單", "month")
    ]

    var body: some View {
        VStack(spacing: 0) {
            ModeShellHeader(roleId: "helper", personName: "Siti", subtitle: store.lang == .en ? "Today's plan・Family helper board" : "今日安排・家庭姐姐日程")
            ScrollView {
                VStack(alignment: .leading, spacing: 14) {
                    Text(L.t("helper.todayPlan", lang: store.lang)).refFont(.s20, .semibold).foregroundColor(RefColor.ink)
                    HStack(spacing: 8) {
                        ForEach([("today", "helper.today"), ("week", "helper.days7"), ("month", "helper.days30")], id: \.0) { r, key in
                            PillChip(title: L.t(key, lang: store.lang), selected: range == r) { range = r }
                        }
                    }
                    ForEach(planRows.filter { range != "today" || $0.3 == "today" }, id: \.0) { row in
                        let done = store.helperDoneIds.contains(row.0)
                        InfoCard {
                            HStack {
                                Text(row.1).refFont(.s14, .bold).foregroundColor(RefColor.accentText).frame(width: 54, alignment: .leading)
                                Text(row.2).refFont(.s14, .medium).foregroundColor(RefColor.ink)
                                Spacer()
                                Button { if done { store.helperDoneIds.remove(row.0) } else { store.helperDoneIds.insert(row.0) } } label: {
                                    Text(done ? "✓ \(L.t("helper.done", lang: store.lang))" : L.t("helper.done", lang: store.lang))
                                        .refFont(.s12, .semibold)
                                        .foregroundColor(done ? RefColor.successInk : RefColor.white)
                                        .padding(.horizontal, 10).padding(.vertical, 6)
                                        .background(done ? RefColor.successSoft : RefColor.ctaStart).clipShape(Capsule())
                                }
                            }
                        }
                    }

                    Button { store.push("/proto/helper/log") } label: {
                        HStack(spacing: 12) {
                            Image(systemName: "plus.circle.fill").font(.system(size: 26)).foregroundColor(RefColor.accentText)
                            VStack(alignment: .leading, spacing: 4) {
                                Text(L.t("helper.log", lang: store.lang)).refFont(.s18, .semibold).foregroundColor(RefColor.ink)
                                Text("Breastfeed / Bottle / Sleep / Nappy").refFont(.s12).foregroundColor(RefColor.inkSecondary)
                            }
                            Spacer()
                            Image(systemName: "chevron.right").font(.system(size: 14)).foregroundColor(RefColor.tabInactive)
                        }
                        .padding(16).cardStyle(radius: RefRadius.group)
                    }.buttonStyle(.plain)

                    HStack(spacing: 12) {
                        Button { showLeaveSheet = true } label: {
                            Text(L.t("helper.leave", lang: store.lang)).refFont(.s16, .semibold).foregroundColor(RefColor.accentText).frame(maxWidth: .infinity).padding(16).cardStyle(radius: RefRadius.card)
                        }.buttonStyle(.plain)
                        Button { store.push("/proto/calendar/helper?tab=child-records") } label: {
                            Text(L.t("helper.family", lang: store.lang)).refFont(.s16, .semibold).foregroundColor(RefColor.accentText).frame(maxWidth: .infinity).padding(16).cardStyle(radius: RefRadius.card)
                        }.buttonStyle(.plain)
                    }
                }
                .padding(16)
            }
        }
        .background(RefColor.pageBg)
        .sheet(isPresented: $showLeaveSheet) {
            SheetPanel(title: store.lang == .en ? "Request leave" : "請假申請") {
                TextField("Reason", text: $leaveReason).refFont(.s14).padding(12).background(RefColor.inputBg).clipShape(RoundedRectangle(cornerRadius: RefRadius.field))
                AaPrimaryButton(title: store.lang == .en ? "Send request" : "提交申請") {
                    showLeaveSheet = false
                    store.showToast("Leave request sent (demo)")
                }
            }
        }
    }
}

struct HelperLogView: View {
    @EnvironmentObject var store: AppStore
    @State private var selectedChildId = "c3"
    @State private var selectedKind: String? = nil
    @State private var amount = 120
    @State private var savedBanner = ""

    private let kinds: [(key: String, icon: String)] = [
        ("breastfeed", "heart.fill"), ("bottle", "cup.and.saucer.fill"), ("pump", "drop.fill"), ("sleep", "moon.zzz.fill"),
        ("nappy", "sparkles"), ("temp", "thermometer.medium"), ("medicine", "pills.fill"), ("growth", "ruler.fill")
    ]

    private func summaryForKind(_ kind: String) -> String {
        let isZh = store.lang == .zhHK
        switch kind {
        case "breastfeed": return isZh ? "親餵 \(amount / 4) 分鐘" : "Breastfeed \(amount / 4) min"
        case "bottle": return isZh ? "樽餵 \(amount) mL" : "Bottle \(amount) mL"
        case "pump": return isZh ? "泵奶 \(amount) mL" : "Pumped \(amount) mL"
        case "sleep": return isZh ? "睡眠 \(amount / 2) 分鐘" : "Sleep \(amount / 2) min"
        case "nappy": return isZh ? "尿片・濕尿片" : "Nappy・wet"
        case "temp": return "37.0°C"
        case "medicine": return isZh ? "維他命滴劑 0.5 mL" : "Vitamin D 0.5 mL"
        default: return isZh ? "體重 6.5 kg" : "Weight 6.5 kg"
        }
    }

    var body: some View {
        VStack(spacing: 0) {
            TopBarPlain(title: store.lang == .en ? "Quick Log" : "姐姐快速記錄")
            ScrollView {
                VStack(alignment: .leading, spacing: 14) {
                    HStack {
                        Button { store.setLanguage(store.lang == .en ? .zhHK : .en) } label: {
                            Text(store.lang == .en ? "切換中文" : "English").refFont(.s12, .semibold).foregroundColor(RefColor.accentText)
                                .padding(.horizontal, 12).padding(.vertical, 6).background(RefColor.peachActionBg).clipShape(Capsule())
                        }
                        Spacer()
                        Button { store.push("/proto/hub") } label: {
                            Text("切換角色").refFont(.s12, .semibold).foregroundColor(RefColor.accentText)
                                .padding(.horizontal, 12).padding(.vertical, 6).cardStyle(radius: RefRadius.pill)
                        }
                    }

                    VStack(alignment: .leading, spacing: 8) {
                        Text(L.t("helper.whichChild", lang: store.lang)).refFont(.s14, .semibold).foregroundColor(RefColor.ink)
                        ScrollView(.horizontal, showsIndicators: false) {
                            HStack(spacing: 8) {
                                ForEach(store.children, id: \.id) { c in
                                    PillChip(title: c.name, selected: selectedChildId == c.id) { selectedChildId = c.id }
                                }
                            }
                        }
                    }

                    LazyVGrid(columns: [GridItem(.flexible(), spacing: 10), GridItem(.flexible(), spacing: 10), GridItem(.flexible(), spacing: 10), GridItem(.flexible(), spacing: 10)], spacing: 10) {
                        ForEach(kinds, id: \.key) { k in
                            let sel = selectedKind == k.key
                            Button { selectedKind = k.key } label: {
                                VStack(spacing: 8) {
                                    Image(systemName: k.icon).font(.system(size: 22)).foregroundColor(sel ? RefColor.accentText : RefColor.ink)
                                    Text(L.t("log.\(k.key)", lang: store.lang)).refFont(.s12, .medium).foregroundColor(RefColor.ink).lineLimit(1).minimumScaleFactor(0.75)
                                }
                                .frame(maxWidth: .infinity).padding(.vertical, 14)
                                .background(sel ? RefColor.chipSelectedBg : RefColor.card)
                                .clipShape(RoundedRectangle(cornerRadius: RefRadius.inner))
                                .overlay(RoundedRectangle(cornerRadius: RefRadius.inner).stroke(sel ? RefColor.chipSelectedBorder : RefColor.hairlineCool, lineWidth: 1))
                            }.buttonStyle(.plain)
                        }
                    }

                    if let kind = selectedKind {
                        InfoCard(title: "\(L.t("log.\(kind)", lang: store.lang))・\(summaryForKind(kind))") {
                            if ["bottle", "pump", "breastfeed", "sleep"].contains(kind) {
                                Stepper("調整數值：\(amount)", value: $amount, in: 30...360, step: 10).refFont(.s14)
                            }
                            Text("記錄日期：今日（dayOffset 0）・記錄人：姐姐 Siti").refFont(.s12).foregroundColor(RefColor.inkSecondary)
                            AaPrimaryButton(title: store.lang == .en ? "Save" : "儲存") {
                                store.addBabyLog(childId: selectedChildId, kind: kind, summary: summaryForKind(kind), byLabel: "姐姐 Siti", dayOffset: 0)
                                savedBanner = L.t("helper.savedBanner", lang: store.lang)
                                store.showToast("Saved")
                            }
                        }
                    }

                    if !savedBanner.isEmpty {
                        HStack(spacing: 8) {
                            Image(systemName: "checkmark.circle.fill").foregroundColor(RefColor.liveInk)
                            Text(savedBanner).refFont(.s13, .semibold).foregroundColor(RefColor.successInk)
                        }
                        .padding(12).frame(maxWidth: .infinity, alignment: .leading).background(RefColor.successSoft).clipShape(RoundedRectangle(cornerRadius: 14))
                    }

                    Button {
                        store.selectedChildRecordId = selectedChildId
                        store.switchRole("parent")
                        store.push("/proto/calendar/helper?tab=child-records&child=\(selectedChildId)")
                    } label: {
                        VStack(spacing: 4) {
                            Text("睇家長視角（切去家長姐姐日程）").refFont(.s16, .bold).foregroundColor(RefColor.white)
                            Text("See parent view — jump to Child log").refFont(.s12).foregroundColor(RefColor.white)
                        }
                        .frame(maxWidth: .infinity).padding(.vertical, 12).background(RefColor.ctaGradient).clipShape(RoundedRectangle(cornerRadius: RefRadius.pill))
                    }

                    InfoCard(title: "今日已記錄（共享 babyLogs）") {
                        let today = store.babyLogs.filter { $0.dayOffset == 0 && $0.childId == selectedChildId }
                        if today.isEmpty {
                            Text("呢個小朋友今日暫時未有紀錄，上面揀一個 Log 試下。").refFont(.s13).foregroundColor(RefColor.inkSecondary)
                        }
                        ForEach(today.prefix(8), id: \.id) { log in
                            KeyValueRow(key: "\(log.timeLabel)・\(babyKindLabel(log.kind))", value: log.summary)
                        }
                    }
                }
                .padding(16)
            }
        }
        .background(RefColor.pageBg)
    }
}

struct NannyView: View {
    @EnvironmentObject var store: AppStore
    @State private var showEmergency = false

    var body: some View {
        VStack(spacing: 0) {
            ModeShellHeader(roleId: "nanny", personName: "陳姨", subtitle: "陪月模式・今日照顧摘要")
            ScrollView {
                VStack(spacing: 12) {
                    HStack(spacing: 10) {
                        ForEach([("餵奶", "cup.and.saucer"), ("睡眠", "moon.zzz"), ("尿片", "sparkles")], id: \.0) { t, icon in
                            Button { store.showToast("陪月快捷記錄：\(t)（示範）") } label: {
                                VStack(spacing: 6) {
                                    Image(systemName: icon).font(.system(size: 22)).foregroundColor(RefColor.accentText)
                                    Text(t).refFont(.s14, .semibold).foregroundColor(RefColor.ink)
                                }
                                .frame(maxWidth: .infinity).padding(16).cardStyle(radius: RefRadius.card)
                            }.buttonStyle(.plain)
                        }
                    }
                    InfoCard(title: "照顧須知") {
                        KeyValueRow(key: "過敏資料", value: "無已知過敏（示範）")
                        KeyValueRow(key: "今日注意", value: "室溫保持 24–26°C")
                    }
                    InfoCard(title: "緊急求助紅旗卡") {
                        Text("如 BB 出現呼吸急促、發紫或持續高燒等緊急情況，請立即求助。").refFont(.s13).foregroundColor(RefColor.inkSecondary)
                        Button { showEmergency = true } label: {
                            Text("999 緊急求助").refFont(.s16, .bold).foregroundColor(RefColor.white)
                                .frame(maxWidth: .infinity).frame(height: 48).background(RefColor.danger).clipShape(Capsule())
                        }
                    }
                }
                .padding(16)
            }
        }
        .background(RefColor.pageBg)
        .alert("示範：緊急求助 999", isPresented: $showEmergency) {
            Button("取消", role: .cancel) {}
        } message: {
            Text("呢個只係示範提示，不會打出任何電話。")
        }
    }
}

struct GrandparentView: View {
    @EnvironmentObject var store: AppStore
    @State private var selectedGrandchild = "Ethan"
    @State private var askText = ""
    @State private var replyText = "撳下面個掣問我，我會用簡單句子答你。"

    var body: some View {
        VStack(spacing: 0) {
            ModeShellHeader(roleId: "grandparent", personName: "爺爺", subtitle: "長輩模式・大字版（字體放大）")
            ScrollView {
                VStack(alignment: .leading, spacing: 14) {
                    HStack(spacing: 10) {
                        ForEach(["Ethan", "Mia", "晴晴"], id: \.self) { n in
                            Button { selectedGrandchild = n } label: {
                                Text(n).refFont(.s20, .semibold).foregroundColor(selectedGrandchild == n ? RefColor.accentText : RefColor.ink)
                                    .frame(maxWidth: .infinity).padding(.vertical, 14)
                                    .background(selectedGrandchild == n ? RefColor.chipSelectedBg : RefColor.card).clipShape(RoundedRectangle(cornerRadius: 18))
                            }.buttonStyle(.plain)
                        }
                    }

                    VStack(alignment: .leading, spacing: 12) {
                        Text("問 Aimee").refFont(.s28, .bold).foregroundColor(RefColor.ink)
                        Text(replyText).refFont(.s20).foregroundColor(RefColor.inkSecondary).padding(14).background(RefColor.peachSoft).clipShape(RoundedRectangle(cornerRadius: 16))
                        TextField("輸入問題，例如：點樣沖奶粉？", text: $askText).refFont(.s20).padding(12).background(RefColor.inputBg).clipShape(RoundedRectangle(cornerRadius: 18))
                        AaPrimaryButton(title: "問 Aimee") {
                            replyText = "你問「\(askText.isEmpty ? "日常照顧" : askText)」：跟平時既方式慢慢做就得，有唔清楚再問爸爸媽媽。（示範回答）"
                        }
                    }
                    .padding(18).cardStyle(radius: RefRadius.group)

                    InfoCard(title: "今日交接提示") {
                        Text("\(selectedGrandchild) 今日 5 點食晚餐，藥盒喺雪櫃第二格。").refFont(.s20).foregroundColor(RefColor.ink)
                        Text("回覆狀態：\(store.grandchildHandoff)").refFont(.s18, .semibold).foregroundColor(RefColor.accentText)
                        HStack(spacing: 8) {
                            ForEach(["睇咗", "有疑問", "唔方便"], id: \.self) { opt in
                                Button { store.grandchildHandoff = opt } label: {
                                    Text(opt).refFont(.s20, .bold).foregroundColor(RefColor.accentText)
                                        .frame(maxWidth: .infinity).padding(.vertical, 16).background(RefColor.peachActionBg).clipShape(RoundedRectangle(cornerRadius: 16))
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

struct DriverView: View {
    @EnvironmentObject var store: AppStore
    private let trips = [("08:00", "中環屋企 → 幼稚園", "送 Ethan 上學"), ("15:30", "幼稚園 → 街市 → 屋企", "接 Ethan 放學順便買餸"), ("17:30", "尖沙咀活動中心 → 屋企", "接 Mia 親子班")]

    var body: some View {
        VStack(spacing: 0) {
            ModeShellHeader(roleId: "driver", personName: "陳生", subtitle: "司機模式・今日行程")
            ScrollView {
                VStack(spacing: 12) {
                    ForEach(trips.indices, id: \.self) { idx in
                        let st = store.driverTripStates[idx]
                        let color: (Color, Color) = st == "已到達" ? (RefColor.successSoft, RefColor.successInk) : (st == "已出發" ? (RefColor.chipSelectedBg, RefColor.chipSelectedText) : (RefColor.coolChipBg, RefColor.inkSecondary))
                        InfoCard {
                            HStack {
                                Text(trips[idx].0).refFont(.s18, .bold).foregroundColor(RefColor.accentText)
                                Spacer()
                                StatusPill(text: st, bg: color.0, ink: color.1)
                            }
                            Text(trips[idx].1).refFont(.s18, .semibold).foregroundColor(RefColor.ink)
                            Text(trips[idx].2).refFont(.s14).foregroundColor(RefColor.inkSecondary)
                            Button {
                                store.driverTripStates[idx] = st == "待出發" ? "已出發" : (st == "已出發" ? "已到達" : "待出發")
                            } label: {
                                Text(st == "待出發" ? "出發" : (st == "已出發" ? "已到達" : "重設為待出發")).refFont(.s14, .semibold).foregroundColor(RefColor.white)
                                    .frame(maxWidth: .infinity).frame(height: 42).background(RefColor.ctaGradient).clipShape(Capsule())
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

struct StaffView: View {
    @EnvironmentObject var store: AppStore
    @State private var codeInput = "4821"
    @State private var matchedId: String?
    @State private var showUsedList = false
    @State private var lookupMessage = ""

    private var matchedOrder: OrdersItem? {
        store.orders.first(where: { $0.id == matchedId })
    }

    var body: some View {
        VStack(spacing: 0) {
            ModeShellHeader(roleId: "staff", personName: "門市職員", subtitle: "門市核銷模式・掃描或輸入核銷碼")
            ScrollView {
                VStack(alignment: .leading, spacing: 14) {
                    InfoCard(title: "掃描／輸入核銷碼") {
                        Text("試下輸入假訂單尾 4 位「4821」（預設訂單 ord1）。").refFont(.s12).foregroundColor(RefColor.inkSecondary)
                        TextField("例如 4821", text: $codeInput).refFont(.s20, .semibold).keyboardType(.numberPad).padding(12).background(RefColor.inputBg).clipShape(RoundedRectangle(cornerRadius: RefRadius.field))
                        AaPrimaryButton(title: "查詢票券") {
                            if let o = store.verifyOrder(code: codeInput) {
                                matchedId = o.id
                                lookupMessage = ""
                            } else {
                                matchedId = nil
                                lookupMessage = "搵唔到對應尾數嘅票券，請核對後再試（可試 4821／9012）。"
                            }
                        }
                        if !lookupMessage.isEmpty {
                            Text(lookupMessage).refFont(.s13).foregroundColor(RefColor.danger)
                        }
                    }

                    if let o = matchedOrder {
                        InfoCard(title: "票券資料") {
                            Text(o.title).refFont(.s18, .bold).foregroundColor(RefColor.ink)
                            KeyValueRow(key: "地點", value: o.venue)
                            KeyValueRow(key: "票券尾碼", value: "**** \(o.codeLast4)")
                            HStack {
                                Text("目前狀態").refFont(.s14).foregroundColor(RefColor.inkSecondary)
                                Spacer()
                                if o.voucherState == "used" {
                                    StatusPill(text: "已核銷 STAMPED", bg: RefColor.successSoft, ink: RefColor.successInk)
                                } else if o.voucherState == "expired" {
                                    StatusPill(text: "已過期", bg: RefColor.coolChipBg, ink: RefColor.inkSecondary)
                                } else {
                                    StatusPill(text: "待使用", bg: RefColor.chipSelectedBg, ink: RefColor.chipSelectedText)
                                }
                            }
                            if o.voucherState == "unused" {
                                AaPrimaryButton(title: "確認核銷") {
                                    store.markOrderUsed(o.id)
                                    store.showToast("核銷成功，票券已更新為 used")
                                }
                            } else {
                                Text("此票券已核銷或過期，不能重複核銷。").refFont(.s13).foregroundColor(RefColor.inkSecondary)
                            }
                        }
                    }

                    Button { showUsedList.toggle() } label: {
                        HStack {
                            Text("查看今日核銷紀錄（\(store.orders.filter { $0.voucherState == "used" }.count) 張）").refFont(.s14, .semibold).foregroundColor(RefColor.accentText)
                            Spacer()
                            Image(systemName: showUsedList ? "chevron.up" : "chevron.down").font(.system(size: 13)).foregroundColor(RefColor.accentText)
                        }
                        .padding(14).cardStyle(radius: RefRadius.card)
                    }.buttonStyle(.plain)
                    if showUsedList {
                        ForEach(store.orders.filter { $0.voucherState == "used" }, id: \.id) { o in
                            InfoCard {
                                KeyValueRow(key: o.title, value: "**** \(o.codeLast4)・已核銷")
                            }
                        }
                    }

                    Text("說明：家長 Me 選單嘅「核銷」行按 live Capacitor 設定只顯示 round-two toast；真正本地核銷流程喺門市職員呢個角色做。")
                        .refFont(.s12).foregroundColor(RefColor.inkSecondary).lineSpacing(3)
                }
                .padding(16)
            }
        }
        .background(RefColor.pageBg)
    }
}

struct SignInView: View {
    @EnvironmentObject var store: AppStore
    @State private var phone = "+852 9000 0001"
    @State private var otp = ""
    @State private var otpSent = false
    @State private var consent = false

    var body: some View {
        VStack(spacing: 0) {
            HStack {
                if store.stack.count > 1 {
                    Button { store.back() } label: {
                        Image(systemName: "chevron.left").font(.system(size: 20, weight: .semibold)).foregroundColor(RefColor.ink).frame(width: 40, height: 44)
                    }
                }
                Spacer()
            }
            .padding(.horizontal, 12)
            ScrollView {
                VStack(alignment: .leading, spacing: 18) {
                    VStack(spacing: 6) {
                        Text("Aimeee").refFont(.s34, .bold).foregroundColor(RefColor.ctaStart)
                        Text("歡迎返嚟，一齊記錄家庭成長").refFont(.s16).foregroundColor(RefColor.inkSecondary)
                    }
                    .frame(maxWidth: .infinity).padding(.vertical, 16)

                    VStack(alignment: .leading, spacing: 12) {
                        Text("手機號碼").refFont(.s14, .semibold).foregroundColor(RefColor.ink)
                        TextField("手機號碼", text: $phone).refFont(.s16).keyboardType(.phonePad).padding(14).background(RefColor.inputBg).clipShape(RoundedRectangle(cornerRadius: RefRadius.field))

                        if otpSent {
                            Text("示範驗證碼：000000").refFont(.s12, .semibold).foregroundColor(RefColor.accentText)
                            HStack(spacing: 8) {
                                TextField("6 位驗證碼", text: $otp).refFont(.s16).keyboardType(.numberPad).padding(14).background(RefColor.inputBg).clipShape(RoundedRectangle(cornerRadius: RefRadius.field))
                                Button { otp = "000000" } label: {
                                    Text("一鍵填入").refFont(.s13, .semibold).foregroundColor(RefColor.accentText).padding(.horizontal, 12).frame(height: 48).background(RefColor.peachActionBg).clipShape(Capsule())
                                }
                            }
                        } else {
                            Button { otpSent = true; otp = "000000" } label: {
                                Text("發送驗證碼").refFont(.s14, .semibold).foregroundColor(RefColor.accentText).frame(maxWidth: .infinity).frame(height: 46).background(RefColor.peachActionBg).clipShape(Capsule())
                            }
                        }

                        Button { consent.toggle() } label: {
                            HStack(alignment: .top, spacing: 10) {
                                Image(systemName: consent ? "checkmark.square.fill" : "square").font(.system(size: 22)).foregroundColor(consent ? RefColor.ctaStart : RefColor.tabInactive)
                                Text("我已閱讀並同意服務條款及私隱政策").refFont(.s14).foregroundColor(RefColor.ink)
                            }
                            .padding(.vertical, 4).contentShape(Rectangle())
                        }
                        .buttonStyle(.plain)

                        AaPrimaryButton(title: "登入", isEnabled: consent) {
                            store.isLoggedIn = true
                            store.goTab("/proto/home")
                            store.showToast("登入成功（示範）")
                        }

                        HStack(spacing: 12) {
                            ForEach([("apple.logo", "Apple"), ("globe", "Google")], id: \.0) { icon, name in
                                HStack(spacing: 4) {
                                    Image(systemName: icon).font(.system(size: 14))
                                    Text(name).refFont(.s12)
                                }
                                .foregroundColor(RefColor.tabInactive)
                                .frame(maxWidth: .infinity).frame(height: 40).background(RefColor.coolChipBg).clipShape(Capsule())
                                .opacity(0.5)
                            }
                        }
                        Text("Apple／Google 登入喺本地示範中停用").refFont(.s11).foregroundColor(RefColor.inkSecondary).frame(maxWidth: .infinity, alignment: .center)
                    }
                    .padding(18).cardStyle(radius: RefRadius.group)
                }
                .padding(20)
            }
        }
        .background(RefColor.pageBg)
    }
}

struct ModuleInfoView: View {
    @EnvironmentObject var store: AppStore
    let route: RouteItem

    private var module: ModulesItem? {
        FakeData.modules.first(where: { $0.route == route.path || $0.route.hasPrefix(route.path + "?") })
    }

    private var config: (title: String, desc: String, icon: String) {
        if let m = module { return (m.labelZh, "\(m.labelZh)參考資訊頁，展示相關示範內容與可用入口。", m.icon) }
        return ("內容專頁", "本地示範資訊頁。", "icon_course")
    }

    var body: some View {
        let c = config
        VStack(spacing: 0) {
            TopBarPlain(title: c.title)
            ScrollView {
                VStack(alignment: .leading, spacing: 14) {
                    InfoCard {
                        HStack(spacing: 14) {
                            refImage(c.icon).resizable().scaledToFit().frame(width: 60, height: 60)
                            Text(c.title).refFont(.s22, .bold).foregroundColor(RefColor.ink)
                        }
                        Text(c.desc).refFont(.s14).foregroundColor(RefColor.inkSecondary)
                    }
                    if route.path.contains("expert") {
                        InfoCard(title: "推薦顧問") {
                            ForEach(FakeData.advisors, id: \.id) { a in
                                KeyValueRow(key: a.nameZh, value: a.roleZh)
                            }
                            AaPrimaryButton(title: "向 AI 顧問傾計") { store.push("/proto/chat/pick") }
                        }
                    } else {
                        InfoCard(title: "相關功能入口") {
                            AaPrimaryButton(title: "睇相關親子課程") { store.push("/proto/courses") }
                            Button { store.push("/proto/play/activities") } label: {
                                Text("瀏覽活動 ›").refFont(.s14, .semibold).foregroundColor(RefColor.accentText).frame(maxWidth: .infinity)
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
