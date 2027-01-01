import SwiftUI

struct CourseCardCompact: View {
    let course: CoursesItem
    var body: some View {
        VStack(alignment: .leading, spacing: 8) {
            HStack {
                StatusPill(text: course.tag, bg: RefColor.peachActionBg, ink: RefColor.peachActionText)
                Spacer()
                Text(course.category).refFont(.s11).foregroundColor(RefColor.inkSecondary)
            }
            Text(course.title)
                .refFont(.s16, .semibold)
                .foregroundColor(RefColor.ink)
                .lineLimit(2)
                .fixedSize(horizontal: false, vertical: true)
            Text(course.orgName).refFont(.s12).foregroundColor(RefColor.inkSecondary).lineLimit(1)
            Text("\(course.lessonCount)節・每節 HK$\(course.perLessonHkd)")
                .refFont(.s12).foregroundColor(RefColor.inkSecondary).lineLimit(1)
            HStack(alignment: .lastTextBaseline) {
                Text("HK$\(course.priceHkd)").refFont(.s18, .bold).foregroundColor(RefColor.accentText)
                Spacer()
                Text(districtLabel(course.district)).refFont(.s11).foregroundColor(RefColor.inkSecondary)
            }
        }
        .padding(12)
        .frame(maxWidth: .infinity, alignment: .topLeading)
        .background(RefColor.card)
        .clipShape(RoundedRectangle(cornerRadius: RefRadius.card, style: .continuous))
        .overlay(RoundedRectangle(cornerRadius: RefRadius.card, style: .continuous).stroke(RefColor.hairlineCool, lineWidth: 1))
    }
}

struct CourseWideRow: View {
    let course: CoursesItem
    var body: some View {
        HStack(alignment: .top, spacing: 12) {
            RoundedRectangle(cornerRadius: 14)
                .fill(RefColor.tint(named: "coral"))
                .frame(width: 56, height: 56)
                .overlay(Image(systemName: "paintpalette").font(.system(size: 22)).foregroundColor(RefColor.accentText))
            VStack(alignment: .leading, spacing: 6) {
                Text(course.title).refFont(.s16, .semibold).foregroundColor(RefColor.ink).lineLimit(2)
                Text("\(course.orgName)・\(districtLabel(course.district))").refFont(.s12).foregroundColor(RefColor.inkSecondary).lineLimit(1)
                Text(course.scheduleText).refFont(.s12).foregroundColor(RefColor.inkSecondary).lineLimit(1)
                HStack(spacing: 8) {
                    Text("HK$\(course.priceHkd) / \(course.lessonCount)節").refFont(.s16, .bold).foregroundColor(RefColor.accentText)
                    Text("每節 HK$\(course.perLessonHkd)").refFont(.s12).foregroundColor(RefColor.inkSecondary)
                }
            }
            Spacer(minLength: 0)
            Image(systemName: "chevron.right").font(.system(size: 14, weight: .semibold)).foregroundColor(RefColor.tabInactive).padding(.top, 18)
        }
        .padding(14)
        .cardStyle(radius: RefRadius.card)
    }
}

struct HomeView: View {
    @EnvironmentObject var store: AppStore
    @State private var modulePage = 0

    private let gridCols = Array(repeating: GridItem(.flexible(), spacing: 4), count: 5)

