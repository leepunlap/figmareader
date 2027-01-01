import SwiftUI

func allOrgNames() -> [String] {
    var seen = Set<String>()
    return FakeData.courses.compactMap { seen.insert($0.orgName).inserted ? $0.orgName : nil }
}

func orgNameFromId(_ id: String) -> String {
    let names = allOrgNames()
    if id.hasPrefix("org"), let n = Int(id.dropFirst(3)), n >= 1, n <= names.count {
        return names[n - 1]
    }
    if names.contains(id) { return id }
    return names.first ?? "彩虹手作工房"
}

func orgRoute(_ orgName: String) -> String {
    if let idx = allOrgNames().firstIndex(of: orgName) {
        return "/proto/courses/org/org\(idx + 1)"
    }
    return "/proto/courses/org/org1"
}

struct CoursesView: View {
    @EnvironmentObject var store: AppStore
    @State private var tab: String
    @State private var district: String = "all"
    @State private var sortMode: String = "推薦順序"
    @State private var sheet: FilterSheetKind?

    enum FilterSheetKind: Identifiable {
        case district, sort
        var id: Int { self == .district ? 0 : 1 }
    }

    init(route: RouteItem) {
        let p = route.params["tab"] ?? "course"
        _tab = State(initialValue: (p == "org" || p == "機構") ? "org" : (p == "activity" ? "activity" : "course"))
    }

    private var filteredCourses: [CoursesItem] {
        var list = FakeData.courses.filter { district == "all" || $0.district == district }
        if sortMode == "價格由低至高" { list.sort { $0.priceHkd < $1.priceHkd } }
        if sortMode == "價格由高至低" { list.sort { $0.priceHkd > $1.priceHkd } }
        return list
    }

    private var filteredOrgs: [(name: String, count: Int, courses: [CoursesItem])] {
        var names: [String] = []
        for c in filteredCourses where !names.contains(c.orgName) { names.append(c.orgName) }
        return names.map { n in (n, filteredCourses.filter { $0.orgName == n }.count, filteredCourses.filter { $0.orgName == n }) }
    }

    var body: some View {
        VStack(spacing: 0) {
            TopBarPlain(title: "發現")
            VStack(alignment: .leading, spacing: 10) {
                SegmentedTabs(options: [("org", "機構"), ("course", "課程"), ("activity", "活動")], selected: $tab)
                ScrollView(.horizontal, showsIndicators: false) {
                    HStack(spacing: 8) {
                        PillChip(title: district == "all" ? "地區 ▾" : "\(districtLabel(district)) ▾", selected: district != "all") { sheet = .district }
                        PillChip(title: "\(sortMode) ▾", selected: sortMode != "推薦順序") { sheet = .sort }
                        PillChip(title: "比較課程", selected: false) { store.push("/proto/courses/compare") }
                        PillChip(title: "學校 ›", selected: false) { store.push("/proto/schools") }
                        PillChip(title: "比賽 ›", selected: false) { store.push("/proto/matches") }
                    }
                }
                Text("篩選資料來自本地示範課程（\(filteredCourses.count) 個課程）")
                    .refFont(.s11).foregroundColor(RefColor.inkSecondary)
            }
            .padding(.horizontal, 16)
            .padding(.vertical, 8)
            .background(RefColor.pageBg)

            ScrollView {
                VStack(spacing: 12) {
                    if tab == "org" {
                        if filteredOrgs.isEmpty {
                            EmptyStateCard(title: "此地區暫無機構", subtitle: "清除地區篩選睇全部機構。", buttonLabel: "清除篩選") { district = "all" }
                        }
                        ForEach(filteredOrgs, id: \.name) { item in
                            Button { store.push(orgRoute(item.name)) } label: {
                                VStack(alignment: .leading, spacing: 8) {
                                    HStack {
                                        refImage("icon_org").resizable().scaledToFit().frame(width: 44, height: 44)
                                        VStack(alignment: .leading, spacing: 4) {
                                            Text(item.name).refFont(.s18, .semibold).foregroundColor(RefColor.ink)
                                            HStack(spacing: 8) {
                                                StatusPill(text: "\(item.count) 個課程", bg: RefColor.peachActionBg, ink: RefColor.peachActionText)
                                                StatusPill(text: "已核實機構", bg: RefColor.mintSoft, ink: RefColor.liveInk)
                                            }
                                        }
                                        Spacer()
                                        Image(systemName: "chevron.right").font(.system(size: 14)).foregroundColor(RefColor.tabInactive)
                                    }
                                    Text("涵蓋類別：" + item.courses.map { $0.category }.uniqued().joined(separator: "、"))
                                        .refFont(.s12).foregroundColor(RefColor.inkSecondary)
                                }
                                .padding(14).cardStyle(radius: RefRadius.card)
                            }
                            .buttonStyle(.plain)
                        }
                    } else if tab == "course" {
                        if filteredCourses.isEmpty {
                            EmptyStateCard(title: "找不到符合條件的課程", subtitle: "試下揀「中西區」或者清除篩選。", buttonLabel: "清除篩選") { district = "all" }
                        }
                        ForEach(filteredCourses, id: \.id) { course in
                            Button { store.push("/proto/courses/course/\(course.id)") } label: {
                                CourseWideRow(course: course)
                            }
                            .buttonStyle(.plain)
                        }
                    } else {
                        Button { store.push("/proto/play/activities") } label: {
                            HStack {
                                Text("開啟活動完整篩選（時間／分類／自選／排序）").refFont(.s13, .semibold).foregroundColor(RefColor.accentText)
                                Spacer()
                                Image(systemName: "arrow.right").font(.system(size: 13)).foregroundColor(RefColor.accentText)
                            }
                            .padding(12).background(RefColor.peachActionBg).clipShape(RoundedRectangle(cornerRadius: 14))
                        }
                        ForEach(FakeData.activities, id: \.id) { ac in
                            ActivityRowCard(activity: ac)
                        }
                    }
                }
                .padding(16)
            }
            .scrollBounceBehavior(.basedOnSize)
        }
        .background(RefColor.pageBg)
        .sheet(item: $sheet) { kind in
            switch kind {
            case .district:
                SheetPanel(title: "選擇地區") {
                    let opts = [("all", "全部地區"), ("central_and_western", "中西區 (central_and_western)"), ("wan_chai", "灣仔區 (wan_chai)"), ("kowloon_city", "九龍城區 (kowloon_city)"), ("eastern", "東區 (eastern)"), ("southern", "南區 (southern)")]
                    ForEach(opts, id: \.0) { code, label in
                        FilterOptionRow(label: label, selected: district == code) { district = code; sheet = nil }
                    }
                }
            case .sort:
                SheetPanel(title: "排序方式") {
                    ForEach(["推薦順序", "價格由低至高", "價格由高至低"], id: \.self) { s in
                        FilterOptionRow(label: s, selected: sortMode == s) { sortMode = s; sheet = nil }
                    }
                }
            }
        }
    }
}