    var body: some View {
        VStack(spacing: 0) {
            HStack(spacing: 10) {
                InitialDisc(text: "A", size: 44, bg: RefColor.peachActionBg, ink: RefColor.accentText)
                VStack(alignment: .leading, spacing: 2) {
                    Text("Hello, \(store.userName)").refFont(.s20, .bold).foregroundColor(RefColor.ink)
                    Text("今日想同小朋友做啲咩？").refFont(.s12).foregroundColor(RefColor.inkSecondary)
                }
                Spacer()
                Button { store.push("/proto/hub") } label: {
                    Text(L.t("common.directory", lang: store.lang))
                        .refFont(.s12, .semibold)
                        .foregroundColor(RefColor.accentText)
                        .padding(.horizontal, 12).padding(.vertical, 8)
                        .background(RefColor.peachActionBg)
                        .clipShape(Capsule())
                }
            }
            .padding(.horizontal, RefSpace.pageGutter)
            .padding(.top, 8)
            .padding(.bottom, 10)
            .background(RefColor.pageBg)

            ScrollView {
                VStack(alignment: .leading, spacing: 20) {
                    Button { store.push("/proto/search") } label: {
                        HStack(spacing: 8) {
                            Image(systemName: "magnifyingglass").font(.system(size: 16)).foregroundColor(RefColor.inkSecondary)
                            Text("搜尋課程、活動、學校…").refFont(.s14).foregroundColor(RefColor.inkSecondary)
                            Spacer()
                        }
                        .padding(.horizontal, 16)
                        .frame(height: 44)
                        .background(RefColor.card)
                        .clipShape(RoundedRectangle(cornerRadius: RefRadius.field, style: .continuous))
                        .overlay(RoundedRectangle(cornerRadius: RefRadius.field, style: .continuous).stroke(RefColor.hairline, lineWidth: 1))
                    }
                    .buttonStyle(.plain)

                    moduleGridCard
                    vipBanner
                    importantToday
                    weeklyPlan
                    weekActivities
                    featuredCourses
                }
                .padding(.horizontal, RefSpace.pageGutter)
                .padding(.top, 4)
                .padding(.bottom, 28)
            }
            .scrollBounceBehavior(.basedOnSize)
        }
        .background(RefColor.pageBg)
    }

    private var moduleGridCard: some View {
        let items = FakeData.modules.filter { $0.page == (modulePage == 0 ? 1 : 2) }
        return VStack(spacing: 10) {
            LazyVGrid(columns: gridCols, alignment: .center, spacing: 12) {
                ForEach(items, id: \.labelKey) { m in
                    Button { store.push(m.route) } label: {
                        VStack(spacing: 6) {
                            refImage(m.icon)
                                .resizable()
                                .scaledToFit()
                                .frame(width: 44, height: 44)
                            Text(store.lang == .en ? m.labelEn : m.labelZh)
                                .refFont(.s11, .medium)
                                .foregroundColor(RefColor.ink)
                                .lineLimit(1)
                                .minimumScaleFactor(0.85)
                        }
                        .frame(maxWidth: .infinity, minHeight: 68)
                        .contentShape(Rectangle())
                    }
                    .buttonStyle(.plain)
                }
            }
            .frame(minHeight: 156, alignment: .top)
            .gesture(DragGesture(minimumDistance: 24).onEnded { v in
                if v.translation.width < -30 { withAnimation { modulePage = 1 } }
                if v.translation.width > 30 { withAnimation { modulePage = 0 } }
            })

            HStack(spacing: 12) {
                Button { withAnimation { modulePage = 0 } } label: {
                    Image(systemName: "chevron.left").font(.system(size: 13, weight: .semibold)).foregroundColor(modulePage == 0 ? RefColor.tabInactive : RefColor.accentText)
                        .frame(width: 28, height: 28).contentShape(Rectangle())
                }
                Spacer()
                ForEach(0..<2, id: \.self) { p in
                    Button { withAnimation { modulePage = p } } label: {
                        Circle()
                            .fill(modulePage == p ? RefColor.ctaStart : RefColor.hairlineCool)
                            .frame(width: modulePage == p ? 18 : 7, height: 7)
                    }
                    .accessibilityLabel("第 \(p + 1) 頁模組")
                }
                Spacer()
                Button { withAnimation { modulePage = 1 } } label: {
                    Image(systemName: "chevron.right").font(.system(size: 13, weight: .semibold)).foregroundColor(modulePage == 1 ? RefColor.tabInactive : RefColor.accentText)
                        .frame(width: 28, height: 28).contentShape(Rectangle())
                }
            }
            .padding(.horizontal, 24)
        }
        .padding(.top, 12)
        .padding(.bottom, 8)
        .background(RefColor.card)
        .clipShape(RoundedRectangle(cornerRadius: RefRadius.group, style: .continuous))
    }