struct FilterOptionRow: View {
    let label: String
    let selected: Bool
    let action: () -> Void

    var body: some View {
        Button(action: action) {
            HStack {
                Text(label).refFont(.s16, selected ? .semibold : .regular).foregroundColor(selected ? RefColor.chipSelectedText : RefColor.ink)
                Spacer()
                if selected { Image(systemName: "checkmark").font(.system(size: 16, weight: .semibold)).foregroundColor(RefColor.ctaStart) }
            }
            .padding(14)
            .background(selected ? RefColor.chipSelectedBg : RefColor.inputBg)
            .clipShape(RoundedRectangle(cornerRadius: RefRadius.inner, style: .continuous))
        }
        .buttonStyle(.plain)
    }
}

struct ActivityRowCard: View {
    @EnvironmentObject var store: AppStore
    let activity: ActivitiesItem

    var body: some View {
        Button { store.push("/proto/play/\(activity.id)") } label: {
            VStack(alignment: .leading, spacing: 8) {
                HStack {
                    StatusPill(text: activity.category, bg: RefColor.peachActionBg, ink: RefColor.peachActionText)
                    Text(activity.ageLabel).refFont(.s12).foregroundColor(RefColor.inkSecondary)
                    Spacer()
                    StatusPill(text: activity.isRegisterable ? "報名中" : "截止報名",
                               bg: activity.isRegisterable ? RefColor.successSoft : RefColor.coolChipBg,
                               ink: activity.isRegisterable ? RefColor.successInk : RefColor.inkSecondary)
                }
                Text(activity.title).refFont(.s18, .semibold).foregroundColor(RefColor.ink).lineLimit(2)
                KeyValueRow(key: "日期", value: activity.dateRangeLabel)
                KeyValueRow(key: "地點", value: "\(activity.location)（\(districtLabel(activity.district))）")
                if !activity.deadlineLabel.isEmpty {
                    Text(activity.deadlineLabel).refFont(.s12, .medium).foregroundColor(RefColor.danger)
                }
                HStack {
                    Text("HK$\(activity.priceHkd)").refFont(.s20, .bold).foregroundColor(RefColor.accentText)
                    Spacer()
                    Text("查看詳情 ›").refFont(.s13, .semibold).foregroundColor(RefColor.accentText)
                }
            }
            .padding(16)
            .cardStyle(radius: RefRadius.card)
        }
        .buttonStyle(.plain)
    }
}

struct CourseDetailView: View {
    @EnvironmentObject var store: AppStore
    let course: CoursesItem
    @State private var section: String = "course"

    init(courseId: String) {
        self.course = FakeData.courses.first(where: { $0.id == courseId }) ?? FakeData.courses[0]
    }

    private var orgId: String {
        orgRoute(course.orgName).replacingOccurrences(of: "/proto/courses/org/", with: "")
    }