    private var vipBanner: some View {
        Button { store.push("/proto/vip") } label: {
            HStack(spacing: 8) {
                VStack(alignment: .leading, spacing: 8) {
                    Text("立即開通 VIP").refFont(.s20, .bold).foregroundColor(RefColor.accentText)
                    Text("更多 AI 提問配額與會員專屬禮遇").refFont(.s12).foregroundColor(RefColor.inkSecondary).lineLimit(2)
                    Text("了解詳情")
                        .refFont(.s12, .semibold).foregroundColor(RefColor.white)
                        .padding(.horizontal, 14).padding(.vertical, 6)
                        .background(RefColor.ctaGradient)
                        .clipShape(Capsule())
                }
                .frame(maxWidth: .infinity, alignment: .leading)
                refImage("vip_art")
                    .resizable().scaledToFit()
                    .frame(width: 112, height: 78)
            }
            .padding(16)
            .background(RefColor.vipBannerGradient)
            .clipShape(RoundedRectangle(cornerRadius: 22, style: .continuous))
        }
        .buttonStyle(.plain)
    }

    private var importantToday: some View {
        VStack(alignment: .leading, spacing: 12) {
            SectionHeaderRow(title: "今日重要的事情", actionLabel: "新增任務 ›") { store.push("/proto/tasks") }
            ScrollView(.horizontal, showsIndicators: false) {
                HStack(spacing: 12) {
                    Button { store.push("/proto/parenting/pregnancy") } label: {
                        VStack(alignment: .leading, spacing: 8) {
                            StatusPill(text: "孕期提醒", bg: RefColor.lavenderSoft, ink: RefColor.scriptPurple)
                            Text("16週3天 產檢小貼士").refFont(.s16, .semibold).foregroundColor(RefColor.ink).lineLimit(2).frame(height: 42, alignment: .topLeading)
                            Text("今日已記錄心情・查看日記 ›").refFont(.s12).foregroundColor(RefColor.inkSecondary)
                        }
                        .padding(14).frame(width: 214, alignment: .leading).cardStyle(radius: RefRadius.card)
                    }
                    .buttonStyle(.plain)
                    Button { store.push("/proto/tasks") } label: {
                        VStack(alignment: .leading, spacing: 8) {
                            StatusPill(text: "7天親子任務", bg: RefColor.peachActionBg, ink: RefColor.accentText)
                            Text(FakeData.taskPack.title).refFont(.s16, .semibold).foregroundColor(RefColor.ink).lineLimit(2).frame(height: 42, alignment: .topLeading)
                            Text("今日未完成・約 5 分鐘 ›").refFont(.s12).foregroundColor(RefColor.inkSecondary)
                        }
                        .padding(14).frame(width: 214, alignment: .leading).cardStyle(radius: RefRadius.card)
                    }
                    .buttonStyle(.plain)
                    Button { store.push("/proto/calendar") } label: {
                        VStack(alignment: .leading, spacing: 8) {
                            StatusPill(text: "今日日程", bg: RefColor.mintSoft, ink: RefColor.liveInk)
                            Text("新一年家庭早餐 10:00").refFont(.s16, .semibold).foregroundColor(RefColor.ink).lineLimit(2).frame(height: 42, alignment: .topLeading)
                            Text("屋企樓下餐廳・查看日曆 ›").refFont(.s12).foregroundColor(RefColor.inkSecondary).lineLimit(1)
                        }
                        .padding(14).frame(width: 214, alignment: .leading).cardStyle(radius: RefRadius.card)
                    }
                    .buttonStyle(.plain)
                }
            }
            .scrollBounceBehavior(.basedOnSize)
        }
    }