    var body: some View {
        VStack(spacing: 0) {
            TopBarPlain(title: "課程詳情")
            ScrollView {
                VStack(alignment: .leading, spacing: 16) {
                    VStack(alignment: .leading, spacing: 10) {
                        HStack {
                            Text("HK$\(course.priceHkd)").refFont(.s34, .bold).foregroundColor(RefColor.white)
                            Text("/\(course.lessonCount)節").refFont(.s20, .semibold).foregroundColor(RefColor.white)
                            Spacer()
                            Text("HK$\(course.perLessonHkd)/節")
                                .refFont(.s12, .bold).foregroundColor(RefColor.accentText)
                                .padding(.horizontal, 12).padding(.vertical, 6)
                                .background(RefColor.white).clipShape(Capsule())
                        }
                        HStack(spacing: 8) {
                            Text("原價 HK$\(course.priceHkd + course.lessonCount * 20)")
                                .refFont(.s14).strikethrough().foregroundColor(RefColor.white.opacity(0.85))
                            StatusPill(text: course.tag, bg: RefColor.peachSoft, ink: RefColor.accentText)
                        }
                        Text(course.title).refFont(.s22, .bold).foregroundColor(RefColor.white)
                        Text("\(course.orgName)・小班實踐與親子陪伴").refFont(.s14).foregroundColor(RefColor.white.opacity(0.95))
                    }
                    .padding(20)
                    .frame(maxWidth: .infinity, alignment: .leading)
                    .background(RefColor.heroGradient)
                    .clipShape(RoundedRectangle(cornerRadius: RefRadius.group, style: .continuous))

                    SegmentedTabs(options: [("course", "課程"), ("schedule", "課表"), ("org", "機構")], selected: $section)

                    if section == "course" {
                        InfoCard(title: "課程簡介") {
                            Text("由「\(course.orgName)」設計的\(course.category)體驗課程，透過引導式活動培養小朋友的興趣與自信，鼓勵家長一齊參與。")
                                .refFont(.s14).foregroundColor(RefColor.ink).lineSpacing(4)
                            FlowLayout(spacing: 8) {
                                PillChip(title: course.tag, selected: true) {}
                                PillChip(title: course.category, selected: false) {}
                                PillChip(title: districtLabel(course.district), selected: false) {}
                            }
                            KeyValueRow(key: "課堂節數", value: "\(course.lessonCount) 節（每節 HK$\(course.perLessonHkd)）")
                            DashedLine(color: RefColor.hairlineCool)
                            KeyValueRow(key: "上課時間", value: course.scheduleText)
                            DashedLine(color: RefColor.hairlineCool)
                            KeyValueRow(key: "上課地區", value: districtLabel(course.district))
                        }
                        InfoCard(title: "報名前須知") {
                            Text("・名額先到先得，報名成功後會生成示範電子票券。").refFont(.s13).foregroundColor(RefColor.inkSecondary)
                            Text("・如需改期，可於票券頁聯絡機構查詢（本地示範）。").refFont(.s13).foregroundColor(RefColor.inkSecondary)
                        }
                    } else if section == "schedule" {
                        InfoCard(title: "課表（共 \(course.lessonCount) 節）") {
                            Text(course.scheduleText).refFont(.s14, .medium).foregroundColor(RefColor.accentText)
                            ForEach(1...max(1, course.lessonCount), id: \.self) { n in
                                HStack(spacing: 12) {
                                    ZStack {
                                        Circle().fill(RefColor.peachActionBg).frame(width: 32, height: 32)
                                        Text("\(n)").refFont(.s14, .bold).foregroundColor(RefColor.accentText)
                                    }
                                    VStack(alignment: .leading, spacing: 3) {
                                        Text("第 \(n) 節・\(course.category)探索").refFont(.s14, .semibold).foregroundColor(RefColor.ink)
                                        Text(course.scheduleText).refFont(.s12).foregroundColor(RefColor.inkSecondary)
                                    }
                                    Spacer()
                                    StatusPill(text: n == 1 ? "體驗節" : "常規課堂", bg: RefColor.peachSoft, ink: RefColor.peachActionText)
                                }
                                .padding(.vertical, 4)
                                if n < course.lessonCount { DashedLine(color: RefColor.hairlineCool) }
                            }
                        }
                    } else {
                        InfoCard(title: course.orgName) {
                            HStack(spacing: 8) {
                                StatusPill(text: "已核實機構", bg: RefColor.mintSoft, ink: RefColor.liveInk)
                                StatusPill(text: districtLabel(course.district), bg: RefColor.peachSoft, ink: RefColor.accentText)
                            }
                            Text("本機構專注於兒童興趣培養與親子共學，在港營運多年（本地示範文字）。全部課程資訊均來自 FakeData。")
                                .refFont(.s14).foregroundColor(RefColor.inkSecondary)
                            AaPrimaryButton(title: "查看機構全部課程") { store.push(orgRoute(course.orgName)) }
                        }
                    }
                }
                .padding(16)
            }
            .scrollBounceBehavior(.basedOnSize)

            DetailFooter {
                VStack(alignment: .leading, spacing: 2) {
                    Text("HK$\(course.priceHkd)").refFont(.s20, .bold).foregroundColor(RefColor.accentText)
                    Text("\(course.lessonCount) 節・\(course.tag)").refFont(.s11).foregroundColor(RefColor.inkSecondary)
                }
                Spacer()
                AaPrimaryButton(title: "立即預約") { store.push("/proto/courses/course/\(course.id)/enroll") }
                    .frame(maxWidth: 200)
            }
        }
        .background(RefColor.pageBg)
    }
}

struct OrgDetailView: View {
    @EnvironmentObject var store: AppStore
    let orgName: String
    @State private var tab: String = "courses"

    init(orgId: String) {
        self.orgName = orgNameFromId(orgId)
    }

    var body: some View {
        let courses = FakeData.courses.filter { $0.orgName == orgName }
        let acts = FakeData.activities.filter { $0.orgName == orgName }
        VStack(spacing: 0) {
            TopBarPlain(title: "機構詳情")
            ScrollView {
                VStack(alignment: .leading, spacing: 16) {
                    InfoCard {
                        HStack(spacing: 14) {
                            refImage("icon_org").resizable().scaledToFit().frame(width: 56, height: 56)
                            VStack(alignment: .leading, spacing: 6) {
                                Text(orgName).refFont(.s22, .bold).foregroundColor(RefColor.ink)
                                HStack(spacing: 6) {
                                    StatusPill(text: "已核實機構", bg: RefColor.successSoft, ink: RefColor.successInk)
                                    Text("\(courses.count) 個課程").refFont(.s12).foregroundColor(RefColor.inkSecondary)
                                }
                            }
                            Spacer()
                        }
                        Text("本地示範機構檔案：提供小班制與親子互動課程，導師均具相關教學經驗（示範描述）。")
                            .refFont(.s14).foregroundColor(RefColor.inkSecondary)
                    }
                    SegmentedTabs(options: [("courses", "課程"), ("activities", "活動")], selected: $tab)
                    if tab == "courses" {
                        ForEach(courses, id: \.id) { c in
                            Button { store.push("/proto/courses/course/\(c.id)") } label: { CourseWideRow(course: c) }.buttonStyle(.plain)
                        }
                    } else {
                        if acts.isEmpty {
                            EmptyStateCard(title: "暫無相關活動", subtitle: "呢間機構現時未上架活動，可以睇返佢嘅課程。")
                        }
                        ForEach(acts, id: \.id) { a in ActivityRowCard(activity: a) }
                    }
                }
                .padding(16)
            }
            .scrollBounceBehavior(.basedOnSize)
        }
        .background(RefColor.pageBg)
    }
}

struct CourseCompareView: View {
    @EnvironmentObject var store: AppStore
    @State private var leftId: String = FakeData.courses[0].id
    @State private var rightId: String = FakeData.courses[1].id

    private func course(_ id: String) -> CoursesItem {
        FakeData.courses.first(where: { $0.id == id }) ?? FakeData.courses[0]
    }

    private func compareRow(_ label: String, _ l: String, _ r: String) -> some View {
        VStack(spacing: 0) {
            Text(label).refFont(.s12).foregroundColor(RefColor.inkSecondary).padding(.bottom, 4)
            HStack(alignment: .top) {
                Text(l).refFont(.s14, .medium).foregroundColor(RefColor.ink).frame(maxWidth: .infinity).multilineTextAlignment(.center)
                Divider()
                Text(r).refFont(.s14, .medium).foregroundColor(RefColor.ink).frame(maxWidth: .infinity).multilineTextAlignment(.center)
            }
            .padding(.vertical, 6)
            DashedLine(color: RefColor.hairlineCool)
        }
    }