    private var weeklyPlan: some View {
        Button { store.push("/proto/calendar") } label: {
            VStack(alignment: .leading, spacing: 12) {
                HStack {
                    Text("本週計畫").refFont(.s20, .semibold).foregroundColor(RefColor.ink)
                    Spacer()
                    Text("查看日程 ›").refFont(.s13, .medium).foregroundColor(RefColor.accentText)
                }
                HStack(spacing: 4) {
                    ForEach(Array(zip(["五", "六", "日", "一", "二", "三", "四"], [1, 2, 3, 4, 5, 6, 7])), id: \.0) { wd, d in
                        VStack(spacing: 6) {
                            Text(wd).refFont(.s11).foregroundColor(RefColor.inkSecondary)
                            ZStack {
                                if d == 1 { Circle().fill(RefColor.ctaStart).frame(width: 32, height: 32) }
                                Text("\(d)").refFont(.s14, d == 1 ? .bold : .medium).foregroundColor(d == 1 ? RefColor.white : RefColor.ink)
                            }
                            Circle().fill([1, 4].contains(d) ? RefColor.brandOrange : Color.clear).frame(width: 5, height: 5)
                        }
                        .frame(maxWidth: .infinity)
                    }
                }
                HStack(spacing: 8) {
                    StatusPill(text: "10:00 家庭早餐", bg: RefColor.peachActionBg, ink: RefColor.peachActionText)
                    StatusPill(text: "1月5日 家長日", bg: RefColor.lavenderSoft, ink: RefColor.scriptPurple)
                    Spacer()
                }
            }
            .padding(16)
            .background(RefColor.card)
            .clipShape(RoundedRectangle(cornerRadius: RefRadius.group, style: .continuous))
            .overlay(RoundedRectangle(cornerRadius: RefRadius.group, style: .continuous).stroke(RefColor.hairlineCool, lineWidth: 1))
        }
        .buttonStyle(.plain)
    }

    private var weekActivities: some View {
        VStack(alignment: .leading, spacing: 12) {
            SectionHeaderRow(title: "本週活動", actionLabel: "全部活動 ›") { store.push("/proto/play/activities") }
            ForEach(Array(FakeData.activities.prefix(3)), id: \.id) { ac in
                Button { store.push("/proto/play/\(ac.id)") } label: {
                    HStack(spacing: 12) {
                        RoundedRectangle(cornerRadius: 14)
                            .fill(RefColor.heroGradient)
                            .frame(width: 64, height: 64)
                            .overlay(refImage("icon_event").resizable().scaledToFit().frame(width: 42, height: 42))
                        VStack(alignment: .leading, spacing: 5) {
                            Text(ac.title).refFont(.s16, .semibold).foregroundColor(RefColor.ink).lineLimit(1)
                            Text("\(ac.dateRangeLabel)").refFont(.s12).foregroundColor(RefColor.inkSecondary).lineLimit(1)
                            Text("\(ac.location)・HK$\(ac.priceHkd)").refFont(.s12).foregroundColor(RefColor.inkSecondary).lineLimit(1)
                        }
                        Spacer(minLength: 4)
                        Image(systemName: "chevron.right").font(.system(size: 14)).foregroundColor(RefColor.tabInactive)
                    }
                    .padding(12)
                    .cardStyle(radius: RefRadius.card)
                }
                .buttonStyle(.plain)
            }
        }
    }

    private var featuredCourses: some View {
        VStack(alignment: .leading, spacing: 12) {
            SectionHeaderRow(title: "重點課程", actionLabel: "發現更多 ›") { store.push("/proto/courses") }
            LazyVGrid(columns: [GridItem(.flexible(), spacing: 12), GridItem(.flexible(), spacing: 12)], spacing: 12) {
                ForEach(Array(FakeData.courses.prefix(4)), id: \.id) { course in
                    Button { store.push("/proto/courses/course/\(course.id)") } label: {
                        CourseCardCompact(course: course)
                    }
                    .buttonStyle(.plain)
                }
            }
        }
    }
}

struct SearchView: View {
    @EnvironmentObject var store: AppStore
    let route: RouteItem
    @State private var query = ""

    private var filteredCourses: [CoursesItem] {
        let q = query.trimmingCharacters(in: .whitespaces)
        if q.isEmpty { return [] }
        return FakeData.courses.filter {
            $0.title.localizedCaseInsensitiveContains(q) || $0.orgName.localizedCaseInsensitiveContains(q) || $0.category.localizedCaseInsensitiveContains(q) || districtLabel($0.district).contains(q)
        }
    }