    var body: some View {
        let l = course(leftId)
        let r = course(rightId)
        VStack(spacing: 0) {
            TopBarPlain(title: "比較課程")
            ScrollView {
                VStack(alignment: .leading, spacing: 14) {
                    HStack(spacing: 10) {
                        VStack(alignment: .leading, spacing: 6) {
                            Text("課程 A").refFont(.s12).foregroundColor(RefColor.inkSecondary)
                            Menu {
                                ForEach(FakeData.courses, id: \.id) { c in Button(c.title) { leftId = c.id } }
                            } label: {
                                Text(l.title).refFont(.s13, .semibold).foregroundColor(RefColor.accentText).lineLimit(2)
                            }
                        }
                        .padding(12).frame(maxWidth: .infinity, alignment: .leading).cardStyle(radius: RefRadius.small)
                        VStack(alignment: .leading, spacing: 6) {
                            Text("課程 B").refFont(.s12).foregroundColor(RefColor.inkSecondary)
                            Menu {
                                ForEach(FakeData.courses, id: \.id) { c in Button(c.title) { rightId = c.id } }
                            } label: {
                                Text(r.title).refFont(.s13, .semibold).foregroundColor(RefColor.accentText).lineLimit(2)
                            }
                        }
                        .padding(12).frame(maxWidth: .infinity, alignment: .leading).cardStyle(radius: RefRadius.small)
                    }
                    InfoCard {
                        compareRow("總價", "HK$\(l.priceHkd)", "HK$\(r.priceHkd)")
                        compareRow("節數", "\(l.lessonCount) 節", "\(r.lessonCount) 節")
                        compareRow("每節單價", "HK$\(l.perLessonHkd)", "HK$\(r.perLessonHkd)")
                        compareRow("地區", districtLabel(l.district), districtLabel(r.district))
                        compareRow("時間", l.scheduleText, r.scheduleText)
                        compareRow("類別", l.category, r.category)
                        compareRow("機構", l.orgName, r.orgName)
                        HStack(spacing: 12) {
                            Button { store.push("/proto/courses/course/\(l.id)") } label: {
                                Text("睇 A 詳情").refFont(.s13, .semibold).foregroundColor(RefColor.accentText).frame(maxWidth: .infinity).padding(.vertical, 10).background(RefColor.peachActionBg).clipShape(Capsule())
                            }
                            Button { store.push("/proto/courses/course/\(r.id)") } label: {
                                Text("睇 B 詳情").refFont(.s13, .semibold).foregroundColor(RefColor.accentText).frame(maxWidth: .infinity).padding(.vertical, 10).background(RefColor.peachActionBg).clipShape(Capsule())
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

struct ActivitiesView: View {
    @EnvironmentObject var store: AppStore
    @State private var timeFilter = "全部時間"
    @State private var categoryFilter = "全部分類"
    @State private var customFilter = "全部"
    @State private var sortFilter = "推薦順序"
    @State private var activeSheet: String?

    private let timeOpts = ["全部時間", "1月16–23日", "1月30日之後"]
    private var catOpts: [String] { ["全部分類"] + FakeData.activities.map { $0.category }.uniqued() }
    private let customOpts = ["全部", "可報名", "中西區", "南區（暫無結果示範）"]
    private let sortOpts = ["推薦順序", "價格由低至高", "價格由高至低"]

    private var results: [ActivitiesItem] {
        var list: [ActivitiesItem] = []
        for ac in FakeData.activities {
            var tOK = true
            if timeFilter == "1月16–23日" {
                tOK = ac.dateRangeLabel.contains("16") || ac.dateRangeLabel.contains("23") || ac.dateRangeLabel.contains("24")
            } else if timeFilter == "1月30日之後" {
                tOK = ac.dateRangeLabel.contains("30") || ac.dateRangeLabel.contains("31")
            }
            let cOK: Bool = (categoryFilter == "全部分類") || (ac.category == categoryFilter)
            var uOK = true
            if customFilter == "可報名" { uOK = ac.isRegisterable }
            else if customFilter == "中西區" { uOK = (ac.district == "central_and_western") }
            else if customFilter == "南區（暫無結果示範）" { uOK = (ac.district == "southern") }
            if tOK && cOK && uOK { list.append(ac) }
        }
        if sortFilter == "價格由低至高" { list.sort { $0.priceHkd < $1.priceHkd } }
        if sortFilter == "價格由高至低" { list.sort { $0.priceHkd > $1.priceHkd } }
        return list
    }

    private var hasActiveFilter: Bool {
        timeFilter != "全部時間" || categoryFilter != "全部分類" || customFilter != "全部"
    }

    private var activeSheetBinding: Binding<SheetId?> {
        Binding(get: { self.activeSheet.map { SheetId(id: $0) } }, set: { self.activeSheet = $0?.id })
    }

    private func clearAll() {
        timeFilter = "全部時間"
        categoryFilter = "全部分類"
        customFilter = "全部"
        sortFilter = "推薦順序"
    }

    var body: some View {
        VStack(spacing: 0) {
            TopBarPlain(title: "活動")
            HStack(spacing: 6) {
                filterChip(id: "時間", active: timeFilter != "全部時間", label: timeChipLabel)
                filterChip(id: "分類", active: categoryFilter != "全部分類", label: catChipLabel)
                filterChip(id: "自選", active: customFilter != "全部", label: customFilter == "全部" ? "自選" : "自選已選")
                filterChip(id: "排序", active: sortFilter != "推薦順序", label: sortFilter == "推薦順序" ? "排序" : "已排序")
            }
            .padding(.horizontal, 16).padding(.vertical, 8)
            .background(RefColor.pageBg)

            ScrollView {
                VStack(alignment: .leading, spacing: 12) {
                    if hasActiveFilter {
                        HStack {
                            Text("已套用篩選・共 \(results.count) 項").refFont(.s12).foregroundColor(RefColor.inkSecondary)
                            Spacer()
                            Button("清除篩選") { clearAll() }.refFont(.s12, .semibold).foregroundColor(RefColor.accentText)
                        }
                    }
                    if results.isEmpty {
                        EmptyStateCard(title: "空狀態：冇符合條件嘅活動", subtitle: "試下放寬時間、分類或自選條件，或者清除篩選睇全部。", buttonLabel: "清除篩選") { clearAll() }
                    } else {
                        ForEach(results, id: \.id) { ac in ActivityRowCard(activity: ac) }
                    }
                }
                .padding(16)
            }
            .scrollBounceBehavior(.basedOnSize)
        }
        .background(RefColor.pageBg)
        .sheet(item: activeSheetBinding) { item in
            SheetPanel(title: item.id) {
                let opts = optionsFor(item.id)
                let current = currentValue(for: item.id)
                ForEach(opts, id: \.self) { opt in
                    FilterOptionRow(label: opt, selected: current == opt) {
                        switch item.id {
                        case "時間": timeFilter = opt
                        case "分類": categoryFilter = opt
                        case "自選": customFilter = opt
                        default: sortFilter = opt
                        }
                        activeSheet = nil
                    }
                }
                if item.id == "自選" {
                    Text("提示：揀「南區（暫無結果示範）」可以即時預覽篩選後 0 結果的空狀態與「清除篩選」按鈕。")
                        .refFont(.s12).foregroundColor(RefColor.inkSecondary)
                }
            }
        }
    }

    private func optionsFor(_ key: String) -> [String] {
        if key == "時間" { return timeOpts }
        if key == "分類" { return catOpts }
        if key == "自選" { return customOpts }
        return sortOpts
    }

    private func currentValue(for key: String) -> String {
        switch key {
        case "時間": return timeFilter
        case "分類": return categoryFilter
        case "自選": return customFilter
        default: return sortFilter
        }
    }

    private var timeChipLabel: String { timeFilter == "全部時間" ? "時間" : timeFilter }
    private var catChipLabel: String { categoryFilter == "全部分類" ? "分類" : categoryFilter }

    private func filterChip(id: String, active: Bool, label: String) -> some View {
        Button(action: { activeSheet = id }) {
            HStack(spacing: 4) {
                Text(label).refFont(.s12, active ? .semibold : .medium).lineLimit(1)
                Image(systemName: "chevron.down").font(.system(size: 11))
            }
            .foregroundColor(active ? RefColor.chipSelectedText : RefColor.ink)
            .padding(.horizontal, 8).frame(maxWidth: .infinity, minHeight: 36)
            .background(active ? RefColor.chipSelectedBg : RefColor.card)
            .clipShape(Capsule())
            .overlay(Capsule().stroke(active ? RefColor.chipSelectedBorder : RefColor.chipPlainBorder, lineWidth: 1))
        }
        .buttonStyle(.plain)
    }
}

struct SheetId: Identifiable { let id: String }

struct PlayDetailView: View {
    @EnvironmentObject var store: AppStore
    let activity: ActivitiesItem
    @State private var isRegisterable: Bool
    @State private var section: String = "intro"

    init(id: String) {
        let a = FakeData.activities.first(where: { $0.id == id }) ?? FakeData.activities[0]
        self.activity = a
        _isRegisterable = State(initialValue: a.isRegisterable)
    }

    var body: some View {
        VStack(spacing: 0) {
            TopBarPlain(title: "活動詳情")
            ScrollView {
                VStack(alignment: .leading, spacing: 14) {
                    ZStack(alignment: .bottomLeading) {
                        RoundedRectangle(cornerRadius: RefRadius.group, style: .continuous)
                            .fill(RefColor.heroGradient)
                            .frame(height: 176)
                        HStack(alignment: .bottom) {
                            VStack(alignment: .leading, spacing: 8) {
                                HStack(spacing: 6) {
                                    StatusPill(text: activity.category, bg: RefColor.white, ink: RefColor.accentText)
                                    StatusPill(text: activity.ageLabel, bg: RefColor.peachSoft, ink: RefColor.accentText)
                                }
                                Text(activity.title).refFont(.s22, .bold).foregroundColor(RefColor.white).lineLimit(2)
                            }
                            Spacer()
                            refImage("icon_event").resizable().scaledToFit().frame(width: 76, height: 76).padding(.bottom, 14).padding(.trailing, 16)
                        }
                        .padding(16)
                    }
                    InfoCard {
                        KeyValueRow(key: "日期", value: activity.dateRangeLabel)
                        KeyValueRow(key: "地點", value: activity.location)
                        KeyValueRow(key: "主辦", value: activity.orgName)
                        if !activity.deadlineLabel.isEmpty { KeyValueRow(key: "報名截止", value: activity.deadlineLabel, valueColor: RefColor.danger) }
                        HStack {
                            Text("HK$\(activity.priceHkd)").refFont(.s28, .bold).foregroundColor(RefColor.accentText)
                            Spacer()
                            StatusPill(text: isRegisterable ? "可報名" : "停止報名",
                                       bg: isRegisterable ? RefColor.successSoft : RefColor.coolChipBg,
                                       ink: isRegisterable ? RefColor.successInk : RefColor.inkSecondary)
                        }
                    }
                    InfoCard {
                        Toggle("切換報名狀態（模擬伺服器 isRegisterable）", isOn: $isRegisterable).refFont(.s14).tint(RefColor.ctaStart)
                    }
                    SegmentedTabs(options: [("intro", "活動介紹"), ("fee", "收費"), ("schedule", "日程表"), ("notice", "參加須知")], selected: $section)
                    if section == "intro" {
                        InfoCard(title: "活動介紹") {
                            Text("由 \(activity.orgName) 舉辦的親子活動「\(activity.title)」。適合 \(activity.ageLabel) 小朋友與家長一齊參加，現場設有導師指導與互動環節。")
                                .refFont(.s14).foregroundColor(RefColor.ink).lineSpacing(4)
                        }
                    } else if section == "fee" {
                        InfoCard(title: "收費詳情") {
                            KeyValueRow(key: "每位報名費", value: "HK$\(activity.priceHkd)")
                            KeyValueRow(key: "費用包含", value: "場地・導師・材料（示範）")
                            KeyValueRow(key: "退改政策", value: "活動前 7 天可申請改期（示範）")
                        }
                    } else if section == "schedule" {
                        InfoCard(title: "日程表") {
                            KeyValueRow(key: "日期", value: activity.dateRangeLabel)
                            KeyValueRow(key: "10:00–10:30", value: "報到與熱身")
                            KeyValueRow(key: "10:30–11:30", value: "親子主題活動")
                            KeyValueRow(key: "11:30–12:00", value: "分享與大合照")
                        }
                    } else {
                        InfoCard(title: "參加須知") {
                            Text("・請提早 15 分鐘到達場地報到。").refFont(.s14).foregroundColor(RefColor.inkSecondary)
                            Text("・請穿著舒適衣物及室內鞋。").refFont(.s14).foregroundColor(RefColor.inkSecondary)
                            Text("・如需協助可撳下方「聯絡」查詢（示範 toast）。").refFont(.s14).foregroundColor(RefColor.inkSecondary)
                        }
                    }
                }
                .padding(16)
            }
            .scrollBounceBehavior(.basedOnSize)

            DetailFooter {
                Button { store.showToast("已記錄查詢意圖（示範：將聯絡 \(activity.orgName)）") } label: {
                    Text("聯絡").refFont(.s16, .semibold).foregroundColor(RefColor.accentText)
                        .frame(width: 96, height: 48).background(RefColor.peachActionBg).clipShape(Capsule())
                }
                if isRegisterable {
                    AaPrimaryButton(title: "報名") { store.push("/proto/play/\(activity.id)/enroll") }
                } else {
                    Button { store.showToast("此活動報名已截止") } label: {
                        Text("暫停報名").refFont(.s16, .bold).foregroundColor(RefColor.inkSecondary)
                            .frame(maxWidth: .infinity).frame(height: 48).background(RefColor.coolChipBg).clipShape(Capsule())
                    }
                }
            }
        }
        .background(RefColor.pageBg)
    }
}

struct SchoolsView: View {
    @EnvironmentObject var store: AppStore
    @State private var stage = ""
    @State private var district = "all"
    @State private var network = "all"
    @State private var custom = "all"
    @State private var sheet: String?

    private var filtered: [SchoolsItem] {
        FakeData.schools.filter { s in
            (stage.isEmpty || s.stage == stage) &&
            (district == "all" || s.district == district) &&
            (network == "all" || (network == "cw" && s.district == "central_and_western") || (network == "other" && s.district != "central_and_western")) &&
            (custom == "all" || s.band == custom)
        }
    }

    var body: some View {
        VStack(spacing: 0) {
            TopBarPlain(title: "學校")
            ScrollView(.horizontal, showsIndicators: false) {
                HStack(spacing: 8) {
                    PillChip(title: stage.isEmpty ? "階段 ▾" : "\(stage) ▾", selected: !stage.isEmpty) { sheet = "階段" }
                    PillChip(title: district == "all" ? "地區 ▾" : "\(districtLabel(district)) ▾", selected: district != "all") { sheet = "地區" }
                    PillChip(title: network == "all" ? "校網 ▾" : "校網已選 ▾", selected: network != "all") { sheet = "校網" }
                    PillChip(title: custom == "all" ? "自選 ▾" : "\(custom) ▾", selected: custom != "all") { sheet = "自選" }
                }
                .padding(.horizontal, 16)
            }
            .padding(.vertical, 8)
            .background(RefColor.pageBg)

            ScrollView {
                VStack(spacing: 12) {
                    Text("共 \(filtered.count) 間學校（本地假資料）").refFont(.s12).foregroundColor(RefColor.inkSecondary).frame(maxWidth: .infinity, alignment: .leading)
                    if filtered.isEmpty {
                        EmptyStateCard(title: "未有符合條件的學校", subtitle: "清除部分篩選再試下。", buttonLabel: "清除篩選") {
                            stage = ""; district = "all"; network = "all"; custom = "all"
                        }
                    }
                    ForEach(filtered, id: \.id) { s in
                        Button { store.push("/proto/schools/\(s.id)") } label: {
                            VStack(alignment: .leading, spacing: 8) {
                                HStack {
                                    StatusPill(text: s.stage, bg: RefColor.peachActionBg, ink: RefColor.peachActionText)
                                    StatusPill(text: s.band, bg: RefColor.lavenderSoft, ink: RefColor.scriptPurple)
                                    Spacer()
                                }
                                Text(s.name).refFont(.s18, .semibold).foregroundColor(RefColor.ink).lineLimit(2)
                                Text("\(districtLabel(s.district))・\(s.address)").refFont(.s13).foregroundColor(RefColor.inkSecondary)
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
            SheetPanel(title: item.id == "校網" ? "校網篩選" : "篩選：\(item.id)") {
                switch item.id {
                case "階段":
                    ForEach([("", "全部階段"), ("幼稚園", "幼稚園"), ("國際學校", "國際學校")], id: \.0) { val, label in
                        FilterOptionRow(label: label, selected: stage == val) { stage = val; network = "all"; sheet = nil }
                    }
                case "地區":
                    ForEach([("all", "全部地區"), ("central_and_western", "中西區"), ("wan_chai", "灣仔區"), ("kowloon_city", "九龍城區")], id: \.0) { val, label in
                        FilterOptionRow(label: label, selected: district == val) { district = val; sheet = nil }
                    }
                case "校網":
                    if stage.isEmpty {
                        InfoCard {
                            Image(systemName: "info.circle.fill").font(.system(size: 22)).foregroundColor(RefColor.accentText)
                            Text("請先選擇階段後，才能查看相應校網").refFont(.s16, .semibold).foregroundColor(RefColor.ink)
                            Text("揀好階段之後，呢度就會顯示對應嘅校網選項。").refFont(.s13).foregroundColor(RefColor.inkSecondary)
                            AaPrimaryButton(title: "先選擇階段") { sheet = "階段" }
                        }
                    } else {
                        Text("已選階段：\(stage)").refFont(.s13).foregroundColor(RefColor.inkSecondary)
                        ForEach([("all", "全部校網（\(stage)）"), ("cw", "校網 11・中西區網絡示例"), ("other", "其他地區校網示例")], id: \.0) { val, label in
                            FilterOptionRow(label: label, selected: network == val) { network = val; sheet = nil }
                        }
                    }
                default:
                    ForEach([("all", "全部類型"), ("非牟利", "非牟利"), ("私立/國際", "私立/國際")], id: \.0) { val, label in
                        FilterOptionRow(label: label, selected: custom == val) { custom = val; sheet = nil }
                    }
                }
            }
        }
    }
}

struct SchoolDetailView: View {
    @EnvironmentObject var store: AppStore
    let school: SchoolsItem

    init(id: String) {
        self.school = FakeData.schools.first(where: { $0.id == id }) ?? FakeData.schools[0]
    }

    var body: some View {
        VStack(spacing: 0) {
            TopBarPlain(title: "學校詳情")
            ScrollView {
                VStack(alignment: .leading, spacing: 16) {
                    InfoCard {
                        refImage("icon_school").resizable().scaledToFit().frame(width: 64, height: 64)
                        Text(school.name).refFont(.s22, .bold).foregroundColor(RefColor.ink)
                        HStack(spacing: 8) {
                            StatusPill(text: school.stage, bg: RefColor.peachActionBg, ink: RefColor.peachActionText)
                            StatusPill(text: school.band, bg: RefColor.lavenderSoft, ink: RefColor.scriptPurple)
                            StatusPill(text: districtLabel(school.district), bg: RefColor.mintSoft, ink: RefColor.liveInk)
                        }
                        KeyValueRow(key: "地址", value: school.address)
                        KeyValueRow(key: "資料性質", value: "本地示範假資料")
                    }
                    InfoCard(title: "簡介") {
                        Text("此頁為學校檔案示範模板，展示階段、地區與學校類別標籤，不連接任何外部學校資料庫。").refFont(.s14).foregroundColor(RefColor.inkSecondary)
                        AaPrimaryButton(title: "聯絡學校") { store.showToast("示範：將聯絡 \(school.name)") }
                    }
                }
                .padding(16)
            }
        }
        .background(RefColor.pageBg)
    }
}

extension Array where Element: Hashable {
    func uniqued() -> [Element] {
        var seen = Set<Element>()
        return filter { seen.insert($0).inserted }
    }
}