    private var filteredActivities: [ActivitiesItem] {
        let q = query.trimmingCharacters(in: .whitespaces)
        if q.isEmpty { return [] }
        return FakeData.activities.filter {
            $0.title.localizedCaseInsensitiveContains(q) || $0.location.localizedCaseInsensitiveContains(q) || $0.category.localizedCaseInsensitiveContains(q) || districtLabel($0.district).contains(q)
        }
    }

    private var filteredSchools: [SchoolsItem] {
        let q = query.trimmingCharacters(in: .whitespaces)
        if q.isEmpty { return [] }
        return FakeData.schools.filter { $0.name.contains(q) || districtLabel($0.district).contains(q) }
    }

    var body: some View {
        VStack(spacing: 0) {
            TopBarPlain(title: "搜尋")
            VStack(spacing: 12) {
                HStack(spacing: 8) {
                    Image(systemName: "magnifyingglass").font(.system(size: 16)).foregroundColor(RefColor.inkSecondary)
                    TextField("輸入課程、活動或學校名稱", text: $query).refFont(.s14)
                    if !query.isEmpty {
                        Button { query = "" } label: {
                            Image(systemName: "xmark.circle.fill").font(.system(size: 16)).foregroundColor(RefColor.tabInactive)
                        }
                    }
                }
                .padding(.horizontal, 14).frame(height: 46)
                .background(RefColor.inputBg)
                .clipShape(RoundedRectangle(cornerRadius: RefRadius.field, style: .continuous))
                .padding(.horizontal, 16)
                FlowLayout(spacing: 8) {
                    ForEach(["陶藝", "音樂", "中西區", "親子", "幼稚園"], id: \.self) { chip in
                        PillChip(title: chip, selected: query == chip) { query = chip }
                    }
                }
                .padding(.horizontal, 16)
            }
            .padding(.vertical, 10)
            .background(RefColor.pageBg)

            ScrollView {
                VStack(alignment: .leading, spacing: 12) {
                    if query.isEmpty {
                        EmptyStateCard(title: "輸入關鍵字或揀建議標籤", subtitle: "即時喺本地示範課程、活動同學校資料入面搵。")
                    } else if filteredCourses.isEmpty && filteredActivities.isEmpty && filteredSchools.isEmpty {
                        EmptyStateCard(title: "搵唔到「\(query)」相關結果", subtitle: "試下其他關鍵字，例如「陶藝」或者「中西區」。", buttonLabel: "清除搜尋") { query = "" }
                    } else {
                        if !filteredCourses.isEmpty {
                            SectionHeaderRow(title: "課程 (\(filteredCourses.count))")
                            ForEach(filteredCourses, id: \.id) { c in
                                Button { store.push("/proto/courses/course/\(c.id)") } label: { CourseWideRow(course: c) }.buttonStyle(.plain)
                            }
                        }
                        if !filteredActivities.isEmpty {
                            SectionHeaderRow(title: "活動 (\(filteredActivities.count))")
                            ForEach(filteredActivities, id: \.id) { a in
                                Button { store.push("/proto/play/\(a.id)") } label: {
                                    InfoCard(title: a.title) {
                                        Text("\(a.dateRangeLabel)・\(a.location)").refFont(.s13).foregroundColor(RefColor.inkSecondary)
                                        Text("HK$\(a.priceHkd)").refFont(.s16, .bold).foregroundColor(RefColor.accentText)
                                    }
                                }.buttonStyle(.plain)
                            }
                        }
                        if !filteredSchools.isEmpty {
                            SectionHeaderRow(title: "學校 (\(filteredSchools.count))")
                            ForEach(filteredSchools, id: \.id) { s in
                                Button { store.push("/proto/schools/\(s.id)") } label: {
                                    InfoCard(title: s.name) {
                                        Text("\(s.stage)・\(districtLabel(s.district))").refFont(.s13).foregroundColor(RefColor.inkSecondary)
                                    }
                                }.buttonStyle(.plain)
                            }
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

struct HubRouteGroup: Identifiable {
    var id: String { title }
    let title: String
    let routes: [(label: String, path: String)]
}

struct HubView: View {
    @EnvironmentObject var store: AppStore

    private let groups: [HubRouteGroup] = [
        HubRouteGroup(title: "首頁與探索", routes: [
            ("首頁 Home", "/proto/home"),
            ("搜尋 Search", "/proto/search"),
            ("機構分頁 Courses?tab=org", "/proto/courses?tab=org"),
            ("課程詳情 cs1（價格 Hero）", "/proto/courses/course/cs1"),
            ("機構詳情 org1", "/proto/courses/org/org1"),
            ("課程比較 Compare", "/proto/courses/compare"),
            ("活動列表（4 篩選）", "/proto/play/activities"),
            ("活動詳情（可報名）", "/proto/play/ac1"),
            ("活動詳情（截止報名）", "/proto/play/ac3"),
            ("學校列表（校網前提篩選）", "/proto/schools"),
            ("學校詳情 sc1", "/proto/schools/sc1"),
            ("比賽列表", "/proto/matches"),
            ("比賽詳情・開放報名", "/proto/matches/m1?state=open"),
            ("比賽詳情・已結束", "/proto/matches/m4?state=ended"),
            ("報名流程・項目", "/proto/matches/m1/enroll"),
            ("報名流程・參賽者", "/proto/matches/m1/enroll?step=participants"),
            ("報名流程・支付", "/proto/play/ac1/enroll?step=pay"),
            ("報名流程・成功頁", "/proto/matches/m1/enroll?step=done")
        ]),
        HubRouteGroup(title: "訂單・我的比賽・證書", routes: [
            ("我的比賽與活動", "/proto/matches/mine"),
            ("訂單券・待使用", "/proto/matches/orders/ord1"),
            ("訂單券・已核銷預覽", "/proto/matches/orders/ord2"),
            ("訂單券・已過期預覽", "/proto/matches/orders/ord3"),
            ("證書列表", "/proto/matches/mine/certs"),
            ("證書詳情（待領取 cf2）", "/proto/matches/mine/certs/cf2")
        ]),
        HubRouteGroup(title: "改善意見 Wishes（PO-039）", routes: [
            ("意見概覽（環形圖）", "/proto/wishes?tab=overview"),
            ("意見板（投票凍結排序）", "/proto/wishes?tab=board"),
            ("提交意見表單", "/proto/wishes?tab=form")
        ]),
        HubRouteGroup(title: "Me 與家庭帳戶", routes: [
            ("Me 主頁", "/proto/me"),
            ("個人資料", "/proto/me/profile"),
            ("家庭成員名單", "/proto/home/family-members"),
            ("邀請家人", "/proto/me/family/invite"),
            ("邀請好友・米星", "/proto/invite"),
            ("邀請紀錄", "/proto/invite/records"),
            ("通知中心", "/proto/notifications"),
            ("設定", "/proto/me/settings"),
            ("通知設定", "/proto/me/settings/notifications"),
            ("私隱設定（匯出/刪除）", "/proto/me/settings/privacy"),
            ("語言選擇", "/proto/me/language"),
            ("我的收藏", "/proto/me/favorites"),
            ("我的文件", "/proto/me/documents"),
            ("孩子檔案列表", "/proto/me/children"),
            ("添加孩子資料", "/proto/me/child"),
            ("孩子詳情・基本資料", "/proto/me/children/c1?tab=basic"),
            ("孩子詳情・報名活動", "/proto/me/children/c2?tab=activities"),
            ("孩子詳情・證書記錄", "/proto/me/children/c1?tab=certificates"),
            ("補充家庭信息（60→100%）", "/proto/account/area"),
            ("家庭天賦報告", "/proto/me/family-report"),
            ("聯繫我們", "/proto/me/contact"),
            ("關於 Aimeee", "/proto/me/about"),
            ("合作與夥伴", "/proto/me/partner"),
            ("登入頁（未勾選同意）", "/proto/sign-in")
        ]),
        HubRouteGroup(title: "會員・米星・AI 工具", routes: [
            ("VIP・月費（無贈送條）", "/proto/vip?tier=vip&billing=monthly"),
            ("VIP・年費（有限時贈送）", "/proto/vip?tier=vip&billing=yearly"),
            ("SSVIP・月費", "/proto/vip?tier=ssvip&billing=monthly"),
            ("米星錢包", "/proto/stars"),
            ("米星明細", "/proto/stars/records"),
            ("米星商城", "/proto/stars/shop"),
            ("商品詳情 sp1（5 狀態預覽）", "/proto/stars/shop/sp1"),
            ("AI 工具 Hub（只有 2 張卡）", "/proto/ai-tools"),
            ("獎勵（小朋友任務星星）", "/proto/ai-tools/rewards"),
            ("模擬小銀行", "/proto/ai-tools/bank")
        ]),
        HubRouteGroup(title: "AI 對話・日曆・任務包", routes: [
            ("選擇 AI 顧問", "/proto/chat/pick"),
            ("AI 對話（首次私隱同意）", "/proto/chat"),
            ("全部日曆 2027年1月", "/proto/calendar"),
            ("姐姐日程・日程", "/proto/calendar/helper?tab=schedule"),
            ("姐姐日程・放假", "/proto/calendar/helper?tab=leave"),
            ("姐姐日程・家務", "/proto/calendar/helper?tab=chores"),
            ("姐姐日程・小朋友紀錄", "/proto/calendar/helper?tab=child-records"),
            ("7 天任務包", "/proto/tasks"),
            ("任務包第 1 天", "/proto/tasks/day/1"),
            ("我的任務包", "/proto/tasks/mine")
        ]),
        HubRouteGroup(title: "育兒與孕期記錄", routes: [
            ("育兒 Hub（階段切換）", "/proto/parenting"),
            ("孕期日記首頁", "/proto/parenting/pregnancy"),
            ("孕吐記錄（CRUD）", "/proto/parenting/vomit"),
            ("寶寶日常記錄", "/proto/parenting/baby-log"),
            ("成長時間線", "/proto/parenting/timeline"),
            ("疫苗接種", "/proto/parenting/vaccines"),
            ("孕期日曆", "/proto/parenting/pregcal"),
            ("待產包清單", "/proto/parenting/prep"),
            ("胎動記錄", "/proto/parenting/kicks"),
            ("孕期待辦", "/proto/parenting/todo"),
            ("產檢提示", "/proto/parenting/notices"),
            ("孕期里程碑", "/proto/parenting/milestones"),
            ("媽媽日誌", "/proto/parenting/mum-log"),
            ("副食記錄", "/proto/parenting/food")
        ]),
        HubRouteGroup(title: "非家長角色殼（切換角色用下方卡）", routes: [
            ("姐姐模式 Helper（英文）", "/proto/helper"),
            ("姐姐快速記錄 Log（8 格）", "/proto/helper/log"),
            ("陪月模式", "/proto/nanny"),
            ("長輩模式（大字）", "/proto/grandparent"),
            ("司機模式", "/proto/driver"),
            ("門市核銷模式（試 4821）", "/proto/staff")
        ]),
        HubRouteGroup(title: "首頁其他模組入口", routes: [
            ("專家目錄", "/proto/expert-directory"),
            ("專家教學", "/proto/experts"),
            ("僱傭資訊", "/proto/employment"),
            ("親子旅遊", "/proto/travel"),
            ("升學資訊", "/proto/admissions"),
            ("親子盛會", "/proto/gala"),
            ("測試入口", "/proto/test")
        ])
    ]

    private var columns: [GridItem] { [GridItem(.flexible(), spacing: 10), GridItem(.flexible(), spacing: 10)] }

    var body: some View {
        VStack(spacing: 0) {
            TopBarPlain(title: "目錄與流程總覽", rightLabel: "首頁") { store.goTab("/proto/home") }
            ScrollView {
                VStack(alignment: .leading, spacing: 20) {
                    InfoCard(title: "角色切換（切換即重置導航到該角色首頁）") {
                        LazyVGrid(columns: columns, spacing: 10) {
                            ForEach(FakeData.roles, id: \.id) { r in
                                Button { store.switchRole(r.id) } label: {
                                    VStack(alignment: .leading, spacing: 4) {
                                        HStack {
                                            Text(r.labelZh).refFont(.s14, .semibold).foregroundColor(RefColor.ink)
                                            Spacer()
                                            if store.roleId == r.id {
                                                Image(systemName: "checkmark.circle.fill").font(.system(size: 14)).foregroundColor(RefColor.ctaStart)
                                            }
                                        }
                                        Text("\(r.labelEn)・\(r.homeRoute)").refFont(.s11).foregroundColor(RefColor.inkSecondary).lineLimit(1)
                                    }
                                    .padding(10)
                                    .frame(maxWidth: .infinity, alignment: .leading)
                                    .background(store.roleId == r.id ? RefColor.chipSelectedBg : RefColor.peachSoft)
                                    .clipShape(RoundedRectangle(cornerRadius: RefRadius.small, style: .continuous))
                                    .overlay(RoundedRectangle(cornerRadius: RefRadius.small).stroke(store.roleId == r.id ? RefColor.chipSelectedBorder : RefColor.hairline, lineWidth: 1))
                                }
                                .buttonStyle(.plain)
                            }
                        }
                    }

                    InfoCard(title: "語言與會員層級（測試配額彈窗用）") {
                        Text("介面語言").refFont(.s13).foregroundColor(RefColor.inkSecondary)
                        HStack(spacing: 8) {
                            PillChip(title: "繁體中文", selected: store.lang == .zhHK) { store.setLanguage(.zhHK) }
                            PillChip(title: "English", selected: store.lang == .en) { store.setLanguage(.en) }
                        }
                        Text("目前會員層級：\(store.userTier.uppercased())").refFont(.s13).foregroundColor(RefColor.inkSecondary)
                        FlowLayout(spacing: 8) {
                            ForEach(["free", "vip", "svip", "ssvip"], id: \.self) { t in
                                PillChip(title: t.uppercased(), selected: store.userTier == t) { store.userTier = t }
                            }
                        }
                    }

                    VStack(spacing: 10) {
                        AaPrimaryButton(title: "重置示範資料（回 Home）") { store.reset() }
                        HStack(spacing: 10) {
                            Button { store.aiConsentGiven = false; store.showToast("已重置 AI 私隱同意，下次入 Chat 會再彈聲明") } label: {
                                Text("重置 AI 私隱同意").refFont(.s13, .semibold).foregroundColor(RefColor.accentText)
                                    .frame(maxWidth: .infinity).padding(.vertical, 12).cardStyle(radius: RefRadius.pill)
                            }
                            Button { store.goTab("/proto/helper/log") } label: {
                                Text("姐姐 Log 示範").refFont(.s13, .semibold).foregroundColor(RefColor.accentText)
                                    .frame(maxWidth: .infinity).padding(.vertical, 12).cardStyle(radius: RefRadius.pill)
                            }
                        }
                    }

                    ForEach(groups) { group in
                        VStack(alignment: .leading, spacing: 10) {
                            Text(group.title).refFont(.s18, .semibold).foregroundColor(RefColor.ink)
                            InfoCard(padding: 0) {
                                VStack(spacing: 0) {
                                    ForEach(Array(group.routes.enumerated()), id: \.offset) { idx, item in
                                        Button { store.push(item.path) } label: {
                                            HStack {
                                                Text(item.label).refFont(.s14, .medium).foregroundColor(RefColor.ink).lineLimit(1)
                                                Spacer()
                                                Image(systemName: "chevron.right").font(.system(size: 13)).foregroundColor(RefColor.tabInactive)
                                            }
                                            .padding(.horizontal, 14)
                                            .frame(minHeight: 48)
                                            .contentShape(Rectangle())
                                        }
                                        .buttonStyle(.plain)
                                        if idx < group.routes.count - 1 {
                                            Divider().padding(.leading, 14).overlay(RefColor.hairlineCool)
                                        }
                                    }
                                }
                            }
                        }
                    }
                    Text(FakeData.meta.noticeZh).refFont(.s12).foregroundColor(RefColor.inkSecondary).frame(maxWidth: .infinity, alignment: .center)
                }
                .padding(16)
            }
            .scrollBounceBehavior(.basedOnSize)
        }
        .background(RefColor.pageBg)
    }
}
